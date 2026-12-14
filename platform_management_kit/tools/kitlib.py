"""Shared helpers for the platform kit tools: schema loading and CSV register I/O."""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

import yaml

KIT_ROOT = Path(__file__).resolve().parent.parent
REGISTERS = KIT_ROOT / "registers"
SCHEMA_FILE = REGISTERS / "schema" / "registers.yaml"


def load_schema(path: Path = SCHEMA_FILE) -> dict:
    return yaml.safe_load(path.read_text())["registers"]


def register_path(name: str, registers_dir: Path = REGISTERS, schema: dict | None = None) -> Path:
    schema = schema or load_schema()
    return registers_dir / schema[name]["file"]


def read_register(name: str, registers_dir: Path = REGISTERS, schema: dict | None = None) -> list[dict]:
    path = register_path(name, registers_dir, schema)
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_register(name: str, rows: Iterable[dict], registers_dir: Path = REGISTERS,
                   schema: dict | None = None) -> Path:
    """Write rows in schema column order. Unknown keys are dropped; missing keys are blank."""
    schema = schema or load_schema()
    cols = schema[name]["columns"]
    path = registers_dir / schema[name]["file"]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: ("" if r.get(c) is None else r.get(c)) for c in cols})
    return path


def upsert_register(name: str, rows: Iterable[dict], registers_dir: Path = REGISTERS,
                    schema: dict | None = None) -> tuple[int, int]:
    """Merge rows into a register by primary key. Non-blank incoming values win;
    curated values (owner, criticality, ...) already in the file are kept when the
    incoming value is blank. Returns (inserted, updated)."""
    schema = schema or load_schema()
    key = schema[name]["key"]
    existing = {r[key]: r for r in read_register(name, registers_dir, schema)}
    inserted = updated = 0
    for r in rows:
        k = r[key]
        if k in existing:
            merged = dict(existing[k])
            merged.update({c: v for c, v in r.items() if v not in (None, "")})
            if merged != existing[k]:
                updated += 1
            existing[k] = merged
        else:
            existing[k] = r
            inserted += 1
    write_register(name, sorted(existing.values(), key=lambda x: x[key]), registers_dir, schema)
    return inserted, updated
