# WP-19 | Terraform and CI/CD

Operational excellence | Account/workspace | Proposed owner: DevOps lead | Days 31–80 | Dependencies: 02,03

## Objective
Review state isolation, modules, bundles, deployment identity, approvals and drift checks.

## Execution checklist
- [ ] Review module ownership, state access, deployment identities and pipeline approvals.
- [ ] Pilot Terraform plan review and bundle validation in nonproduction.
- [ ] Test rollback or forward fix; enforce approved production promotion and drift review.

## Kit tooling (v3)
- `tools/tf_drift.py` (`import_blocks.tf`); `04_implementation/ci/*.yml`; ADR-0003/0004

## Exit criteria
Acceptance: Nonproduction deployment and rollback demonstrated.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP19.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
