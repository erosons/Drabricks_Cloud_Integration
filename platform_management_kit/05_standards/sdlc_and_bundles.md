# SDLC and Databricks Asset Bundles

## Repositories
- **Platform IaC repo:** Terraform root modules (`account`, `workspace-{env}`, `uc-{domain}`). Owned by the platform team.
- **Data product repos:** one repo per domain (monorepo of bundles) or per product. Each bundle starts from `04_implementation/bundle_template`.
- **This kit:** standards, registers, as-built documentation.

## Branching and promotion

```mermaid
flowchart LR
  F[feature branch] -->|PR: tests + bundle validate + naming| M[main]
  M -->|auto deploy| T[tst workspace]
  T -->|release tag + approval| P[prd workspace]
  F -.->|bundle deploy -t dev, personal| D[dev workspace]
```

| Environment | Deployed by | Identity | Mode | Data |
|---|---|---|---|---|
| dev | Engineer (CLI) | Engineer | `development` (resources prefixed, schedules paused) | `{domain}_dev`, sampled or synthetic |
| tst | CI on merge to main | Deploy SP → run-as SP | default | `{domain}_tst`, production-like volumes; read-only bind to prd where approved |
| prd | CI on release, with approval | Deploy SP → run-as SP | `production` | `{domain}_prd` |

## Rules
1. Nothing reaches tst or prd except through CI. Workspace UI edits in prd count as drift; the bundle is the source of truth.
2. Bundle targets differ only in variables (host, catalog, run-as, schedules, sizes).
3. Production approval is a GitHub environment protection rule. The approver list matches the change authority in the RACI.
4. Every prd release has a change record (`change_register.csv`) that references the bundle version.
5. Rollback means redeploying the previous release tag. Data fixes use the pipeline's replay or backfill method. Never edit tables by hand.

## Metrics
Lead time (PR opened → prd), deployment frequency, change failure rate and time to restore. These come from CI and incident data and are reported monthly.
