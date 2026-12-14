#!/usr/bin/env python3
"""Build a fictional demo of the generated as-built into 06_as_built/example_generated/.

Uses the offline fixtures (fake ACME energy workspace + Resource Graph export) so you can see
what discovery + generation produce before you have platform access. Nothing here is real.

    python tools/demo.py
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tests"))

import discover  # noqa: E402
import generate_as_built  # noqa: E402
from fakes import FakeWorkspace  # noqa: E402
from kitlib import KIT_ROOT, REGISTERS, upsert_register  # noqa: E402


def main() -> int:
    out = KIT_ROOT / "06_as_built" / "example_generated"
    with tempfile.TemporaryDirectory() as td:
        regs = Path(td) / "registers"
        shutil.copytree(REGISTERS, regs)
        upsert_register("asset", [{"asset_id": "ms-ms-1", "resource_type": "Metastore", "actual_name": "ms_acme_eus2",
                                   "provider_id": "ms-1", "region": "eastus2", "status": "verified",
                                   "owner_group": "grp-dbx-platform-admin"}], regs)
        for label, fn in (("demo-azure", lambda r: discover.discover_azure_rows(
                              json.loads((HERE / "tests" / "fixtures" / "resource_graph.json").read_text()), r)),
                          ("demo-ws", lambda r: discover.discover_workspace(FakeWorkspace(), r, environment="prd", domain="energy"))):
            run = discover.Run(label, Path(td) / "out" / label)
            fn(run)
            discover.persist(run, regs)
        upsert_register("control", [
            {"control_id": "SEC-NET-01", "domain": "network", "requirement": "Workspace public network access disabled",
             "result": "fail", "severity": "high", "gap": "publicNetworkAccess=Enabled", "owner": "Network lead"},
            {"control_id": "SEC-ID-01", "domain": "identity", "requirement": "Prod jobs run as service principals",
             "result": "pass", "owner": "IAM lead"},
            {"control_id": "FIN-01", "domain": "finops", "requirement": "All-purpose compute governed by policy",
             "result": "partial", "severity": "medium", "gap": "1 of 1 shared clusters has policy; tags missing",
             "owner": "Platform engineer"}], regs)
        if out.exists():
            shutil.rmtree(out)
        files = generate_as_built.generate(regs, out)
    (out / "about.md").write_text("# Example generated as-built (fictional)\n\nBuilt by `python tools/demo.py` from offline "
                                   "fixtures. It shows the output format only; nothing here describes a real platform.\n")
    print(f"demo: {len(files)} pages -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
