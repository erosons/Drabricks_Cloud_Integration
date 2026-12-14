# Databricks Platform Kit: discovery, strategy, implementation and as-built

**v3.0** · A Data Tech Lead's toolkit for taking ownership of an **existing** Azure Databricks
platform (account → metastore → workspaces → Unity Catalog → workloads). It covers discovering
what's there, assessing it, setting direction, enforcing standards, and keeping an
evidence-backed **enterprise as-built** current.

> Everything is template or fictional until it's verified against a real platform. Client
> facts, IDs and evidence belong in the client's copy of this repo (or its evidence store),
> never in a public one.

## The lifecycle

```mermaid
flowchart LR
  C[00 Charter<br/>mandate, RACI, gates] --> D[01 Discovery<br/>scripts, SQL, KQL, interviews]
  D --> A[02 Assessment<br/>maturity, controls, findings]
  A --> S[03 Strategy<br/>target state, ADRs, roadmap, migration]
  S --> I[04 Implementation<br/>Terraform, policies, bundles, CI]
  S --> ST[05 Standards<br/>engineering rules + checks]
  I --> AB[06 As-built<br/>generated + curated]
  ST --> AB
  AB --> O[07 Operations<br/>runbooks, SLOs, alerts]
  O -->|change + rediscovery| D
  R[(registers/*.csv<br/>single source of truth)] --- D & A & S & AB & O
```

| Folder | What you get | Gate |
|---|---|---|
| [`00_charter/`](00_charter/) | Tech-lead charter, decision rights, RACI, 90-day plan | Day 10 |
| [`01_discovery/`](01_discovery/) | Playbook, interview guide, system-table SQL pack, Resource Graph KQL | Day 15 |
| [`02_assessment/`](02_assessment/) | Well-Architected maturity scorecard (35 capabilities), rubric, findings report | Day 30 |
| [`03_strategy/`](03_strategy/) | Target-state architecture, roadmap, ADRs, migration playbook | Day 45 |
| [`04_implementation/`](04_implementation/) | Terraform modules (UC, compute policies), policy JSON, bundle template, CI/CD | Day 60 |
| [`05_standards/`](05_standards/) | Naming, medallion, ingestion, pipelines, SDLC, testing, modelling, security, sharing/AI | Day 60 |
| [`06_as_built/`](06_as_built/) | Generated pages (inventory, topology, UC, controls, gaps) + curated HLD/LLD/security/product/integration templates | Day 90 |
| [`07_operations/`](07_operations/) | Incident/DR, weekly review, change runbooks; seeded alerts | Day 90 |
| [`work_packages/`](work_packages/) | The 20 execution guides (WP01–20), linked to the tooling | – |
| [`registers/`](registers/) | 22 CSV registers with one schema and validation | – |
| [`tools/`](tools/) | Discovery, drift, generation and validation scripts, with tests | – |
| [`legacy/`](legacy/) | Original v1/v2 Word, Excel and HTML, unchanged | – |

## Quick start

```bash
cd platform_management_kit
make install                      # databricks-sdk, pyyaml, pytest, mkdocs-material
make check                        # validate registers, run offline tests, naming report
make demo                         # fictional example -> 06_as_built/example_generated/

# With platform access (read-only; see 01_discovery/README.md#access-checklist)
cp 01_discovery/discovery_config.example.yaml 01_discovery/discovery_config.yaml   # edit profiles
make discover                     # account + workspaces + Azure -> registers
terraform show -json > state_prd.json   # in each Terraform root module
make drift STATES="state_prd.json"      # managed / unmanaged / missing + import blocks
make as-built                     # regenerate 06_as_built/generated/
make serve                        # browse everything as a site (mkdocs)
```

## Design choices
- **Registers are the spine.** Discovery writes them, owners verify them, generation reads them, and CI validates them. IDs, not names, link everything.
- **Facts are generated; intent is curated.** No hand-maintained inventory tables, so the as-built can't silently go stale.
- **Read-only by default.** Discovery never changes the platform. Secrets and tokens are collected as metadata only. Raw output and Terraform state are git-ignored.
- **Every standard has a check.** Naming regexes, register schema, bundle validation, compute policies and grant queries.
- **Adopt, don't rebuild.** For a platform that already exists, `tf_drift.py` produces `import {}` blocks so it can come under IaC without being recreated.

## Limitations
- The scripts are tested offline against fakes and fixtures. Run them in non-prod first, and check the system-table columns with `DESCRIBE`, because schemas change.
- The Terraform modules haven't been applied here. CI runs `fmt`/`validate`; test in a non-prod workspace.
- Commercial rates, regions, node types and policy limits are placeholders until you validate them.
- Landing-zone / workspace provisioning IaC lives in a dedicated platform repo, not in this kit.

Official references: [Databricks docs](https://docs.databricks.com/) · [Well-Architected Lakehouse](https://docs.databricks.com/aws/en/lakehouse-architecture/) · [Azure naming rules](https://learn.microsoft.com/azure/azure-resource-manager/management/resource-name-rules)
