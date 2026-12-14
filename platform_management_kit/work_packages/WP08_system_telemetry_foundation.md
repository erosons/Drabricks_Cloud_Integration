# WP-08 | System telemetry foundation

Observability | Account/metastore | Proposed owner: Platform engineer | Days 5–20 | Dependencies: 01

## Objective
Validate system schemas, regional coverage, retention and least-privilege reader access.

## Execution checklist
- [ ] Check available system schemas and table permissions in each relevant region.
- [ ] Measure ingestion lag, earliest available dates and workspace coverage.
- [ ] Grant least-privilege reader access to operations identity and validate sample queries.

## Kit tooling (v3)
- `01_discovery/sql/01_system_table_coverage.sql`
- Grant `USE`/`SELECT` on system schemas to the ops identity; record in `control_register.csv`

## Exit criteria
Acceptance: Sample queries succeed; coverage gaps documented.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP08.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
