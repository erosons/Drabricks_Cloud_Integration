# Migration and modernization playbook

Use this when the platform is the target of a legacy migration, for example an Oracle ETRM /
data-warehouse estate. It assumes an incremental **Strangler Fig** approach: new capability is
built on Databricks slice by slice, consumers are moved over, and legacy components are
retired once parity is proven. The old system is never switched off in a single big-bang.

## 1. Inventory the source estate (`registers/migration_inventory.csv`)
For each source object, record the source system, object and type, size, row count and change
pattern (append, upsert, CDC, SCD2). Then record the downstream consumers (from lineage, query
logs and interviews) and the target asset once designed.

Starter queries for an Oracle source, run with a read-only account:

```sql
-- Size and row estimates per schema/table
SELECT owner, segment_name, segment_type, ROUND(SUM(bytes)/1024/1024/1024, 2) AS size_gb
FROM dba_segments WHERE owner NOT IN ('SYS','SYSTEM') GROUP BY owner, segment_name, segment_type
ORDER BY size_gb DESC;

SELECT owner, table_name, num_rows, last_analyzed FROM dba_tables WHERE owner NOT IN ('SYS','SYSTEM');

-- PL/SQL that holds business logic (needs code conversion, not just data copy)
SELECT owner, object_type, COUNT(*) FROM dba_objects
WHERE object_type IN ('PACKAGE','PACKAGE BODY','PROCEDURE','FUNCTION','TRIGGER','VIEW','MATERIALIZED VIEW')
  AND owner NOT IN ('SYS','SYSTEM') GROUP BY owner, object_type;

-- Change volume (helps choose CDC vs batch)
SELECT table_owner, table_name, inserts, updates, deletes, timestamp FROM dba_tab_modifications;
```

## 2. Slice and sequence
A **slice** is the smallest set of objects that delivers a consumer outcome end to end (for
example "daily position report" or "settlement extract"). Slice by consumer value, not by source
schema.

| Wave | Selection rule | Example |
|---|---|---|
| 0: foundations | Platform, ingestion framework, reconciliation harness | Landing, bronze for reference data |
| 1: low risk / high learning | Read-only analytics with tolerant consumers | Historical reporting marts |
| 2: core analytical | Most-used marts, shared conformed dimensions | Positions, P&L analytics |
| 3: operational / regulated | Settlement, billing, regulatory feeds | Only after waves 1–2 prove parity |
| 4: decommission | Legacy jobs, licences, storage | After the sign-off window |

## 3. Ingestion pattern per source

| Source characteristic | Pattern | Notes |
|---|---|---|
| Supported database with CDC | Lakeflow Connect (managed connector) | Preferred where the connector supports the source |
| Oracle with high change rate | Log-based CDC tool (e.g. GoldenGate, Debezium, partner) → files/stream → Auto Loader → `APPLY CHANGES` / `AUTO CDC` | Keep source SCN/LSN as a watermark |
| Slow-changing reference data | JDBC batch with a watermark column | Full refresh for small tables |
| Query-in-place during transition | Lakehouse Federation | Bridge only; not for heavy workloads |
| Files / SFTP / meter interval data | Auto Loader with schema evolution + rescue column | Volume-based landing |
| SaaS (CRM, ERP) | Lakeflow Connect or partner connector | Check API quotas |

## 4. Parallel run and reconciliation (`registers/reconciliation_register.csv`)
Every slice runs in parallel with legacy until it passes all of the checks below for N
consecutive business days. N is agreed per tier: 5 for tier 2, 20 for tier 0.

| Check | Method | Tolerance |
|---|---|---|
| Row count | per table, per business date | exact |
| Measure totals | sum of quantities, notional, amounts per business date and book | exact or ±0.01 currency |
| Hash sample | hash of key + columns on a random 1% sample | exact |
| Schema | column names, types and nullability vs contract | exact |
| Freshness | target available by SLO time | per SLO |
| Business KPI | report-level figures signed off by the data owner | owner-defined |

Automate the checks in a reconciliation job that writes to `reconciliation_register.csv` (or a
table). A slice cannot cut over without a `pass` history and the data owner's sign-off.

## 5. Cutover runbook (per slice)
1. Freeze legacy changes for the slice (change record raised).
2. Final incremental sync; run the reconciliation suite and attach the evidence.
3. Switch consumers (connection strings, semantic models, extracts). Keep legacy read-only.
4. Hypercare: elevated monitoring for 5–10 business days, with an agreed rollback trigger.
5. Decommission legacy objects after the sign-off window. Update `migration_inventory.csv` to `decommissioned`.

## 6. Code conversion
Inventory the PL/SQL by complexity. Convert set-based SQL to Databricks SQL or Lakeflow
Declarative Pipelines. Re-design procedural row-by-row logic rather than translating it line by
line. Conversion accelerators can be used, but every converted object still needs a
reconciliation check. Record conversion decisions as ADRs when they set a pattern.

## 7. Migration KPIs (monthly)
Objects by status · slices in parallel run / cut over · reconciliation pass rate · legacy cost
avoided · consumer incidents after cutover · lead time per slice.
