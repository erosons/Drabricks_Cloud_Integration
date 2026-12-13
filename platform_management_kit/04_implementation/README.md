# 04 Implementation: standards made executable

The platform already exists. This folder holds what you need to **bring it under control and
change it safely**, not to rebuild it.

| Path | What | Linked to |
|---|---|---|
| `terraform/modules/uc_domain_catalog` | Catalog per domain × env, bindings, group ownership, grants, schemas | ADR-0001, WP-04/05 |
| `terraform/modules/compute_policies` | Renders `policies/cluster/*.json` per environment; grants CAN_USE | WP-11 |
| `terraform/examples/uc_energy_prd` | Example root module wiring both modules | ADR-0003 |
| `policies/cluster/` | Compute policy templates (jobs, shared interactive, single-node dev) | WP-11, COST-02 |
| `bundle_template/` | Data product bundle: serverless pipeline + job + quality gate + tests | ADR-0003, 05_standards |
| `ci/` | GitHub Actions templates for bundles and Terraform, with OIDC and naming gates | ADR-0004, WP-19 |

**Landing zone / workspace IaC.** Account, Azure networking and workspace provisioning belong in
a dedicated platform IaC repository (for example `erosons/databricks-azure-terraform-repo`). The
modules here start at Unity Catalog and compute governance, which is the layer a Data Tech Lead
usually owns on a platform that is already built.

**Adopting existing resources.** Run `tools/tf_drift.py`, review `import_blocks.tf`, add the
blocks to the right root module, then `terraform plan -generate-config-out=generated.tf`. Move
the generated config into the modules over time.

> These modules haven't been applied against a live workspace in this repository. Run
> `terraform init && terraform validate` (CI does this) and test in non-prod first.
