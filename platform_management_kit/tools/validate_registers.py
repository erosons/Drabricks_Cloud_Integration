#!/usr/bin/env python3
"""Validate every CSV register against registers/schema/registers.yaml.

Checks: header matches schema exactly, primary key present and unique, required
columns non-empty, enum values allowed, foreign keys resolve. Exit code 1 on error.

    python tools/validate_registers.py [--registers DIR]
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitlib import REGISTERS, load_schema  # noqa: E402


def validate(registers_dir: Path) -> list[str]:
    schema = load_schema()
    errors: list[str] = []
    data: dict[str, list[dict]] = {}

    for name, spec in schema.items():
        path = registers_dir / spec["file"]
        if not path.exists():
            errors.append(f"{spec['file']}: missing register file")
            continue
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames or []
            rows = list(reader)
        if header != spec["columns"]:
            errors.append(f"{spec['file']}: header mismatch\n  expected {spec['columns']}\n  found    {header}")
            continue
        data[name] = rows
        key = spec["key"]
        seen: set[str] = set()
        for i, row in enumerate(rows, start=2):
            loc = f"{spec['file']}:{i}"
            if None in row:
                errors.append(f"{loc}: more fields than header columns")
            k = (row.get(key) or "").strip()
            if not k:
                errors.append(f"{loc}: empty primary key '{key}'")
            elif k in seen:
                errors.append(f"{loc}: duplicate {key} '{k}'")
            seen.add(k)
            for col in spec.get("required", []):
                if not (row.get(col) or "").strip():
                    errors.append(f"{loc}: required column '{col}' is empty")
            for col, allowed in (spec.get("enums") or {}).items():
                v = (row.get(col) or "").strip()
                if v and v not in [str(a) for a in allowed]:
                    errors.append(f"{loc}: {col}='{v}' not in {allowed}")

    # Foreign keys — after all registers are loaded.
    keys = {n: {r[schema[n]["key"]] for r in rows} for n, rows in data.items()}
    for name, rows in data.items():
        spec = schema[name]
        for col, target in (spec.get("refs") or {}).items():
            tgt_reg = target.split(".")[0]
            for i, row in enumerate(rows, start=2):
                v = (row.get(col) or "").strip()
                if v and tgt_reg in keys and v not in keys[tgt_reg]:
                    errors.append(f"{spec['file']}:{i}: {col}='{v}' not found in {schema[tgt_reg]['file']}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--registers", type=Path, default=REGISTERS)
    args = ap.parse_args()
    errors = validate(args.registers)
    for e in errors:
        print(f"ERROR {e}")
    n = len(load_schema())
    print(f"{n} registers checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
