output "catalog_name" {
  value = databricks_catalog.this.name
}

output "schema_ids" {
  value = { for k, s in databricks_schema.this : k => s.id }
}

output "groups" {
  description = "Group names this module expects to exist."
  value       = { owner = local.owner_group, engineer = local.eng_group, reader = local.read_group }
}
