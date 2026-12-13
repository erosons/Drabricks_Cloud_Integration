# WP-12 | Budgets and anomalies

FinOps | Account/workspace | Proposed owner: FinOps lead | Days 31–55 | Dependencies: 09

## Objective
Set budgets, supported serverless attribution policies and anomaly thresholds; route notifications.

## Execution checklist
- [ ] Agree budgets by owner and scope; identify supported alert mechanisms.
- [ ] Configure budget alerts and historical anomaly thresholds; distinguish alerts from hard limits.
- [ ] Trigger a test notification and verify escalation ownership.

## Kit tooling (v3)
- Budgets + serverless usage policies per domain; alerts in `alert_register.csv`

## Exit criteria
Acceptance: Test alerts reach accountable owners; budget limitations documented.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP12.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
