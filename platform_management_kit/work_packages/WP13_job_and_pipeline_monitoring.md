# WP-13 | Job and pipeline monitoring

Observability | Workspace | Proposed owner: SRE lead | Days 21–50 | Dependencies: 08

## Objective
Track failures, retries, duration, freshness and backlog; route actionable alerts.

## Execution checklist
- [ ] Map critical job and pipeline IDs to owners and freshness objectives.
- [ ] Build failure, duration, retry and freshness metrics; deduplicate run timeline slices.
- [ ] Inject a controlled nonproduction failure and verify alert, ticket and recovery.

## Kit tooling (v3)
- `01_discovery/sql/05_job_reliability.sql`; bundle template health rules + quality gate
- `slo_register.csv`, `alert_register.csv`

## Exit criteria
Acceptance: Critical jobs monitored; synthetic failure alert tested.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP13.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
