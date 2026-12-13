#!/usr/bin/env python3
"""Reconcile Terraform state with discovered inventory (WP-02 / WP-19).

Input: one or more `terraform show -json` outputs (state, not plan), produced in an
approved environment with read-only state access:

    terraform show -json > state_prd.json            # in each root module / workspace

Output:
  * asset_register.csv updated: matched assets get managed_by=terraform and
    terraform_address; discovered-but-unmanaged keep managed_by=manual.
  * 01_discovery/output/<date>/tf_drift/drift_report.csv with one row per finding:
      managed     — in state and discovered (ok)
      unmanaged   — discovered, not in any state (ClickOps / other tool)
      missing     — in state, not discovered (deleted out-of-band, or out of scan scope)
  * import_blocks.tf — Terraform 1.5+ `import {}` blocks for unmanaged Databricks
    resources, to bring the existing platform under IaC deliberately (review first!).

Sensitive attribute values are never written; only addresses and IDs are read.

    python tools/tf_drift.py state_prd.json state_shared.json [--no-write]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitlib import KIT_ROOT, REGISTERS, load_schema, read_register, write_register  # noqa: E402

# terraform type -> (asset resource_type, attribute holding the id that equals asset.provider_id)
TF_MAP: dict[str, tuple[str, str]] = {
    "databricks_mws_workspaces": ("Workspace", "workspace_id"),
    "azurerm_databricks_workspace": ("Workspace", "workspace_id"),
    "databricks_metastore": ("Metastore", "metastore_id"),
    "databricks_catalog": ("Catalog", "name"),
    "databricks_schema": ("Schema", "id"),
    "databricks_volume": ("Volume", "id"),
    "databricks_external_location": ("External location", "name"),
    "databricks_storage_credential": ("Storage credential", "name"),
    "databricks_connection": ("Federation connection", "name"),
    "databricks_cluster": ("Cluster", "id"),
    "databricks_cluster_policy": ("Compute policy", "policy_id"),
    "databricks_sql_endpoint": ("SQL warehouse", "id"),
    "databricks_job": ("Job", "id"),
    "databricks_pipeline": ("Pipeline", "id"),
    "databricks_group": ("Entra group", "id"),
    "databricks_service_principal": ("Service principal", "id"),
    "databricks_model_serving": ("Serving endpoint", "serving_endpoint_id"),
    "databricks_app": ("Databricks app", "name"),
    "azurerm_databricks_access_connector": ("Access connector", "id"),
    "azurerm_virtual_network": ("VNet", "id"),
    "azurerm_subnet": ("Subnet", "id"),
    "azurerm_network_security_group": ("NSG", "id"),
    "azurerm_route_table": ("Route table", "id"),
    "azurerm_private_endpoint": ("Private endpoint", "id"),
    "azurerm_private_dns_zone": ("Private DNS zone", "id"),
    "azurerm_storage_account": ("Storage account", "id"),
    "azurerm_key_vault": ("Key Vault", "id"),
    "azurerm_user_assigned_identity": ("User assigned identity", "id"),
    "azurerm_eventhub_namespace": ("Event Hubs namespace", "id"),
    "azurerm_data_factory": ("Data Factory", "id"),
    "azurerm_log_analytics_workspace": ("Log Analytics", "id"),
    "azurerm_resource_group": ("Resource group", "id"),
}
# asset resource_type -> terraform type used when proposing import blocks
IMPORTABLE = {
    "Catalog": "databricks_catalog", "Schema": "databricks_schema", "Volume": "databricks_volume",
    "External location": "databricks_external_location", "Storage credential": "databricks_storage_credential",
    "Cluster": "databricks_cluster", "Compute policy": "databricks_cluster_policy",
    "SQL warehouse": "databricks_sql_endpoint", "Job": "databricks_job", "Pipeline": "databricks_pipeline",
    "Entra group": "databricks_group", "Service principal": "databricks_service_principal",
    "Federation connection": "databricks_connection",
}


def walk_state(doc: dict) -> list[dict]:
    """Flatten resources from `terraform show -json` (handles child modules)."""
    out: list[dict] = []

    def visit(mod: dict) -> None:
        for r in mod.get("resources", []) or []:
            if r.get("mode") == "managed":
                out.append(r)
        for child in mod.get("child_modules", []) or []:
            visit(child)

    visit((doc.get("values") or {}).get("root_module") or {})
    return out


def norm(v: object) -> str:
    return str(v).strip().lower()


def reconcile(states: list[dict], assets: list[dict]) -> tuple[list[dict], list[dict]]:
    by_key = {(a["resource_type"], norm(a["provider_id"])): a for a in assets if a.get("provider_id")}
    matched: set[str] = set()
    findings: list[dict] = []
    for st in states:
        for r in walk_state(st["doc"]):
            spec = TF_MAP.get(r["type"])
            if not spec:
                continue
            rtype, attr = spec
            pid = (r.get("values") or {}).get(attr)
            a = by_key.get((rtype, norm(pid))) if pid not in (None, "") else None
            if a:
                a["managed_by"] = "bundle" if a.get("managed_by") == "bundle" else "terraform"
                a["terraform_address"] = f"{st['name']}:{r['address']}"
                if a["status"] == "drift":
                    a["status"] = "discovered"
                matched.add(a["asset_id"])
                findings.append(_f("managed", rtype, a["asset_id"], a["actual_name"], pid, st["name"], r["address"]))
            else:
                findings.append(_f("missing", rtype, "", "", pid, st["name"], r["address"]))
    tracked_types = {t for t, _ in TF_MAP.values()}
    for a in assets:
        if a["asset_id"] in matched or a["resource_type"] not in tracked_types or a["status"] == "decommissioned":
            continue
        if a.get("managed_by") in ("", "unknown", "manual", None):
            a["managed_by"] = "manual"
            findings.append(_f("unmanaged", a["resource_type"], a["asset_id"], a["actual_name"], a["provider_id"], "", ""))
    return findings, assets


def _f(kind, rtype, aid, name, pid, state, addr) -> dict:
    return {"finding": kind, "resource_type": rtype, "asset_id": aid, "name": name,
            "provider_id": "" if pid is None else pid, "state": state, "terraform_address": addr}


def import_blocks(findings: list[dict]) -> str:
    lines = ["# Generated by tools/tf_drift.py — REVIEW before use.",
             "# Each block adopts an existing, unmanaged resource into Terraform without recreating it.",
             "# Run `terraform plan -generate-config-out=generated.tf` to draft matching resource blocks.", ""]
    for f in findings:
        tf_type = IMPORTABLE.get(f["resource_type"])
        if f["finding"] != "unmanaged" or not tf_type:
            continue
        label = re.sub(r"[^a-z0-9_]", "_", f"{f['name'] or f['provider_id']}".lower()).strip("_")[:60] or "res"
        lines += ["import {", f"  to = {tf_type}.{label}", f'  id = "{f["provider_id"]}"', "}", ""]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("states", nargs="+", type=Path, help="terraform show -json outputs")
    ap.add_argument("--registers", type=Path, default=REGISTERS)
    ap.add_argument("--output", type=Path, default=KIT_ROOT / "01_discovery" / "output")
    ap.add_argument("--no-write", action="store_true", help="report only; leave asset_register unchanged")
    args = ap.parse_args()

    states = [{"name": p.stem, "doc": json.loads(p.read_text())} for p in args.states]
    schema = load_schema()
    assets = read_register("asset", args.registers, schema)
    findings, assets = reconcile(states, assets)

    out = args.output / dt.date.today().isoformat() / "tf_drift"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "drift_report.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(_f(*[""] * 7).keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(findings)
    (out / "import_blocks.tf").write_text(import_blocks(findings))
    if not args.no_write:
        write_register("asset", assets, args.registers, schema)

    counts: dict[str, int] = {}
    for f in findings:
        counts[f["finding"]] = counts.get(f["finding"], 0) + 1
    print("drift:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "nothing to compare", f"-> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
