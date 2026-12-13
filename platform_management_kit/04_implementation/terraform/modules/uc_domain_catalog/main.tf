# Unity Catalog domain catalog per ADR-0001: catalog {domain}_{env}, schemas {layer}_{subject},
# ISOLATED binding to this environment's workspaces, group ownership, least-privilege grants.

locals {
  catalog_name = "${var.domain}_${var.environment}"
  owner_group  = "${var.group_prefix}-${var.domain}-${var.environment}-owner"
  eng_group    = "${var.group_prefix}-${var.domain}-${var.environment}-engineer"
  read_group   = "${var.group_prefix}-${var.domain}-${var.environment}-reader"

  # Engineers build in non-prod; in prd only the run-as service principals (granted via
  # extra_catalog_grants) write, and engineers are readers.
  is_prd = contains(["prd", "dr"], var.environment)
  default_catalog_grants = merge(
    {
      (local.read_group) = ["USE_CATALOG", "USE_SCHEMA", "SELECT", "BROWSE"]
      (local.eng_group) = local.is_prd ? ["USE_CATALOG", "USE_SCHEMA", "SELECT", "BROWSE"] : [
        "USE_CATALOG", "USE_SCHEMA", "SELECT", "MODIFY", "CREATE_TABLE", "CREATE_VOLUME",
        "CREATE_FUNCTION", "CREATE_MATERIALIZED_VIEW", "READ_VOLUME", "WRITE_VOLUME", "BROWSE"
      ]
    },
    var.extra_catalog_grants
  )
}

resource "databricks_catalog" "this" {
  name           = local.catalog_name
  storage_root   = var.storage_root
  owner          = local.owner_group
  isolation_mode = "ISOLATED"
  comment        = var.comment != "" ? var.comment : "${var.domain} domain, ${var.environment} environment"
  properties = merge(var.properties, {
    domain      = var.domain
    environment = var.environment
    managed_by  = "terraform"
  })
}

resource "databricks_workspace_binding" "rw" {
  for_each       = toset([for id in var.workspace_ids : tostring(id)])
  securable_name = databricks_catalog.this.name
  securable_type = "catalog"
  workspace_id   = tonumber(each.value)
  binding_type   = "BINDING_TYPE_READ_WRITE"
}

resource "databricks_workspace_binding" "ro" {
  for_each       = toset([for id in var.read_only_workspace_ids : tostring(id)])
  securable_name = databricks_catalog.this.name
  securable_type = "catalog"
  workspace_id   = tonumber(each.value)
  binding_type   = "BINDING_TYPE_READ_ONLY"
}

# databricks_grants is authoritative for the securable: grants made outside Terraform are removed.
resource "databricks_grants" "catalog" {
  catalog = databricks_catalog.this.name
  dynamic "grant" {
    for_each = local.default_catalog_grants
    content {
      principal  = grant.key
      privileges = grant.value
    }
  }
}

resource "databricks_schema" "this" {
  for_each     = var.schemas
  catalog_name = databricks_catalog.this.name
  name         = each.key
  owner        = local.owner_group
  comment      = each.value.comment
  properties = {
    layer      = split("_", each.key)[0]
    managed_by = "terraform"
  }
}

resource "databricks_grants" "schema" {
  for_each = { for k, v in var.schemas : k => v if length(v.grants) > 0 }
  schema   = databricks_schema.this[each.key].id
  dynamic "grant" {
    for_each = each.value.grants
    content {
      principal  = grant.key
      privileges = grant.value
    }
  }
}
