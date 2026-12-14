# Policies as code

`cluster/*.json` holds compute policy definitions (WP-11). They are templates: `${environment}`,
`${max_workers}` and `${policy_name}` are filled in by the `compute_policies` Terraform module
with `templatefile()`. (`${max_workers}` is quoted in the JSON so the file stays valid JSON; the
module renders it as a number.)

| Policy | For | Key guardrails |
|---|---|---|
| `jobs_standard` | Production / scheduled jobs | job clusters only, UC access modes, approved node types, autoscale ceiling, spot with fallback, mandatory cost tags |
| `interactive_shared` | Shared notebooks / BI engineering | standard (shared) access mode, 10–60 min auto-termination, on-demand nodes, small ceiling |
| `single_node_dev` | Personal development | single node, dedicated access, 20 min default termination |

Before rollout: check node types against the region and quota; test representative workloads
(WP-11 step 3); record results in `control_register.csv` (domain `finops`). Serverless usage is
governed by **serverless usage/budget policies**, not compute policies; define those per domain
as part of WP-10/12.
