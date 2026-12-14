# WP-18 | Data quality controls

Reliability | Workspace/UC | Proposed owner: Data engineering lead | Days 46–75 | Dependencies: 05,16

## Objective
Define freshness, completeness, schema drift and reconciliation checks; pilot quarantine.

## Execution checklist
- [ ] Define critical datasets, freshness and reconciliation thresholds.
- [ ] Implement pilot checks with quarantine and owner notification.
- [ ] Test bad records, schema changes and replay; verify no silent loss.

## Kit tooling (v3)
- `05_standards/testing_and_quality.md`; bundle template expectations + `quality_gate.py`

## Exit criteria
Acceptance: Critical pilot checks and alert tests pass.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP18.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
