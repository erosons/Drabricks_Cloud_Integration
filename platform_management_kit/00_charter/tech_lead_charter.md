# Data Tech Lead charter: Databricks platform

Status: DRAFT · Owner: Data Tech Lead · Approver: [Sponsor] · Version: 0.1 · Review: quarterly

## 1. Mandate
Own the technical direction, standards and delivery quality of the enterprise Databricks
platform from account to workspace. This covers how data is ingested, governed, transformed,
served and operated. Keep the as-built record of the platform current and evidence-backed.

## 2. Scope

| In scope | Out of scope (unless delegated) |
|---|---|
| Databricks account, metastores, workspaces, Unity Catalog | Enterprise identity provider configuration (Entra ID tenant) |
| Platform IaC (Terraform), bundles (DABs), CI/CD | Corporate network core (hub, firewall, ExpressRoute). Consulted only |
| Engineering standards: ingestion, medallion, pipelines, testing, SDLC | Business ownership of data products and definitions |
| Platform observability, FinOps, reliability, DR | Procurement and the Databricks commercial contract. Advisory only |
| As-built documentation and architecture decisions (ADRs) | Source-system remediation |
| Technical leadership of the engineers assigned to the platform and its migrations | People management, unless stated otherwise |

## 3. Decision rights

| Decision | Tech Lead | Escalate to |
|---|---|---|
| Engineering standards, patterns, templates | **Decides** | Architecture board if it crosses domains |
| ADRs within platform scope | **Decides**, after consultation | Enterprise architecture if it affects the enterprise landscape |
| Production changes | Recommends | Change Advisory Board / platform owner |
| Security exceptions | Recommends | Security owner (approves, sets expiry) |
| Spend above budget, new SKUs, capacity commitments | Recommends | Sponsor / FinOps |
| Data product definitions, access approvals | Advises | Business owner / data steward |

## 4. Success measures (90 days)

| Measure | Baseline (Day 15) | Target (Day 90) | Source |
|---|---|---|---|
| tier0/1 assets with verified owner | _measure_ | 100% | `06_as_built/generated/index.md` |
| Platform assets under IaC (terraform/bundle) | _measure_ | ≥ 80%, with an import plan for the rest | `tools/tf_drift.py` |
| Spend attributed to an owner / cost center | _measure_ | ≥ 98% or approved exception | `sql/03_cost_attribution_coverage.sql` |
| Critical controls tested with evidence | _measure_ | 100% tested; gaps owned and dated | `control_register.csv` |
| Critical jobs with an SLO and a tested alert | _measure_ | 100% | `slo_register.csv`, `alert_register.csv` |
| Recovery drill for one tier0 workload | none | Executed; RTO/RPO measured | `dr_test_register.csv` |
| Lead time for a pipeline change, dev → prd | _measure_ | Agreed target set; trend reported | CI metrics |

## 5. Operating rhythm
- **Daily:** triage blockers and incidents (15 min).
- **Weekly:** platform review ([runbook](../07_operations/runbooks/finops_weekly_review.md)). Update `weekly_status.csv` and RAID.
- **Fortnightly:** design authority. Review ADRs, standards changes and exceptions.
- **Monthly:** sponsor scorecard covering KPIs above, spend vs budget, risk heat map and decisions needed.
- **Quarterly:** refresh the roadmap, re-score maturity and review this charter.

## 6. Delivery gates
See [delivery plan](delivery_plan.md). Day 15 inventory · Day 30 assessment · Day 60 pilots · Day 90 handover.

## 7. Working agreements
- Recommendations come with evidence. Where something is unknown, it's logged as a finding.
- No production change without a change record, test evidence and a rollback or forward-fix plan.
- Standards are published as code or templates wherever possible, so they can be enforced in CI.
- Documentation lives in this repository. Published views are generated from it.

## 8. Signatures
| Role | Name | Date |
|---|---|---|
| Sponsor | | |
| Data Tech Lead | | |
| Security owner | | |
| Enterprise architect | | |
