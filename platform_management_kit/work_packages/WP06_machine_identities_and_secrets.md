# WP-06 | Machine identities and secrets

Security | Account/workspace | Proposed owner: IAM lead | Days 8–35 | Dependencies: 03

## Objective
Inventory service principals, PATs, OAuth and secret scopes; plan rotation and workload migration.

## Execution checklist
- [ ] Inventory service principals, job run-as identities, token metadata and secret scope ACLs without collecting secrets.
- [ ] Map credentials to workload owners and expiry; prioritize OAuth or supported federation.
- [ ] Pilot rotation in nonproduction; validate job continuity and rollback.

## Kit tooling (v3)
- `discover.py workspace` → raw `secret_scopes.json`, `token_metadata.json` (metadata only)
- Job `run_as` links in `unresolved_links.json` / dependency register
- Target: ADR-0004

## Exit criteria
Acceptance: Critical identities mapped; rotation tested; no unapproved credentials.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP06.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
