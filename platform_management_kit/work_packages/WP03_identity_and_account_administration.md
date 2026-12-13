# WP-03 | Identity and account administration

Security | Account | Proposed owner: IAM lead | Days 1–20 | Dependencies: -

## Objective
Review SSO, SCIM, federation, admin groups and emergency access; test approved break-glass procedure.

## Execution checklist
- [ ] Export account admin and group membership; identify direct user grants.
- [ ] Validate SSO, provisioning and offboarding with test identities.
- [ ] Review emergency access with security; test approved procedure and record evidence.

## Kit tooling (v3)
- `discover.py account` → Entra group and Service principal assets
- `01_discovery/sql/07_audit_privileged_activity.sql` (admin changes)
- Record tests in `control_register.csv` (domain `identity`)

## Exit criteria
Acceptance: Privileged access approved; exceptions tracked.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP03.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
