#!/usr/bin/env python3
"""Check asset names against the naming standard.

Reads registers/naming_standard.csv (regex per resource_type) and either
  * asset_register.csv   (default)  — reports legacy deviations, or
  * --names FILE         — a CSV with resource_type,name columns (e.g. emitted by a
                           Terraform plan in CI), failing the build on violations.

Assets already covered by an approved, unexpired row in naming_exceptions.csv are
reported as 'excepted', not violations.

    python tools/validate_names.py                       # report on inventory
    python tools/validate_names.py --names planned.csv --strict
    python tools/validate_names.py --propose-exceptions  # append proposed exceptions
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitlib import REGISTERS, load_schema, read_register, upsert_register  # noqa: E402


def load_rules(registers_dir: Path) -> dict[str, re.Pattern]:
    return {r["resource_type"].strip().lower(): re.compile(r["regex"])
            for r in read_register("naming_standard", registers_dir)}


def active_exceptions(registers_dir: Path) -> set[str]:
    today = dt.date.today().isoformat()
    return {r["asset_id"] for r in read_register("naming_exception", registers_dir)
            if r["status"] == "approved" and (not r["expiry"] or r["expiry"] >= today)}


def check(items: list[dict], rules: dict[str, re.Pattern], excepted: set[str]) -> list[dict]:
    results = []
    for it in items:
        rtype = it["resource_type"].strip().lower()
        name = it["name"].strip()
        rule = rules.get(rtype)
        if rule is None:
            status = "no_rule"
        elif rule.match(name):
            status = "ok"
        elif it.get("asset_id") in excepted:
            status = "excepted"
        else:
            status = "violation"
        results.append({**it, "status": status, "rule": rule.pattern if rule else ""})
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--registers", type=Path, default=REGISTERS)
    ap.add_argument("--names", type=Path, help="CSV with resource_type,name[,asset_id]")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any violation")
    ap.add_argument("--propose-exceptions", action="store_true",
                    help="add 'proposed' rows to naming_exceptions.csv for inventory violations")
    args = ap.parse_args()

    rules = load_rules(args.registers)
    excepted = active_exceptions(args.registers)
    if args.names:
        with args.names.open(newline="") as f:
            items = list(csv.DictReader(f))
    else:
        items = [{"asset_id": a["asset_id"], "resource_type": a["resource_type"], "name": a["actual_name"]}
                 for a in read_register("asset", args.registers) if a["status"] != "decommissioned"]

    results = check(items, rules, excepted)
    counts: dict[str, int] = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
        if r["status"] == "violation":
            print(f"VIOLATION {r.get('asset_id', '-')}: {r['resource_type']} '{r['name']}' !~ {r['rule']}")
    print("summary:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "no items")

    if args.propose_exceptions and not args.names:
        proposals = [{"exception_id": f"NX-{r['asset_id']}", "asset_id": r["asset_id"],
                      "actual_name": r["name"], "reason": "legacy name predates standard",
                      "status": "proposed"} for r in results if r["status"] == "violation"]
        ins, _ = upsert_register("naming_exception", proposals, args.registers, load_schema())
        print(f"proposed {ins} new naming exception(s)")

    return 1 if args.strict and counts.get("violation") else 0


if __name__ == "__main__":
    sys.exit(main())
