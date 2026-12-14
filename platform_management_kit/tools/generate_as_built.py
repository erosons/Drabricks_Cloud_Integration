#!/usr/bin/env python3
"""Generate the evidence-backed half of the as-built documentation from the registers.

The as-built pack has two halves:
  * curated  — 06_as_built/templates/*.md: intent, decisions, narrative (humans write)
  * generated — 06_as_built/generated/*.md: inventory, topology, ownership, control
                status (this script writes; never edit by hand)

Regenerate after every discovery run or approved change:

    python tools/generate_as_built.py            # -> 06_as_built/generated/
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitlib import KIT_ROOT, REGISTERS, load_schema, read_register  # noqa: E402
import tf_drift  # noqa: E402
import validate_names  # noqa: E402

OUT = KIT_ROOT / "06_as_built" / "generated"
MAX_NODES = 150
BANNER = ("> **Generated** by `tools/generate_as_built.py` from `registers/`. "
          "Do not edit — change the registers or rerun discovery.\n")


def esc(v: str) -> str:
    return str(v or "").replace("|", "\\|").replace("\n", " ")


def table(rows: list[dict], cols: list[str], headers: list[str] | None = None) -> str:
    if not rows:
        return "_None recorded._\n"
    h = headers or cols
    out = ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)]
    out += ["| " + " | ".join(esc(r.get(c, "")) for c in cols) + " |" for r in rows]
    return "\n".join(out) + "\n"


def mid(s: str) -> str:
    """Stable, collision-free Mermaid node id."""
    return "n" + hashlib.sha1(s.encode()).hexdigest()[:10]


def label(s: str) -> str:
    return str(s).replace('"', "'")[:60]


def pct(n: int, d: int) -> str:
    return "n/a" if d == 0 else f"{100 * n / d:.0f}%"


def generate(registers_dir: Path = REGISTERS, out: Path = OUT) -> list[Path]:
    schema = load_schema()
    R = {n: read_register(n, registers_dir, schema) for n in schema}
    assets = [a for a in R["asset"] if a["status"] != "decommissioned"]
    by_id = {a["asset_id"]: a for a in assets}
    children = defaultdict(list)
    for a in assets:
        if a["parent_asset_id"]:
            children[a["parent_asset_id"]].append(a)
    banner = BANNER  # no timestamp: regenerating unchanged registers yields no diff
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    def write(name: str, title: str, body: str) -> None:
        p = out / name
        p.write_text(f"# {title}\n\n{banner}\n{body}")
        written.append(p)

    # ---------------------------------------------------------------- KPIs
    rules = validate_names.load_rules(registers_dir)
    exc = validate_names.active_exceptions(registers_dir)
    naming = validate_names.check([{"asset_id": a["asset_id"], "resource_type": a["resource_type"],
                                    "name": a["actual_name"]} for a in assets], rules, exc)
    ruled = [n for n in naming if n["status"] != "no_rule"]
    iac_types = {t for t, _ in tf_drift.TF_MAP.values()}
    iac_scope = [a for a in assets if a["resource_type"] in iac_types]
    controls = R["control"]
    kpis = [
        ("Assets in inventory", str(len(assets))),
        ("Assets with owner_group", pct(sum(1 for a in assets if a["owner_group"]), len(assets))),
        ("Assets with cost_center", pct(sum(1 for a in assets if a["cost_center"]), len(assets))),
        ("Assets verified by owner", pct(sum(1 for a in assets if a["status"] == "verified"), len(assets))),
        ("IaC-managed (terraform/bundle)", pct(sum(1 for a in iac_scope if a["managed_by"] in ("terraform", "bundle")), len(iac_scope))),
        ("Naming compliant (incl. approved exceptions)", pct(sum(1 for n in ruled if n["status"] in ("ok", "excepted")), len(ruled))),
        ("Controls passing", pct(sum(1 for c in controls if c["result"] == "pass"), len(controls))),
        ("Controls with evidence", pct(sum(1 for c in controls if c["evidence_id"]), len(controls))),
        ("Open RAID items", str(sum(1 for r in R["raid"] if r["status"] in ("open", "mitigating")))),
        ("Backlog done", pct(sum(1 for t in R["backlog"] if t["status"] == "done"), len(R["backlog"]))),
    ]
    type_counts = Counter(a["resource_type"] for a in assets)
    body = "## Platform health indicators\n\n" + table([{"k": k, "v": v} for k, v in kpis], ["k", "v"], ["Indicator", "Value"])
    body += "\n## Inventory by resource type\n\n" + table(
        [{"t": t, "n": str(n)} for t, n in sorted(type_counts.items())], ["t", "n"], ["Resource type", "Count"])
    body += ("\n## Pages\n\n- [Workspaces](workspaces.md)\n- [Unity Catalog](unity_catalog.md)\n"
             "- [Network topology](network_topology.md)\n- [Asset inventory](asset_inventory.md)\n"
             "- [Controls and evidence](controls_and_evidence.md)\n- [Ownership and hygiene gaps](ownership_gaps.md)\n"
             "- [Data products and integrations](products_and_integrations.md)\n")
    write("index.md", "As-built summary (generated)", body)

    # ----------------------------------------------------------- inventory
    body = ""
    for t in sorted(type_counts):
        rows = sorted([a for a in assets if a["resource_type"] == t], key=lambda a: a["actual_name"])
        body += f"\n## {t} ({len(rows)})\n\n" + table(
            rows, ["asset_id", "actual_name", "environment", "domain", "owner_group", "managed_by", "status"])
    write("asset_inventory.md", "Asset inventory", body)

    # ---------------------------------------------------------- workspaces
    body = ""
    ws_list = sorted([a for a in assets if a["resource_type"] == "Workspace"], key=lambda a: a["actual_name"])
    deps = R["dependency"]
    for w in ws_list:
        kids = Counter(c["resource_type"] for c in children[w["asset_id"]])
        ms = [d["target_asset_id"] for d in deps if d["source_asset_id"] == w["asset_id"] and d["relationship"] == "assigned_metastore"]
        net = [f"{d['relationship']} → `{by_id.get(d['target_asset_id'], {}).get('actual_name', d['target_asset_id'])}`"
               for d in deps if d["source_asset_id"] == w["asset_id"] and d["relationship"] != "assigned_metastore"]
        body += (f"\n## {w['actual_name']}\n\n| Field | Value |\n|---|---|\n"
                 f"| Workspace ID | {esc(w['workspace_id'] or w['provider_id'])} |\n| Environment | {esc(w['environment'])} |\n"
                 f"| Region | {esc(w['region'])} |\n| Subscription | {esc(w['subscription_id'])} |\n"
                 f"| Metastore | {esc(', '.join(by_id.get(m, {}).get('actual_name', m) for m in ms))} |\n"
                 f"| Owner group | {esc(w['owner_group'])} |\n| Managed by | {esc(w['managed_by'])} |\n"
                 f"| Network | {esc('; '.join(net))} |\n\n")
        body += table([{"t": t, "n": str(n)} for t, n in sorted(kids.items())], ["t", "n"], ["Workspace asset", "Count"])
    write("workspaces.md", "Workspaces", body or "_No workspaces discovered yet._\n")

    # --------------------------------------------------------- unity catalog
    lines = ["```mermaid", "flowchart LR"]
    n = 0
    for ms in [a for a in assets if a["resource_type"] == "Metastore"]:
        lines.append(f'  {mid(ms["asset_id"])}[("{label(ms["actual_name"])}<br/>metastore")]')
    for cat in sorted([a for a in assets if a["resource_type"] == "Catalog"], key=lambda a: a["actual_name"]):
        if n > MAX_NODES:
            break
        lines.append(f'  {mid(cat["asset_id"])}["{label(cat["actual_name"])}"]')
        if cat["parent_asset_id"] in by_id:
            lines.append(f'  {mid(cat["parent_asset_id"])} --> {mid(cat["asset_id"])}')
        for sch in children[cat["asset_id"]]:
            n += 1
            lines.append(f'  {mid(sch["asset_id"])}(["{label(sch["actual_name"])}"])')
            lines.append(f'  {mid(cat["asset_id"])} --> {mid(sch["asset_id"])}')
    for d in deps:
        if d["relationship"] in ("authorized_by", "uses_identity"):
            s, t = by_id.get(d["source_asset_id"]), by_id.get(d["target_asset_id"])
            if s and t:
                lines.append(f'  {mid(s["asset_id"])}["{label(s["actual_name"])}"] -. {d["relationship"]} .-> '
                             f'{mid(t["asset_id"])}["{label(t["actual_name"])}"]')
    lines.append("```")
    uc_types = ["Metastore", "Catalog", "Schema", "Volume", "External location", "Storage credential", "Federation connection"]
    body = "\n".join(lines) + "\n"
    for t in uc_types:
        rows = [a for a in assets if a["resource_type"] == t]
        if rows:
            body += f"\n## {t}\n\n" + table(sorted(rows, key=lambda a: a["actual_name"]),
                                            ["actual_name", "parent_asset_id", "owner_group", "environment", "managed_by"])
    am = R["access_matrix"]
    body += "\n## Access tests\n\n" + table(am, ["persona", "group", "securable", "privilege", "expected", "actual", "evidence_id"])
    write("unity_catalog.md", "Unity Catalog as-built", body)

    # ------------------------------------------------------------- network
    net_rels = {"vnet_injected", "private_link", "placed_in", "secured_by", "routes_via", "managed_resource_group"}
    lines = ["```mermaid", "flowchart LR"]
    nd = [d for d in deps if d["relationship"] in net_rels][: MAX_NODES]
    for d in nd:
        s = by_id.get(d["source_asset_id"], {"actual_name": d["source_asset_id"].split("/")[-1]})
        t = by_id.get(d["target_asset_id"], {"actual_name": d["target_asset_id"].split("/")[-1]})
        lbl = d["relationship"] + (f" ({d['protocol']})" if d.get("protocol") else "")
        lines.append(f'  {mid(d["source_asset_id"])}["{label(s["actual_name"])}"] -- {lbl} --> '
                     f'{mid(d["target_asset_id"])}["{label(t["actual_name"])}"]')
    lines.append("```")
    net_types = ["Resource group", "VNet", "Subnet", "NSG", "Route table", "Private endpoint", "Private DNS zone",
                 "Azure firewall", "NAT gateway", "Storage account", "Key Vault", "Access connector"]
    body = ("Edges are derived from Azure Resource Graph properties. Management relationships "
            "(metastore assignment) are excluded; serverless/NCC paths must be documented in the curated LLD.\n\n"
            + ("\n".join(lines) if nd else "_No network dependencies discovered yet._") + "\n")
    for t in net_types:
        rows = [a for a in assets if a["resource_type"] == t]
        if rows:
            body += f"\n## {t}\n\n" + table(sorted(rows, key=lambda a: a["actual_name"]),
                                            ["actual_name", "region", "subscription_id", "owner_group", "managed_by"])
    write("network_topology.md", "Network topology", body)

    # ------------------------------------------------------------ controls
    by_dom = defaultdict(Counter)
    for c in controls:
        by_dom[c["domain"]][c["result"] or "not_tested"] += 1
    summary = [{"d": d, **{k: str(v) for k, v in cnt.items()}} for d, cnt in sorted(by_dom.items())]
    body = "## Status by domain\n\n" + table(summary, ["d", "pass", "partial", "fail", "exception", "not_tested"],
                                               ["Domain", "Pass", "Partial", "Fail", "Exception", "Not tested"])
    open_c = [c for c in controls if c["result"] not in ("pass",)]
    sev = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    body += "\n## Open findings (severity order)\n\n" + table(
        sorted(open_c, key=lambda c: sev.get(c["severity"], 9)),
        ["control_id", "domain", "requirement", "gap", "severity", "owner", "due_date", "evidence_id"])
    write("controls_and_evidence.md", "Controls and evidence", body)

    # ---------------------------------------------------------- hygiene gaps
    no_owner = [a for a in assets if not a["owner_group"]]
    unmanaged = [a for a in assets if a["managed_by"] == "manual"]
    viol = [n for n in naming if n["status"] == "violation"]
    body = (f"\n## Assets without owner_group ({len(no_owner)})\n\n" + table(no_owner, ["asset_id", "resource_type", "actual_name"])
            + f"\n## Unmanaged by IaC ({len(unmanaged)})\n\nFrom `tools/tf_drift.py`.\n\n" + table(unmanaged, ["asset_id", "resource_type", "actual_name"])
            + f"\n## Naming violations ({len(viol)})\n\n" + table(viol, ["asset_id", "resource_type", "name", "rule"])
            + "\n## Orphaned or drifted\n\n" + table([a for a in assets if a["status"] in ("orphaned", "drift")],
                                                     ["asset_id", "resource_type", "actual_name", "status"]))
    write("ownership_gaps.md", "Ownership and hygiene gaps", body)

    # --------------------------------------------------- products/integrations
    body = ("## Data products\n\n" + table(R["data_product"], ["product_id", "business_name", "domain", "owner", "freshness_slo", "classification"])
            + "\n## Integrations\n\n" + table(R["integration"], ["integration_id", "source_asset_id", "target_asset_id", "direction", "protocol", "frequency", "owner", "slo"]))
    write("products_and_integrations.md", "Data products and integrations", body)
    return written


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--registers", type=Path, default=REGISTERS)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    files = generate(args.registers, args.out)
    print(f"generated {len(files)} page(s) -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
