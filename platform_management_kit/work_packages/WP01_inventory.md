# WP-01 | Inventory

Governance | Account/workspace | Proposed owner: Platform lead | Days 1–14 | Dependencies: -

## Objective
Export workspace, metastore, catalog, compute, job and owner inventories; reconcile counts.

## Execution checklist
- [ ] Export account workspace IDs, regions and deployment status using approved account API access.
- [ ] Enumerate workspace jobs, pipelines, warehouses, clusters and UC assets; paginate results.
- [ ] Join owner and application register; flag orphaned resources and reconcile counts.

## Kit tooling (v3)
- `python tools/discover.py all --config 01_discovery/discovery_config.yaml`
- `registers/asset_register.csv` (owner walkthrough sets `status=verified`)
- `06_as_built/generated/index.md` for counts and coverage

## Exit criteria
Acceptance: Signed inventory; every critical asset has an owner.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP01.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
