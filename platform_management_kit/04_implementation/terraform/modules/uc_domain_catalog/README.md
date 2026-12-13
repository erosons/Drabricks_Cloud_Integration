# Module: uc_domain_catalog

Implements [ADR-0001](../../../../03_strategy/adr/0001-unity-catalog-structure.md). It creates one
`{domain}_{env}` catalog with:

- managed storage root (needs an existing external location covering `storage_root`)
- `ISOLATED` workspace bindings (read-write, plus optional read-only)
- group ownership: `{prefix}-{domain}-{env}-owner`
- default grants: reader, plus engineer (write in non-prd, read in prd); extra grants for run-as SPs
- schemas named `{layer}_{subject}` (validated) with optional per-schema grants

The account groups must already exist (SCIM from Entra ID). `databricks_grants` is
**authoritative**: grants added by hand are removed on the next apply. To adopt an existing
catalog, import it first (see the `import_blocks.tf` that `tools/tf_drift.py` generates).

```hcl
module "energy_prd" {
  source        = "../../modules/uc_domain_catalog"
  domain        = "energy"
  environment   = "prd"
  storage_root  = "abfss://managed-energy-prd@stacmeengprdeus201.dfs.core.windows.net/"
  workspace_ids = [1234567890123456]
  extra_catalog_grants = {
    "sp-dbx-etrm-prd-run-app-id" = ["USE_CATALOG", "USE_SCHEMA", "SELECT", "MODIFY", "CREATE_TABLE"]
  }
  schemas = {
    bronze_etrm    = { comment = "Raw ETRM landing" }
    silver_trading = {}
    gold_positions = { grants = { "grp-dbx-finance-prd-reader" = ["USE_SCHEMA", "SELECT"] } }
  }
}
```
