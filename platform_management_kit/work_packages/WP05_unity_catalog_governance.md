# WP-05 | Unity Catalog governance

Security | Metastore | Proposed owner: Data governance lead | Days 8–30 | Dependencies: 01,03

## Objective
Inventory grants, owners, storage credentials, external locations and classification; test persona access.

## Execution checklist
- [ ] Inventory catalogs, schemas, grants, owners, storage credentials and external locations.
- [ ] Map sensitive data classes to groups and approved access patterns.
- [ ] Test positive and negative access including direct storage bypass; document exceptions.

## Kit tooling (v3)
- `01_discovery/sql/08_uc_grants_and_ownership.sql`, `01_discovery/sql/10_table_estate.sql`
- `access_matrix.csv` incl. `storage_bypass` tests
- Target: ADR-0001, `05_standards/security_and_access.md`

## Exit criteria
Acceptance: Approved grants matrix and positive/negative access tests.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP05.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
