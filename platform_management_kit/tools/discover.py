#!/usr/bin/env python3
"""Read-only platform discovery -> registers/asset_register.csv (+ dependency_register.csv).

Collects inventory from an EXISTING Azure Databricks platform, account to workspace,
and upserts it into the canonical registers. It never creates, changes or deletes
anything; every API call is a list/get. Secrets are never read (secret scopes and
tokens are listed as metadata only).

Subcommands
  account     Account console: workspaces, metastores, groups, service principals,
              network connectivity configs.            needs: account admin (read)
  workspace   One workspace: compute, jobs, pipelines, warehouses, policies, UC
              catalogs/schemas/locations/credentials, serving, apps, connections,
              secret-scope and token metadata.          needs: workspace admin (read)
  azure       Azure Resource Graph: workspaces, VNets/subnets, NSGs, route tables,
              private endpoints + DNS, storage, Key Vault, access connectors,
              identities, Event Hubs, ADF, Log Analytics. needs: Azure Reader
  all         Runs everything listed in a discovery config (see
              01_discovery/discovery_config.example.yaml).

Authentication uses the standard Databricks unified auth (profiles in ~/.databrickscfg,
env vars, or Azure CLI) and `az login` for Resource Graph.

Examples
  python tools/discover.py account   --profile ACCOUNT
  python tools/discover.py workspace --profile PRD --environment prd --domain energy
  python tools/discover.py azure     --subscriptions <sub-id> [<sub-id> ...]
  python tools/discover.py azure     --from-json rg_export.json        # offline
  python tools/discover.py all       --config 01_discovery/discovery_config.yaml
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import logging
import shutil
import subprocess
import sys
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any, Callable, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitlib import KIT_ROOT, REGISTERS, load_schema, read_register, upsert_register  # noqa: E402

log = logging.getLogger("discover")
OUTPUT_ROOT = KIT_ROOT / "01_discovery" / "output"
SKIP_CATALOGS = {"system", "__databricks_internal", "samples", "hive_metastore"}
TAG_FIELDS = {  # tag key (lowercase) -> asset column
    "environment": "environment", "env": "environment",
    "domain": "domain", "owner_group": "owner_group", "owner": "owner_group",
    "cost_center": "cost_center", "costcenter": "cost_center",
    "criticality": "criticality", "managed_by": "managed_by",
}


# ----------------------------------------------------------------- utilities
def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def g(obj: Any, *path: str, default: Any = "") -> Any:
    """Safe nested getattr/getitem."""
    cur = obj
    for p in path:
        if cur is None:
            return default
        cur = cur.get(p) if isinstance(cur, dict) else getattr(cur, p, None)
    return default if cur is None else cur


def enum_val(v: Any) -> str:
    return "" if v is None else str(getattr(v, "value", v))


def to_jsonable(obj: Any) -> Any:
    if hasattr(obj, "as_dict"):
        return obj.as_dict()
    if is_dataclass(obj):
        return asdict(obj)
    return obj


def tags_to_fields(tags: dict | None) -> dict:
    out: dict[str, str] = {}
    for k, v in (tags or {}).items():
        col = TAG_FIELDS.get(str(k).lower())
        if col and v:
            out.setdefault(col, str(v))
    return out


def asset(asset_id: str, resource_type: str, name: str, provider_id: Any, *, source: str,
          tags: dict | None = None, **kw: Any) -> dict:
    row = {"asset_id": asset_id, "resource_type": resource_type, "actual_name": name or str(provider_id),
           "provider_id": str(provider_id), "discovered_by": source, "verified_at": now_iso(),
           "status": "discovered"}
    row.update({k: ("" if v is None else str(v)) for k, v in kw.items()})
    row.update(tags_to_fields(tags))  # explicit tags beat API fallbacks such as creator
    return row


class Run:
    """Accumulates assets, dependencies, raw payloads and collector errors for one run."""

    def __init__(self, label: str, out_dir: Path):
        self.label = label
        self.out_dir = out_dir
        self.assets: list[dict] = []
        self.deps: list[dict] = []
        self.errors: list[str] = []
        out_dir.mkdir(parents=True, exist_ok=True)

    def collect(self, name: str, fn: Callable[[], Iterable[Any]]) -> list[Any]:
        try:
            items = list(fn())
        except Exception as e:  # permission errors, feature not enabled, etc.
            msg = f"{self.label}/{name}: {type(e).__name__}: {e}"
            log.warning(msg)
            self.errors.append(msg)
            return []
        (self.out_dir / f"{name}.json").write_text(json.dumps([to_jsonable(i) for i in items], indent=1, default=str))
        log.info("%s/%s: %d", self.label, name, len(items))
        return items


# --------------------------------------------------------- account collectors
def discover_account(a: Any, run: Run) -> None:
    acct = getattr(getattr(a, "config", None), "account_id", "") or ""
    for w in run.collect("workspaces", a.workspaces.list):
        az = g(w, "azure_workspace_info")
        run.assets.append(asset(
            f"ws-{w.workspace_id}", "Workspace", w.workspace_name, w.workspace_id, source="account_api",
            tags=g(w, "custom_tags", default={}), account_id=acct, workspace_id=w.workspace_id,
            region=g(w, "location") or g(w, "aws_region"), subscription_id=g(az, "subscription_id"),
            status="discovered" if enum_val(g(w, "workspace_status")) in ("RUNNING", "") else "drift"))
    for m in run.collect("metastores", a.metastores.list):
        run.assets.append(asset(f"ms-{m.metastore_id}", "Metastore", m.name, m.metastore_id,
                                source="account_api", account_id=acct, region=g(m, "region"),
                                owner_group=g(m, "owner")))
    for grp in run.collect("groups", a.groups.list):
        run.assets.append(asset(f"grp-{grp.id}", "Entra group", grp.display_name, grp.id,
                                source="account_api", account_id=acct))
    for sp in run.collect("service_principals", a.service_principals.list):
        run.assets.append(asset(f"sp-{sp.id}", "Service principal", sp.display_name, sp.id,
                                source="account_api", account_id=acct,
                                status="discovered" if g(sp, "active", default=True) else "orphaned"))
    run.collect("network_connectivity_configs", lambda: a.network_connectivity.list_network_connectivity_configurations())


# ------------------------------------------------------- workspace collectors
def discover_workspace(w: Any, run: Run, *, environment: str = "", domain: str = "", deep: bool = False) -> None:
    ws_id = ""
    try:
        ws_id = str(w.get_workspace_id())
    except Exception as e:  # pragma: no cover - network dependent
        run.errors.append(f"{run.label}/workspace_id: {e}")
    ws_asset = f"ws-{ws_id}" if ws_id else ""
    common = {"workspace_id": ws_id, "parent_asset_id": ws_asset, "environment": environment, "domain": domain}

    def add(row: dict, ws_scoped: bool = True) -> None:
        # UC securables are metastore-scoped and may be bound to several workspaces,
        # so they do not inherit workspace/environment from the workspace being scanned.
        for k, v in (common.items() if ws_scoped else ()):
            if v and not row.get(k):
                row[k] = v
        run.assets.append(row)

    def dep(src: str, tgt: str, rel: str) -> None:
        if src and tgt:
            run.deps.append({"dependency_id": f"{src}>{rel}>{tgt}", "source_asset_id": src,
                             "target_asset_id": tgt, "relationship": rel})

    # Compute
    for c in run.collect("clusters", w.clusters.list):
        if enum_val(g(c, "cluster_source")) in ("JOB", "PIPELINE", "PIPELINE_MAINTENANCE"):
            continue  # ephemeral; tracked through their parent job/pipeline
        cid = f"cl-{ws_id}-{c.cluster_id}"
        add(asset(cid, "Cluster", c.cluster_name, c.cluster_id, source="workspace_api",
                  tags=g(c, "custom_tags", default={}), owner_group=g(c, "creator_user_name")))
        if g(c, "policy_id"):
            dep(cid, f"cp-{ws_id}-{c.policy_id}", "governed_by")
    for p in run.collect("cluster_policies", w.cluster_policies.list):
        add(asset(f"cp-{ws_id}-{p.policy_id}", "Compute policy", p.name, p.policy_id, source="workspace_api"))
    for e in run.collect("sql_warehouses", w.warehouses.list):
        tags = {t.key: t.value for t in (g(e, "tags", "custom_tags", default=[]) or [])}
        add(asset(f"wh-{ws_id}-{e.id}", "SQL warehouse", e.name, e.id, source="workspace_api",
                  tags=tags, owner_group=g(e, "creator_name")))
    run.collect("instance_pools", w.instance_pools.list)

    # Workloads
    for j in run.collect("jobs", lambda: w.jobs.list(expand_tasks=False)):
        s = g(j, "settings")
        jid = f"job-{ws_id}-{j.job_id}"
        run_as = g(s, "run_as", "service_principal_name") or g(s, "run_as", "user_name")
        add(asset(jid, "Job", g(s, "name"), j.job_id, source="workspace_api",
                  tags=g(s, "tags", default={}), owner_group=g(j, "creator_user_name"),
                  managed_by="bundle" if g(s, "deployment") else ""))
        if run_as:
            run.deps.append({"dependency_id": f"{jid}>runs_as>{run_as}", "source_asset_id": jid,
                             "target_asset_id": "", "relationship": f"runs_as:{run_as}"})
    for p in run.collect("pipelines", w.pipelines.list_pipelines):
        add(asset(f"pl-{ws_id}-{p.pipeline_id}", "Pipeline", p.name, p.pipeline_id, source="workspace_api",
                  owner_group=g(p, "run_as_user_name") or g(p, "creator_user_name")))
    for se in run.collect("serving_endpoints", w.serving_endpoints.list):
        tags = {t.key: t.value for t in (g(se, "tags", default=[]) or [])}
        add(asset(f"se-{ws_id}-{se.name}", "Serving endpoint", se.name, g(se, "id") or se.name,
                  source="workspace_api", tags=tags, owner_group=g(se, "creator")))
    for ap in run.collect("apps", w.apps.list):
        add(asset(f"app-{ws_id}-{ap.name}", "Databricks app", ap.name, g(ap, "id") or ap.name,
                  source="workspace_api", owner_group=g(ap, "creator")))

    # Security metadata only — never secret values or token values.
    run.collect("secret_scopes", w.secrets.list_scopes)
    run.collect("token_metadata", w.token_management.list)

    # Unity Catalog
    ms = None
    try:
        ms = w.metastores.current()
    except Exception as e:
        run.errors.append(f"{run.label}/metastore_assignment: {e}")
    if ms is not None and ws_asset:
        dep(ws_asset, f"ms-{ms.metastore_id}", "assigned_metastore")
    for sc in run.collect("storage_credentials", w.storage_credentials.list):
        scid = f"sc-{sc.name}"
        add(asset(scid, "Storage credential", sc.name, sc.name, source="workspace_api", owner_group=g(sc, "owner")), ws_scoped=False)
        connector = g(sc, "azure_managed_identity", "access_connector_id")
        if connector:
            dep(scid, f"arm-{str(connector).lower()}", "uses_identity")
    for el in run.collect("external_locations", w.external_locations.list):
        elid = f"el-{el.name}"
        add(asset(elid, "External location", el.name, el.name, source="workspace_api",
                  owner_group=g(el, "owner")), ws_scoped=False)
        dep(elid, f"sc-{g(el, 'credential_name')}", "authorized_by")
    for cat in run.collect("catalogs", w.catalogs.list):
        if cat.name in SKIP_CATALOGS:
            continue
        catid = f"cat-{cat.name}"
        add(asset(catid, "Catalog", cat.name, cat.name, source="workspace_api",
                  tags=g(cat, "properties", default={}), owner_group=g(cat, "owner"),
                  parent_asset_id=f"ms-{g(cat, 'metastore_id')}" if g(cat, "metastore_id") else ""), ws_scoped=False)
        for sch in run.collect(f"schemas_{cat.name}", lambda c=cat.name: w.schemas.list(catalog_name=c)):
            if sch.name == "information_schema":
                continue
            schid = f"sch-{sch.full_name}"
            add(asset(schid, "Schema", sch.name, sch.full_name, source="workspace_api",
                      owner_group=g(sch, "owner"), parent_asset_id=catid), ws_scoped=False)
            if deep:
                for v in run.collect(f"volumes_{sch.full_name}",
                                     lambda c=cat.name, s=sch.name: w.volumes.list(catalog_name=c, schema_name=s)):
                    add(asset(f"vol-{v.full_name}", "Volume", v.name, v.full_name, source="workspace_api",
                              owner_group=g(v, "owner"), parent_asset_id=schid), ws_scoped=False)
    for cn in run.collect("connections", w.connections.list):
        add(asset(f"conn-{cn.name}", "Federation connection", cn.name, cn.name, source="workspace_api",
                  owner_group=g(cn, "owner")), ws_scoped=False)


# -------------------------------------------------------------- azure (ARG)
ARM_TYPES = {
    "microsoft.databricks/workspaces": "Workspace",
    "microsoft.databricks/accessconnectors": "Access connector",
    "microsoft.network/virtualnetworks": "VNet",
    "microsoft.network/networksecuritygroups": "NSG",
    "microsoft.network/routetables": "Route table",
    "microsoft.network/privateendpoints": "Private endpoint",
    "microsoft.network/privatednszones": "Private DNS zone",
    "microsoft.network/azurefirewalls": "Azure firewall",
    "microsoft.network/natgateways": "NAT gateway",
    "microsoft.storage/storageaccounts": "Storage account",
    "microsoft.keyvault/vaults": "Key Vault",
    "microsoft.managedidentity/userassignedidentities": "User assigned identity",
    "microsoft.eventhub/namespaces": "Event Hubs namespace",
    "microsoft.datafactory/factories": "Data Factory",
    "microsoft.operationalinsights/workspaces": "Log Analytics",
    "microsoft.resources/subscriptions/resourcegroups": "Resource group",
}
KQL_FILE = KIT_ROOT / "01_discovery" / "kql" / "platform_inventory.kql"


def arm_asset_id(r: dict) -> str:
    if r["type"].lower() == "microsoft.databricks/workspaces" and g(r, "properties", "workspaceId"):
        return f"ws-{r['properties']['workspaceId']}"  # merges with the account-API workspace row
    return f"arm-{r['id'].lower()}"


def resource_group_id(arm_id: str) -> str:
    parts = arm_id.lower().split("/")
    return "/".join(parts[:5]) if len(parts) > 4 and parts[3] == "resourcegroups" else ""


def discover_azure_rows(rows: list[dict], run: Run) -> None:
    for r in rows:
        rtype = ARM_TYPES.get(r["type"].lower())
        if not rtype:
            continue
        aid = arm_asset_id(r)
        rg = resource_group_id(r["id"])
        parent = f"arm-{rg}" if rg and rtype != "Resource group" else ""
        props = r.get("properties") or {}
        run.assets.append(asset(
            aid, rtype, r["name"], r["id"].lower() if not aid.startswith("ws-") else props.get("workspaceId"),
            source="azure_resource_graph", tags=r.get("tags") or {}, subscription_id=r.get("subscriptionId"),
            region=r.get("location"), parent_asset_id=parent,
            workspace_id=props.get("workspaceId", "") if aid.startswith("ws-") else ""))
        if rtype == "VNet":
            for sn in props.get("subnets", []) or []:
                sid = f"arm-{sn['id'].lower()}"
                run.assets.append(asset(sid, "Subnet", sn["name"], sn["id"].lower(), source="azure_resource_graph",
                                        subscription_id=r.get("subscriptionId"), region=r.get("location"),
                                        parent_asset_id=aid))
                nsg = g(sn, "properties", "networkSecurityGroup", "id")
                if nsg:
                    run.deps.append(_dep(sid, f"arm-{nsg.lower()}", "secured_by"))
                rt = g(sn, "properties", "routeTable", "id")
                if rt:
                    run.deps.append(_dep(sid, f"arm-{rt.lower()}", "routes_via"))
        if rtype == "Private endpoint":
            for conn in (props.get("privateLinkServiceConnections") or []) + (props.get("manualPrivateLinkServiceConnections") or []):
                tgt = g(conn, "properties", "privateLinkServiceId")
                groups = ",".join(g(conn, "properties", "groupIds", default=[]) or [])
                if tgt:
                    d = _dep(aid, arm_like_id(tgt), "private_link")
                    d["protocol"] = groups
                    run.deps.append(d)
            sn = g(props, "subnet", "id")
            if sn:
                run.deps.append(_dep(aid, f"arm-{sn.lower()}", "placed_in"))
        if rtype == "Workspace":
            params = props.get("parameters") or {}
            vnet = g(params, "customVirtualNetworkId", "value")
            if vnet:
                run.deps.append(_dep(aid, f"arm-{vnet.lower()}", "vnet_injected"))
            mrg = props.get("managedResourceGroupId")
            if mrg:
                run.deps.append(_dep(aid, f"arm-{mrg.lower()}", "managed_resource_group"))


def arm_like_id(arm_id: str) -> str:
    return f"arm-{arm_id.lower()}"


def _dep(src: str, tgt: str, rel: str) -> dict:
    return {"dependency_id": f"{src}>{rel}>{tgt}", "source_asset_id": src, "target_asset_id": tgt,
            "relationship": rel}


def query_resource_graph(subscriptions: list[str]) -> list[dict]:  # pragma: no cover - needs az CLI
    if not shutil.which("az"):
        raise SystemExit("az CLI not found; install it or pass --from-json")
    query = KQL_FILE.read_text()
    rows: list[dict] = []
    skip = None
    while True:
        cmd = ["az", "graph", "query", "-q", query, "--first", "1000", "-o", "json"]
        if subscriptions:
            cmd += ["--subscriptions", *subscriptions]
        if skip:
            cmd += ["--skip-token", skip]
        res = json.loads(subprocess.run(cmd, check=True, capture_output=True, text=True).stdout)
        rows.extend(res.get("data", []))
        skip = res.get("skip_token") or res.get("$skipToken")
        if not skip:
            return rows


# --------------------------------------------------------------- persistence
def persist(run: Run, registers_dir: Path) -> None:
    schema = load_schema()
    rows = _dedupe(run.assets, "asset_id")
    known = {a["asset_id"] for a in read_register("asset", registers_dir, schema)} | {r["asset_id"] for r in rows}
    unresolved_parents = []
    for r in rows:  # parent not inventoried (e.g. account scan not run yet): keep the row, drop the link
        if r.get("parent_asset_id") and r["parent_asset_id"] not in known:
            unresolved_parents.append({"asset_id": r["asset_id"], "parent_asset_id": r.pop("parent_asset_id")})
    ia, ua = upsert_register("asset", rows, registers_dir, schema)
    # Keep only dependencies whose both ends are inventoried; the rest (run_as principals by
    # name, resources outside the scanned scope) go to unresolved_dependencies.json for review.
    deps = [d for d in run.deps if d["source_asset_id"] in known and d["target_asset_id"] in known]
    unresolved = [d for d in run.deps if d not in deps]
    (run.out_dir / "unresolved_links.json").write_text(json.dumps(
        {"dependencies": unresolved, "parents": unresolved_parents}, indent=1))
    idp, udp = upsert_register("dependency", _dedupe(deps, "dependency_id"), registers_dir, schema)
    ev_id = f"EV-DISC-{run.label}-{dt.datetime.now().strftime('%Y%m%d%H%M%S')}"
    upsert_register("evidence", [{
        "evidence_id": ev_id, "title": f"Discovery export: {run.label}", "type": "export",
        "uri": str(run.out_dir.relative_to(KIT_ROOT)) if run.out_dir.is_relative_to(KIT_ROOT) else str(run.out_dir),
        "collected_by": "tools/discover.py", "collected_at": now_iso(), "classification": "confidential"}],
        registers_dir, schema)
    (run.out_dir / "collection_log.json").write_text(json.dumps(
        {"label": run.label, "assets": len(run.assets), "dependencies": len(deps), "errors": run.errors}, indent=1))
    print(f"[{run.label}] assets +{ia} ~{ua} | dependencies +{idp} ~{udp} | "
          f"collector errors {len(run.errors)} | "
          f"unresolved links {len(unresolved) + len(unresolved_parents)} (rerun after account scan) | raw -> {run.out_dir}")
    for e in run.errors:
        print(f"  WARN {e}")


def _dedupe(rows: list[dict], key: str) -> list[dict]:
    out: dict[str, dict] = {}
    for r in rows:
        out.setdefault(r[key], {}).update({k: v for k, v in r.items() if v not in ("", None)})
    return list(out.values())


# ----------------------------------------------------------------------- CLI
def _out_dir(label: str, base: Path) -> Path:
    return base / dt.date.today().isoformat() / label


def cmd_account(args: argparse.Namespace) -> Run:
    from databricks.sdk import AccountClient
    run = Run(args.label or "account", _out_dir(args.label or "account", args.output))
    discover_account(AccountClient(profile=args.profile) if args.profile else AccountClient(), run)
    return run


def cmd_workspace(args: argparse.Namespace) -> Run:
    from databricks.sdk import WorkspaceClient
    label = args.label or args.profile or "workspace"
    run = Run(label, _out_dir(label, args.output))
    w = WorkspaceClient(profile=args.profile) if args.profile else WorkspaceClient()
    discover_workspace(w, run, environment=args.environment, domain=args.domain, deep=args.deep)
    return run


def cmd_azure(args: argparse.Namespace) -> Run:
    run = Run("azure", _out_dir("azure", args.output))
    if args.from_json:
        data = json.loads(Path(args.from_json).read_text())
        rows = data.get("data", data) if isinstance(data, dict) else data
    else:
        rows = query_resource_graph(args.subscriptions or [])
    (run.out_dir / "resource_graph.json").write_text(json.dumps(rows, indent=1))
    discover_azure_rows(rows, run)
    return run


def cmd_all(args: argparse.Namespace) -> list[Run]:
    import yaml
    cfg = yaml.safe_load(Path(args.config).read_text())
    runs: list[Run] = []
    if cfg.get("account_profile"):
        runs.append(cmd_account(argparse.Namespace(profile=cfg["account_profile"], label="account", output=args.output)))
    for ws in cfg.get("workspaces", []):
        runs.append(cmd_workspace(argparse.Namespace(
            profile=ws["profile"], label=ws.get("label", ws["profile"]), environment=ws.get("environment", ""),
            domain=ws.get("domain", ""), deep=ws.get("deep", False), output=args.output)))
    if cfg.get("azure", {}).get("subscriptions"):
        runs.append(cmd_azure(argparse.Namespace(subscriptions=cfg["azure"]["subscriptions"], from_json=None,
                                                 output=args.output)))
    return runs


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--registers", type=Path, default=REGISTERS)
    ap.add_argument("--output", type=Path, default=OUTPUT_ROOT, help="raw JSON output root (git-ignored)")
    ap.add_argument("--no-write", action="store_true", help="collect raw output only; do not touch registers")
    ap.add_argument("-v", "--verbose", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("account"); a.add_argument("--profile"); a.add_argument("--label")
    w = sub.add_parser("workspace"); w.add_argument("--profile"); w.add_argument("--label")
    w.add_argument("--environment", default=""); w.add_argument("--domain", default="")
    w.add_argument("--deep", action="store_true", help="also enumerate volumes per schema (slower)")
    z = sub.add_parser("azure"); z.add_argument("--subscriptions", nargs="*"); z.add_argument("--from-json")
    c = sub.add_parser("all"); c.add_argument("--config", required=True)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO if args.verbose else logging.WARNING, format="%(levelname)s %(message)s")
    runs = {"account": lambda: [cmd_account(args)], "workspace": lambda: [cmd_workspace(args)],
            "azure": lambda: [cmd_azure(args)], "all": lambda: cmd_all(args)}[args.cmd]()
    for run in runs:
        if args.no_write:
            print(f"[{run.label}] raw output only -> {run.out_dir}")
        else:
            persist(run, args.registers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
