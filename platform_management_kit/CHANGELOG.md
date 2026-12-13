# Changelog

## v3.0: discovery-to-as-built template (2026-12)
Restructured into a lifecycle layout (charter → discovery → assessment → strategy →
implementation → standards → as-built → operations) and made it executable.

**Added**
- `tools/discover.py`: read-only inventory from the Databricks account and workspaces (SDK) and Azure Resource Graph, upserting into registers
- `tools/tf_drift.py`: Terraform state vs inventory (managed / unmanaged / missing) plus `import {}` blocks
- `tools/generate_as_built.py`: generated as-built pages (health KPIs, workspaces, UC tree, network topology, controls, gaps)
- `tools/validate_registers.py`, `validate_names.py`, `plan_names.py`: schema, naming and CI gates; `tools/tests` (offline)
- `01_discovery`: playbook, interview guide, 10-file system-table SQL pack, Resource Graph KQL (inventory + security posture)
- `00_charter`: tech-lead charter, RACI, 90-day delivery plan with gates
- `02_assessment`: Well-Architected maturity scorecard (35 capabilities), rubric, findings report template
- `03_strategy`: target-state architecture, roadmap, migration playbook (Strangler Fig, reconciliation, cutover), ADR template + 4 seed ADRs
- `04_implementation`: Terraform modules (UC domain catalog, compute policies), policy JSON, data-product bundle template with tests, CI/CD templates (OIDC)
- `05_standards`: nine engineering standards, each with its compliance check
- `07_operations`: ops overview, platform change runbook, seeded alert register
- `registers/schema/registers.yaml`: one canonical schema for 22 registers
- `mkdocs.yml`, `Makefile`, repo-level CI workflow

**Changed**
- Duplicate v1/v2 registers consolidated (asset, control, backlog). All existing rows migrated.
- Naming standard gained a machine-checkable `regex` column (examples validated in tests).
- Work packages moved to `work_packages/` and linked to the concrete scripts and queries.

**Preserved**
- Original Word, Excel and HTML deliverables, unchanged in `legacy/`.

## v2.0: enterprise as-built extension
## v1.1: 90-day execution baseline
