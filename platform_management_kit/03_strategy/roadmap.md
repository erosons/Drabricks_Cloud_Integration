# Platform roadmap

The roadmap shows outcomes by horizon. The tasks behind it live in `registers/backlog.csv`, and
the decisions in `adr/`. Re-plan monthly and re-score maturity quarterly.

| Horizon | Theme | Outcomes | Exit evidence | Maturity capabilities |
|---|---|---|---|---|
| **0–30 days: Know** | Discover and baseline | Inventory with owners; drift classified; cost baseline; controls tested; findings report | Day-30 gate pack | All (scored) |
| **30–90 days: Stabilize** | Guardrails and visibility | Compute policies enforced; ≥98% spend attributed; budgets and alerts live; SLOs for critical jobs; security detections tested; DR drill | Day-60 / Day-90 gates | COST-01..03, REL-01..02, SEC-05 |
| **90–180 days: Standardize** | Everything as code | Platform ≥90% under Terraform; all new pipelines on the bundle template; CI checks enforced; as-built regenerated monthly | Drift report trend, CI adoption | OPS-01..05, GOV-02..03 |
| **180–365 days: Scale** | Self-service and modernization | Domain onboarding in < 1 day; migration waves 2–3 cut over; Genie / AI on governed gold; Delta Sharing for partners | Onboarding lead time, migration KPIs | INT-02..04, GOV-04..06, PERF-* |

## Now / next / later

| Now (this month) | Next (next 1–2 months) | Later (quarter+) |
|---|---|---|
| | | |

## Dependencies and constraints
Link to the `raid_register.csv` IDs that could move the roadmap: network changes, IdP changes,
contract renewal and program deadlines.
