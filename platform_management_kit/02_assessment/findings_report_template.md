# Platform assessment: findings and recommendations

Status: DRAFT · Author: Data Tech Lead · Evidence cutoff: [date] · Audience: Sponsor, architecture, security, finance · Classification: Confidential

> Keep the body to about 8 pages. Detail goes in the registers and is linked by ID. Every
> finding cites a `control_id`, `capability_id` or `evidence_id`.

## 1. Executive summary (one page)
- **Overall posture:** [one sentence, e.g. "Functional and well-adopted, but not yet governable at scale"]
- **Top three risks:** [risk, impact, ID] × 3
- **Top three opportunities:** [opportunity, value, ID] × 3
- **Decisions needed by [date]:** [decision, options, recommendation] × 1–3
- **Cost baseline:** [$/month list, $/month contract, % attributed, top drivers]

## 2. Scope and method
Platform scope (account ID, metastores, workspaces, subscriptions). Methods used: automated
inventory, Terraform reconciliation, system-table analysis, interviews (n=), control tests (n=).
Limitations and anything not assessed.

## 3. Platform at a glance
Link [`06_as_built/generated/index.md`](../06_as_built/generated/index.md) and paste its health-indicator table here.
Add the topology summary: number of workspaces by environment, metastores, catalogs and jobs, and the network pattern.

## 4. Maturity by pillar

| Pillar | Current | Target | Gap | p1 items |
|---|---|---|---|---|
| Data governance | | | | |
| Interoperability | | | | |
| Operational excellence | | | | |
| Security | | | | |
| Reliability | | | | |
| Performance | | | | |
| Cost optimization | | | | |

## 5. Findings
Repeat this block for each material finding, ordered by severity:

### F-01 [Title]: [Severity]
- **Observation:** what was found, stated as fact. [evidence_id]
- **Impact:** business or technical consequence; quantify where possible.
- **Root cause:** process, tooling or ownership gap.
- **Recommendation:** specific change; link the standard, template or ADR.
- **Effort / owner / target date:** S/M/L · [group] · [date]
- **Linked IDs:** control / capability / RAID

## 6. Cost findings
Baseline by workspace, product and SKU; attribution coverage; top untagged resources; quick wins
with estimated monthly savings and how each will be verified after the change.

## 7. Recommendations roadmap

| Horizon | Items | Outcome |
|---|---|---|
| 0–30 days (stabilize) | | |
| 30–90 days (standardize) | | |
| 90–180 days (scale) | | |

## 8. Risks, assumptions, decisions
Summarize from `raid_register.csv`. List the decisions requested, with options and a recommendation.

## Appendix
A. Evidence register extract · B. Control test results · C. Interview list (roles only) · D. Glossary
