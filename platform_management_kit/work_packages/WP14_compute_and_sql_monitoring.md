# WP-14 | Compute and SQL monitoring

Observability | Workspace | Proposed owner: SRE lead | Days 21–55 | Dependencies: 08

## Objective
Track utilization, latency, concurrency, spill and idle compute where telemetry supports it.

## Execution checklist
- [ ] Profile query duration, queueing, spill and compute utilization where available.
- [ ] Identify idle capacity and high-cost outliers; correlate with workload schedules.
- [ ] Validate dashboard against sample query profiles and tune alert thresholds.

## Kit tooling (v3)
- `01_discovery/sql/06_warehouse_and_query.sql`

## Exit criteria
Acceptance: Dashboard reconciled with sample workloads.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP14.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
