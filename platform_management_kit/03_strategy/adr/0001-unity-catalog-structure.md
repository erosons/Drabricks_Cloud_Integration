# ADR-0001: Unity Catalog structure: catalog per domain and environment

- **Status:** proposed
- **Date:** YYYY-MM-DD
- **Owner:** Data Tech Lead
- **Approver:** Architecture board, Data governance lead
- **Review date:** +12 months

## Context
The as-built inventory (`06_as_built/generated/unity_catalog.md`) shows how catalogs are used
today. A structure is needed that isolates environments, maps to domain ownership, and works
with workspace bindings, cost attribution and fine-grained access.

## Options considered

| Option | Summary | Pros | Cons |
|---|---|---|---|
| A | Catalog per environment (`dev`, `prd`), schema per domain | Few catalogs | Domain ownership blurred; grants at schema level everywhere; hard to bind per domain |
| B | **Catalog per domain × environment** (`energy_prd`), schema per layer/subject | Clear ownership; workspace binding per env; clean grants and tags | More catalogs; needs IaC to create them |
| C | Catalog per layer (`bronze`, `silver`, `gold`) | Simple medallion view | Mixes domains and environments; weak isolation |

## Decision
We will use **Option B**: catalog `{domain}_{env}`, schema `{layer}_{subject}`, managed tables
by default, and one managed storage location per catalog. Each catalog is bound
(`isolation_mode = ISOLATED`) only to its environment's workspaces and owned by
`grp-dbx-{domain}-{env}-owner`. Implemented by `04_implementation/terraform/modules/uc_domain_catalog`.

## Consequences
- Positive: environment isolation enforced by the platform; grants and tags at catalog level; cost and ownership traceable.
- Negative: legacy catalogs need a migration path (register naming exceptions; plan with `tf_drift.py` imports).
- Compliance: `tools/validate_names.py` (Catalog/Schema regex); `08_uc_grants_and_ownership.sql` ownership check.
