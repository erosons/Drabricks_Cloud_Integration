# 06 Enterprise as-built documentation

The as-built is the **verified record of what is deployed**. It has two halves that are kept
deliberately separate:

| Half | Location | Written by | Changes when |
|---|---|---|---|
| **Generated** (facts) | `generated/` | `tools/generate_as_built.py` from the registers | After every discovery run or approved change (`make as-built`) |
| **Curated** (intent) | `templates/` → copy to a client folder and fill in | Architects / Tech Lead | On design change; reviewed quarterly |

Curated documents link to generated pages and register IDs. They don't repeat inventory tables,
so the two halves can't drift apart.

## Document set by audience

| Doc | Audience | Source |
|---|---|---|
| `generated/index.md`: health indicators and inventory summary | Sponsor, all | generated |
| `templates/01_enterprise_architecture_hld.md` | Enterprise architecture, exec | curated + links |
| `templates/02_engineering_lld.md` | Platform engineering, SRE | curated + `generated/workspaces.md`, `network_topology.md`, `unity_catalog.md` |
| `templates/03_security_as_built.md` | Security, audit | curated + `generated/controls_and_evidence.md` |
| `templates/04_data_product_catalog.md` | Business, data consumers | `data_product_register.csv` + curated definitions |
| `templates/05_external_integration.md` | Integration owners | `integration_register.csv` + curated contracts |
| `templates/06_reference_topology.md` | Architecture (illustrative) | curated |
| `generated/ownership_gaps.md` | Platform lead (working list) | generated |
| `publication_and_maintenance.md` | Everyone: how docs are approved, published and refreshed | curated |

## Lifecycle

```mermaid
flowchart LR
  DISC[discover.py / tf_drift.py] --> REG[(registers/*.csv)]
  OWN[Owner walkthrough: verify rows] --> REG
  REG --> GEN[generate_as_built.py] --> G[generated/*.md]
  CUR[templates/*.md curated] --> SITE[mkdocs build]
  G --> SITE --> PUB[SharePoint / portal / PDF]
  CHG[Change record] -->|affected asset IDs| DISC
```

1. A change record (`change_register.csv`) lists the affected asset IDs and sets `docs_updated` when done.
2. After the change: rerun discovery for the affected scope, then `make as-built`.
3. Monthly drift review: rerun everything and diff `generated/` in the PR. The diff **is** the drift report.
4. Publication: `mkdocs build` produces the site. Approved audience views get a row in `publication_register.csv`.

## Rules
- `generated/` is never edited by hand. CI checks it rebuilds cleanly.
- Curated docs have **Status / Owner / Version / Evidence cutoff / Approver** headers. A document without an approver is a draft.
- Network addresses, identity IDs and security evidence go to restricted audiences only (see `publication_and_maintenance.md`).
- The original v2 HTML handbook is preserved in `legacy/Enterprise_As_Built_Handbook.html`.
