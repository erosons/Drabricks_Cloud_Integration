# WP-10 | Cost attribution

FinOps | Account/workspace | Proposed owner: FinOps lead | Days 31–50 | Dependencies: 09

## Objective
Define owner, application, environment and cost center tags; map untaggable spend.

## Execution checklist
- [ ] Define mandatory tag vocabulary and owner mapping.
- [ ] Test supported tags on classic compute, jobs and serverless usage policies.
- [ ] Measure allocation coverage and maintain fallback mappings for untaggable usage.

## Kit tooling (v3)
- `01_discovery/sql/03_cost_attribution_coverage.sql`; `01_discovery/kql/security_posture.kql` block 5 (Azure tags)
- Tag keys: `05_standards/naming_and_tagging.md`; enforced by `policies/cluster/*.json`

## Exit criteria
Acceptance: Allocation report; proposed 98% attributed spend or approved exception.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP10.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
