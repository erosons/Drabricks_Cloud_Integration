# WP-09 | Cost baseline

FinOps | Account/cloud | Proposed owner: FinOps lead | Days 15–30 | Dependencies: 08

## Objective
Reconcile 90 days of DBUs, contracted rates and cloud invoices; identify top drivers.

## Execution checklist
- [ ] Extract 90 days of usage and reconcile corrections and SKU units.
- [ ] Join approved contract rates and cloud invoice exports without double counting serverless infrastructure.
- [ ] Rank costs by workspace, application and SKU; obtain finance signoff.

## Kit tooling (v3)
- `01_discovery/sql/02_cost_baseline.sql` (list price) + contract rates in `cost_allocation.csv`

## Exit criteria
Acceptance: Finance-approved baseline with reconciliation variance explained.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP09.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
