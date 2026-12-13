# Medallion layers and domain organization

## Layers

| Layer | Schema prefix | Contents | Rules |
|---|---|---|---|
| Landing | volume `vol_landing_{source}` in `bronze_{source}` | Files as delivered | Immutable; retention per source contract; never queried by consumers |
| Bronze | `bronze_{source}` | Source-shaped tables, append-only, with `_ingested_at`, `_source_file` / `_source_lsn` | No business logic; schema evolution allowed; rescued-data column kept |
| Silver | `silver_{subject}` | Cleansed, de-duplicated, conformed, typed entities; CDC applied (SCD1/SCD2) | Expectations required; keys enforced; PII classified and tagged |
| Gold | `gold_{subject}` | Consumer-shaped: facts/dimensions, aggregates, feature tables, metric views | Owned by a data product; documented; SLO defined; the only layer exposed to BI, Genie and sharing |
| Sandbox | `sandbox_{team}` (dev only) | Exploration | Time-limited (auto-cleanup); never a production dependency |
| Ops | `ops_{purpose}` | Platform telemetry views, reconciliation results, quality metrics | Owned by the platform team |

## Domains
- A **domain** is a business area with an accountable owner (for example trading, retail, finance or corporate). It maps to catalogs `{domain}_{env}`.
- Cross-domain consumption reads another domain's **gold** through grants. Never copy data between domains, and never read their silver.
- Shared reference data (calendars, units, counterparties) lives in a `shared_{env}` catalog owned by the platform or the MDM team.

## Table defaults
- Managed Delta tables. Predictive optimization is enabled at catalog level. Use liquid clustering (`CLUSTER BY`) for tables over about 1 TB or with frequent selective filters.
- Every table and column in silver and gold has a comment. Gold tables carry tags `data_product`, `classification`, `owner_group`.
- No `SELECT *` views in gold. Views list their columns explicitly to protect consumers from upstream changes.

## Compliance check
`10_table_estate.sql` (format, managed vs external, comments), `08_uc_grants_and_ownership.sql`, and the naming validator on Catalog and Schema.
