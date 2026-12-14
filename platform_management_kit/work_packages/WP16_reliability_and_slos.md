# WP-16 | Reliability and SLOs

Reliability | Workspace | Proposed owner: SRE lead | Days 15–45 | Dependencies: 01

## Objective
Classify workloads, dependencies and criticality; agree SLIs, SLOs and support ownership.

## Execution checklist
- [ ] Classify applications by business impact and dependencies.
- [ ] Agree measurable freshness, success and latency SLIs with owners.
- [ ] Define SLO windows, error budgets and escalation rules; obtain business approval.

## Kit tooling (v3)
- `slo_register.csv`; tiers in `asset_register.criticality`
- Interview guide: domain section

## Exit criteria
Acceptance: Business-approved criticality and SLO register.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP16.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
