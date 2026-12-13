#!/usr/bin/env python3
"""Stage the kit's Markdown into .docs_src/ for mkdocs (MkDocs can't use its own parent dir as docs_dir).

    python tools/stage_docs.py && mkdocs build --strict
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / ".docs_src"
SKIP_DIRS = {".docs_src", "site", "legacy", "output", "tests", "__pycache__", ".pytest_cache", "src", ".terraform"}
EXTS = {".md", ".csv", ".yaml", ".sql", ".kql", ".json", ".tf", ".yml"}


def main() -> int:
    if DEST.exists():
        shutil.rmtree(DEST)
    n = 0
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts) or not p.is_file() or p.suffix not in EXTS:
            continue
        if rel.name == "mkdocs.yml":
            continue
        target = DEST / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, target)
        n += 1
    print(f"staged {n} files -> {DEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
