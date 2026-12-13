# CI/CD templates

| File | Copy to | Does |
|---|---|---|
| `bundle-ci-cd.yml` | each data-product repo | tests, `bundle validate`, naming check; deploys tst on merge and prd on release (with approval) |
| `terraform-plan-apply.yml` | platform IaC repo | fmt, validate and plan per root module; naming check on planned resources; gated apply |

Both authenticate with **OIDC federation**, so no long-lived secrets are stored in CI (ADR-0004).
The kit's own checks run in `.github/workflows/platform-kit-ci.yml` at the repository root.
