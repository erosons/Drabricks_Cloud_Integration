"""Offline tests for the kit tooling. Run: pytest tools/tests -q"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(Path(__file__).parent))

import discover  # noqa: E402
import generate_as_built  # noqa: E402
import tf_drift  # noqa: E402
import validate_names  # noqa: E402
import validate_registers  # noqa: E402
from kitlib import REGISTERS, load_schema, read_register  # noqa: E402

FIX = Path(__file__).parent / "fixtures"


@pytest.fixture()
def regs(tmp_path: Path) -> Path:
    d = tmp_path / "registers"
    shutil.copytree(REGISTERS, d)
    return d


from fakes import FakeWorkspace  # noqa: E402


def test_registers_valid():
    assert validate_registers.validate(REGISTERS) == []


def test_workspace_discovery_and_persist(regs: Path, tmp_path: Path):
    run = discover.Run("t", tmp_path / "out")
    discover.discover_workspace(FakeWorkspace(), run, environment="prd", domain="energy")
    ids = {a["asset_id"] for a in run.assets}
    assert "cl-555-0101-abc" in ids and "cl-555-job-1" not in ids          # job clusters skipped
    assert "cat-energy_prd" in ids and "cat-system" not in ids             # system catalog skipped
    assert "sch-energy_prd.silver_trading" in ids
    job = next(a for a in run.assets if a["resource_type"] == "Job")
    assert job["managed_by"] == "bundle" and job["owner_group"] == "grp-trading"
    cat = next(a for a in run.assets if a["asset_id"] == "cat-energy_prd")
    assert cat.get("workspace_id", "") == "" and cat["environment"] == "prd"        # UC not workspace-scoped
    assert any("apps" in e for e in run.errors)                            # collector failure tolerated
    discover.persist(run, regs)
    assert validate_registers.validate(regs) == []
    assert len(read_register("asset", regs)) == len(ids)


def test_azure_rows_merge_workspace(regs: Path, tmp_path: Path):
    rows = json.loads((FIX / "resource_graph.json").read_text())
    run = discover.Run("azure", tmp_path / "out")
    discover.discover_azure_rows(rows, run)
    by = {a["asset_id"]: a for a in run.assets}
    assert "ws-555" in by and by["ws-555"]["subscription_id"] == "sub1"
    rels = {d["relationship"] for d in run.deps}
    assert {"vnet_injected", "private_link", "secured_by", "placed_in"} <= rels
    discover.persist(run, regs)
    assert validate_registers.validate(regs) == []


def test_tf_drift(regs: Path, tmp_path: Path):
    run = discover.Run("t", tmp_path / "out")
    discover.discover_workspace(FakeWorkspace(), run)
    discover.persist(run, regs)
    state = {"name": "prd", "doc": json.loads((FIX / "tf_state.json").read_text())}
    findings, assets = tf_drift.reconcile([state], read_register("asset", regs))
    kinds = {(f["finding"], f["resource_type"]) for f in findings}
    assert ("managed", "Catalog") in kinds
    assert ("missing", "Job") in kinds
    assert ("unmanaged", "Schema") in kinds
    cat = next(a for a in assets if a["asset_id"] == "cat-energy_prd")
    assert cat["managed_by"] == "terraform" and cat["terraform_address"].startswith("prd:module.uc")
    blocks = tf_drift.import_blocks(findings)
    assert 'id = "energy_prd.silver_trading"' in blocks and "databricks_catalog" not in blocks


def test_naming(regs: Path):
    rules = validate_names.load_rules(regs)
    res = validate_names.check([
        {"asset_id": "a", "resource_type": "Catalog", "name": "energy_prd"},
        {"asset_id": "b", "resource_type": "Workspace", "name": "dbw-acme-energy-prd-eus2-01"},
        {"asset_id": "c", "resource_type": "Workspace", "name": "MyWorkspace"},
        {"asset_id": "d", "resource_type": "Workspace", "name": "Legacy"},
        {"asset_id": "e", "resource_type": "Cluster", "name": "anything"},
    ], rules, excepted={"d"})
    assert [r["status"] for r in res] == ["ok", "ok", "violation", "excepted", "no_rule"]


def test_naming_examples_all_pass(regs: Path):
    rows = read_register("naming_standard", regs)
    rules = validate_names.load_rules(regs)
    res = validate_names.check([{"resource_type": r["resource_type"], "name": r["example"]} for r in rows], rules, set())
    assert all(r["status"] == "ok" for r in res)


def test_validator_catches_errors(regs: Path):
    p = regs / load_schema()["asset"]["file"]
    with p.open("a", newline="") as f:
        csv.writer(f, lineterminator="\n").writerow(
            ["x1", "missing-parent", "Catalog", "c", "", "", "", "", "", "", "badenv"] + [""] * 9 + ["discovered"])
    errs = validate_registers.validate(regs)
    assert any("environment='badenv'" in e for e in errs)
    assert any("parent_asset_id='missing-parent'" in e for e in errs)


def test_generate_as_built(regs: Path, tmp_path: Path):
    run = discover.Run("t", tmp_path / "out")
    discover.discover_workspace(FakeWorkspace(), run, environment="prd", domain="energy")
    discover.discover_azure_rows(json.loads((FIX / "resource_graph.json").read_text()), run)
    discover.persist(run, regs)
    out = tmp_path / "generated"
    files = generate_as_built.generate(regs, out)
    names = {p.name for p in files}
    assert {"index.md", "asset_inventory.md", "unity_catalog.md", "network_topology.md",
            "workspaces.md", "controls_and_evidence.md", "ownership_gaps.md"} <= names
    uc = (out / "unity_catalog.md").read_text()
    assert "energy_prd" in uc and "```mermaid" in uc
    net = (out / "network_topology.md").read_text()
    assert "vnet_injected" in net


def test_plan_names():
    import plan_names
    plan = {"resource_changes": [
        {"address": "module.x.databricks_catalog.this", "type": "databricks_catalog",
         "change": {"actions": ["create"], "before": None, "after": {"name": "Energy-Prod"}}},
        {"address": "databricks_schema.s", "type": "databricks_schema",
         "change": {"actions": ["update"], "before": {"name": "silver_a"}, "after": {"name": "silver_a"}}},
        {"address": "databricks_group.g", "type": "databricks_group",
         "change": {"actions": ["create"], "after": {"display_name": "grp-dbx-energy-prd-reader"}}},
    ]}
    names = plan_names.planned_names(plan)
    assert [n["name"] for n in names] == ["Energy-Prod", "grp-dbx-energy-prd-reader"]
    res = validate_names.check(names, validate_names.load_rules(REGISTERS), set())
    assert [r["status"] for r in res] == ["violation", "ok"]
