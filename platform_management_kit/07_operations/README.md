# 07 Operations: running the platform after handover

| Artefact | Use |
|---|---|
| [runbooks/incident_and_recovery.md](runbooks/incident_and_recovery.md) | Incident handling and the DR drill checklist → `dr_test_register.csv` |
| [runbooks/finops_weekly_review.md](runbooks/finops_weekly_review.md) | Weekly operating review agenda → `weekly_status.csv` |
| [runbooks/platform_change.md](runbooks/platform_change.md) | Standard change path for platform resources |
| `registers/slo_register.csv`, `alert_register.csv` | Service objectives and the alerts that protect them (seeded with platform alerts) |
| `01_discovery/sql/*.sql` | The same queries back the ops dashboards. Schedule them as a job and write the results to `ops_platform` tables |

## Recommended ops data product
Create an `ops_platform` schema in a platform catalog. Schedule the SQL pack daily as a job
(defined in a bundle from the template) that writes to tables. Build an AI/BI dashboard
on top with tabs for Cost, Attribution, Reliability, Warehouses, Security and Hygiene, and define
SQL alerts for each `alert_register.csv` row. That gives one telemetry source for discovery, ops and the monthly scorecard.
