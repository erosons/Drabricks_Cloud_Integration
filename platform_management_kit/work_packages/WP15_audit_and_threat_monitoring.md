# WP-15 | Audit and threat monitoring

Security | Account/workspace | Proposed owner: Security lead | Days 21–60 | Dependencies: 08

## Objective
Monitor privilege changes, authentication and unusual access; integrate approved SIEM.

## Execution checklist
- [ ] Map audit actions to detection use cases and approved SIEM routing.
- [ ] Implement privilege-change and authentication detections with deduplication.
- [ ] Generate approved test event; verify ingestion, triage and evidence retention.

## Kit tooling (v3)
- `01_discovery/sql/07_audit_privileged_activity.sql` → SIEM detections; test events recorded in `control_register.csv` (domain `detection`)

## Exit criteria
Acceptance: Test security event received and triaged.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP15.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
