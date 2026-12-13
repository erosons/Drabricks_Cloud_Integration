# WP-04 | Workspace isolation

Security | Workspace | Proposed owner: Platform engineer | Days 8–30 | Dependencies: 01,03

## Objective
Review entitlements, environment separation, workspace admins and catalog bindings.

## Execution checklist
- [ ] Map workspace environments and account group assignments.
- [ ] Inspect workspace entitlements, admin membership and catalog bindings.
- [ ] Test allowed and denied access across environments using nonprivileged personas.

## Kit tooling (v3)
- `discover.py workspace` per workspace; `01_discovery/sql/08_uc_grants_and_ownership.sql`
- Persona tests → `access_matrix.csv` (`test_type=negative` across environments)
- Target: ADR-0002, `uc_domain_catalog` bindings

## Exit criteria
Acceptance: Isolation tests pass; exceptions approved.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP04.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
