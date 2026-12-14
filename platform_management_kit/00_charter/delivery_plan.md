# 90-day delivery plan

This is the governing plan. The original Word plan and Excel tracker are kept unchanged in
[`legacy/`](../legacy/). From v3 onward, the source of truth is `registers/backlog.csv`: 84
tasks across the 20 work packages, the as-built track (AB01–09) and the lifecycle tasks below.

## Phases

```mermaid
gantt
  dateFormat  X
  axisFormat  Day %s
  section Mobilize
  Charter, access, interviews      :m, 0, 10
  section Discover
  Automated inventory + drift      :d1, 3, 12
  Telemetry baseline (SQL pack)    :d2, 3, 15
  section Assess
  Controls, maturity scoring       :a, 10, 30
  Findings report                  :milestone, 30, 0
  section Strategize
  Target state, ADRs, roadmap      :s, 25, 45
  Migration inventory and waves    :s2, 20, 45
  section Implement
  Guardrails, attribution, alerts  :i1, 31, 60
  Standards + templates + CI       :i2, 30, 70
  First migration slice (parallel) :i3, 45, 90
  section Operate / handover
  DR drill, SLOs, runbooks         :o, 46, 85
  As-built publication, handover   :h, 60, 90
```

## Gates

| Gate | Evidence required | Approver | Kit artefacts |
|---|---|---|---|
| **Day 10: mobilized** | Access confirmed, scope and owners named, urgent risks raised | Sponsor / platform owner | charter signed, `raid_register.csv` |
| **Day 15: inventory** | Account→workspace inventory with owners; drift classified | Platform owner | `asset_register.csv`, `generated/index.md` |
| **Day 30: assessment** | Architecture baseline, cost baseline, controls tested, maturity scored | Architecture / finance / security | `findings_report`, `maturity_scorecard.csv`, `control_register.csv` |
| **Day 45: strategy** | Target state, ADRs, roadmap, migration waves agreed | Sponsor / architecture board | `03_strategy/*`, `adr_register.csv` |
| **Day 60: pilots** | Guardrails, attribution, budgets, security alerts and bundle template tested in non-prod | Platform owner / security | `control_register.csv`, `alert_register.csv` |
| **Day 90: handover** | DR drill, SLOs, runbooks, published as-built, next-quarter backlog | Sponsor / service owner | `dr_test_register.csv`, `06_as_built/`, `backlog.csv` |

Dates are counted from mobilization. Later gates can accept partial outputs from earlier ones if
the gaps are logged. The client keeps production change authority throughout.

## Cadence
Daily: blockers and incidents. Weekly: tracker, dependencies, risks and spend. Fortnightly:
design authority. Monthly: sponsor scorecard. Escalate critical exposure immediately through the
client incident process.

## Work package index

| WP | Title | Days | Phase |
|---|---|---|---|
| [01](../work_packages/WP01_inventory.md) | Inventory | 1–14 | Discover |
| [02](../work_packages/WP02_as_built_architecture.md) | As-built architecture | 1–30 | Discover |
| [03](../work_packages/WP03_identity_and_account_administration.md) | Identity and account administration | 1–20 | Assess |
| [04](../work_packages/WP04_workspace_isolation.md) | Workspace isolation | 8–30 | Assess |
| [05](../work_packages/WP05_unity_catalog_governance.md) | Unity Catalog governance | 8–30 | Assess |
| [06](../work_packages/WP06_machine_identities_and_secrets.md) | Machine identities and secrets | 8–35 | Assess |
| [07](../work_packages/WP07_network_security.md) | Network security | 8–35 | Assess |
| [08](../work_packages/WP08_system_telemetry_foundation.md) | System telemetry foundation | 5–20 | Discover |
| [09](../work_packages/WP09_cost_baseline.md) | Cost baseline | 15–30 | Discover |
| [10](../work_packages/WP10_cost_attribution.md) | Cost attribution | 31–50 | Implement |
| [11](../work_packages/WP11_compute_guardrails.md) | Compute guardrails | 31–55 | Implement |
| [12](../work_packages/WP12_budgets_and_anomalies.md) | Budgets and anomalies | 31–55 | Implement |
| [13](../work_packages/WP13_job_and_pipeline_monitoring.md) | Job and pipeline monitoring | 21–50 | Implement |
| [14](../work_packages/WP14_compute_and_sql_monitoring.md) | Compute and SQL monitoring | 21–55 | Implement |
| [15](../work_packages/WP15_audit_and_threat_monitoring.md) | Audit and threat monitoring | 21–60 | Implement |
| [16](../work_packages/WP16_reliability_and_slos.md) | Reliability and SLOs | 15–45 | Strategize |
| [17](../work_packages/WP17_disaster_recovery.md) | Disaster recovery | 46–85 | Implement |
| [18](../work_packages/WP18_data_quality_controls.md) | Data quality controls | 46–75 | Implement |
| [19](../work_packages/WP19_terraform_and_ci_cd.md) | Terraform and CI/CD | 31–80 | Implement |
| [20](../work_packages/WP20_operating_model.md) | Operating model | 1–90 | Operate |
