# Testing and data quality

| Level | What | Where | When |
|---|---|---|---|
| Unit | Pure transformation functions, parsing, business rules | `tests/` with pytest (no cluster) | Every PR |
| Contract | Required columns, types, keys present | `expect_or_fail` in silver | Every run |
| Record validity | Ranges, enums, referential checks | `expect_or_drop` / quarantine table | Every run |
| Dataset | Freshness, volume, duplicates, distribution drift | Quality gate task / Lakehouse Monitoring | Every run / daily |
| Integration | Bundle deploys and runs end to end on tst data | CI on merge | Every merge |
| Reconciliation | Source vs target parity (migrations) | Reconciliation job → `reconciliation_register.csv` | Parallel run |

## Rules
- Silver tables have at least one contract expectation and one validity expectation.
- Dropped or quarantined record counts are monitored. A spike alerts the owner (it's never silent).
- Tier-0 and tier-1 gold tables have freshness and volume checks tied to an SLO in `slo_register.csv`.
- Data quality incidents follow the incident runbook and get a root-cause entry.
- Test data in dev is synthetic or masked. Production PII is never copied to dev.
