# ADR-0002: Workspace topology

- **Status:** proposed
- **Date:** YYYY-MM-DD
- **Owner:** Data Tech Lead
- **Approver:** Architecture board, Security
- **Review date:** +12 months

## Context
Workspaces are the unit of environment isolation, network attachment and compute administration.
The current count, purpose and network pattern are in `06_as_built/generated/workspaces.md`.

## Options considered
See [target state §3](../target_state_architecture.md#3-workspace-topology-options-decide-in-adr-0002): env-only, env × domain group, hub-and-spoke.

## Decision
_To be decided after discovery._ Default proposal: **environment-only** workspaces (`dev`, `tst`,
`prd`) per region. A dedicated `prd` workspace is added only where a regulatory or segregation
requirement is documented (for example trading data with MNPI controls). Sandboxes are time-boxed
and kept out of production catalogs.

## Consequences
- Fewer workspaces to patch, monitor and secure; domain isolation is enforced through UC catalogs and bindings.
- Any new workspace needs an ADR amendment and goes through IaC.
