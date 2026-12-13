# ADR-0004: Production workload identity and credentials

- **Status:** proposed
- **Date:** YYYY-MM-DD
- **Owner:** Data Tech Lead
- **Approver:** Security owner
- **Review date:** +6 months

## Context
WP-06 inventories PATs, service principals and job run-as identities. Long-lived tokens and jobs
running as individuals are common risks.

## Decision
- Production jobs and pipelines `run_as` a per-domain, per-environment service principal (`sp-dbx-{app}-{env}-run`).
- CI/CD authenticates with OAuth workload identity federation (GitHub Actions OIDC or Azure DevOps), using a separate deployment SP (`sp-dbx-{app}-{env}-deploy`). No secrets are stored in CI.
- PATs are disabled for prd workspaces, or limited to an exception group with a maximum lifetime of 90 days.
- Source-system credentials sit in Azure Key Vault-backed secret scopes or UC connections, with rotation owners in `control_register.csv`.

## Consequences
- Removes person-dependency and token sprawl; audit trails name a service identity.
- Migration effort: re-point existing jobs; tracked in the backlog under WP06.
