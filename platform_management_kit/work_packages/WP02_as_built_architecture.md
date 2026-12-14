# WP-02 | As-built architecture

Governance | Account/cloud | Proposed owner: Cloud architect | Days 1–30 | Dependencies: 01

## Objective
Compare Terraform state, cloud inventory and APIs; map networks, storage, identities and dependencies.

## Execution checklist
- [ ] Obtain read-only Terraform state access; do not export secrets into evidence.
- [ ] Compare state addresses with cloud and Databricks resource IDs; record unmanaged resources and drift.
- [ ] Draw account, network, identity, storage and workload dependency views; review with architecture.

## Kit tooling (v3)
- `terraform show -json` → `python tools/tf_drift.py state_*.json`
- `01_discovery/kql/platform_inventory.kql` (via `discover.py azure`)
- Curated: `06_as_built/templates/01_enterprise_architecture_hld.md`, `02_engineering_lld.md`; generated: `network_topology.md`, `workspaces.md`

## Exit criteria
Acceptance: Reviewed HLD/LLD and drift register.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP02.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
