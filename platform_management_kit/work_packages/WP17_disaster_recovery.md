# WP-17 | Disaster recovery

Reliability | Account/cloud | Proposed owner: Cloud architect | Days 46–85 | Dependencies: 02,16

## Objective
Define RTO/RPO; test restore, redeployment and checkpoint recovery in safe environment.

## Execution checklist
- [ ] Map data, code, configuration, identities and checkpoint recovery dependencies.
- [ ] Define restore sequence and regional recovery strategy with RTO/RPO.
- [ ] Perform isolated recovery drill, measure elapsed time and data loss, record gaps.

## Kit tooling (v3)
- `07_operations/runbooks/incident_and_recovery.md` drill checklist → `dr_test_register.csv`

## Exit criteria
Acceptance: Timed recovery exercise and signed gap register.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP17.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
