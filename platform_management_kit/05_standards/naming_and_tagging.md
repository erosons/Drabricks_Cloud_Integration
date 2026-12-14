# Naming and tagging standard — proposed v2.0
Use Naming_Standard.csv as the normative candidate matrix, subject to enterprise approval. Examples use fictional ACME, energy, production and East US 2. Use lowercase, stable abbreviations, two-digit sequence; use underscores for UC identifiers and hyphens for most Azure resources. Storage accounts require compact tokens. Environment codes: dev, tst, uat, prd, dr. Region codes must be mapped to actual Azure region names. Avoid personal names, secrets and sensitive classifications in names. Validate resource-specific length, characters, scope and availability against Azure/Databricks before deployment. Do not rename existing resources automatically; some require replacement. Record exceptions and migration impact in ADR and change register.

Required metadata where supported: environment, domain, application, owner_group, cost_center, criticality, data_classification, managed_by, repository, lifecycle. Where tags are unsupported, maintain equivalent inventory metadata. Do not put sensitive data in tags. Stable resource IDs, not names, are primary keys. Terraform module addresses are separate from deployed names. Enforce in CI for new resources; report legacy deviations first.

Reference: https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/resource-name-rules
Reference: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/resource-naming

## Machine-readable standard (v3)
The normative matrix is now `registers/naming_standard.csv`. Each row adds a `regex` column that
`tools/validate_names.py` enforces:

- `python tools/validate_names.py`: reports legacy deviations in `asset_register.csv`
- `python tools/validate_names.py --propose-exceptions`: drafts `naming_exceptions.csv` rows for approval
- CI: `tools/plan_names.py` + `validate_names.py --strict` block new non-compliant names in Terraform plans; the bundle CI template checks job and pipeline names.

To change a pattern, edit the CSV (pattern + regex + example). The test suite checks that every
example matches its own regex.

## Mandatory tag keys
`environment`, `domain`, `owner_group`, `cost_center` are mandatory, and compute policies enforce
them. `criticality`, `data_classification`, `managed_by`, `repository`, `lifecycle` are
recommended. Discovery maps these tag keys straight into `asset_register.csv` columns.
