# Discovery SQL pack (read-only)

Run these in a SQL warehouse as an identity that has `USE` + `SELECT` on the `system` catalog
schemas below (granted by a metastore admin, WP-08). Every query is `SELECT`-only. Export each result to
CSV, store it in the evidence location, and add an `evidence_register.csv` row.

| File | Work package | Answers |
|---|---|---|
| 01_system_table_coverage.sql | WP-08 | Which system schemas are enabled, and how far back the data goes |
| 02_cost_baseline.sql | WP-09 | 90-day list-price cost by workspace, product and SKU |
| 03_cost_attribution_coverage.sql | WP-10 | Share of spend that carries the mandatory tags |
| 04_compute_inventory.sql | WP-11 | Current all-purpose and job compute config vs guardrails |
| 05_job_reliability.sql | WP-13 | Failure rate, duration p95 and retries per job |
| 06_warehouse_and_query.sql | WP-14 | Warehouse queueing, spill and the most expensive users |
| 07_audit_privileged_activity.sql | WP-15 | Grants, admin changes, token creation and failed logins |
| 08_uc_grants_and_ownership.sql | WP-05 | Who owns and who can read what (feeds access_matrix.csv) |
| 09_lineage_and_usage.sql | WP-02 / migration | Table lineage, unused tables and inbound sources |
| 10_table_estate.sql | WP-05 / WP-18 | Table formats, managed vs external, stale tables |

Notes
* System tables are regional: run once per metastore region and union the results.
* `list_prices` is **list** price. Join your contract rates (registers/cost_allocation.csv) before you report to finance.
* Billing rows can contain corrections (`record_type`). Always aggregate `usage_quantity`; never count rows.
* Validate the column names against `DESCRIBE TABLE`. System table schemas change between releases.
