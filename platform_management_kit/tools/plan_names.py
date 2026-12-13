#!/usr/bin/env python3
"""Extract names of resources a Terraform plan will create or rename, for validate_names.py.

    terraform show -json tfplan > plan.json
    python tools/plan_names.py plan.json > planned_names.csv
    python tools/validate_names.py --names planned_names.csv --strict

Only resources being created, or updated with a changed name, are emitted. Existing names that
are not changing are legacy and get reported (not blocked) from the inventory.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tf_drift import TF_MAP  # noqa: E402

NAME_ATTR = {"databricks_group": "display_name", "databricks_service_principal": "display_name"}


def planned_names(plan: dict) -> list[dict]:
    out = []
    for rc in plan.get("resource_changes", []) or []:
        spec = TF_MAP.get(rc.get("type", ""))
        if not spec:
            continue
        ch = rc.get("change") or {}
        actions = ch.get("actions") or []
        attr = NAME_ATTR.get(rc["type"], "name")
        after = (ch.get("after") or {}).get(attr)
        before = (ch.get("before") or {}).get(attr)
        if after and ("create" in actions or ("update" in actions and after != before)):
            out.append({"resource_type": spec[0], "name": after, "asset_id": rc["address"]})
    return out


def main() -> int:
    plan = json.loads(Path(sys.argv[1]).read_text())
    w = csv.DictWriter(sys.stdout, fieldnames=["resource_type", "name", "asset_id"], lineterminator="\n")
    w.writeheader()
    w.writerows(planned_names(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
