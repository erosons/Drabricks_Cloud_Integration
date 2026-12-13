# Compute policies from 04_implementation/policies/cluster/*.json (WP-11).
# Policy JSON files are templates; this module renders them per environment and grants CAN_USE.

variable "environment" {
  type = string
  validation {
    condition     = contains(["dev", "tst", "uat", "prd", "dr"], var.environment)
    error_message = "environment must be one of dev, tst, uat, prd, dr."
  }
}

variable "policy_dir" {
  description = "Directory containing policy JSON templates."
  type        = string
  default     = null
}

variable "policies" {
  description = "Policies to create: key = JSON file stem. users = groups granted CAN_USE."
  type = map(object({
    max_workers = optional(number, 8)
    users       = list(string)
    description = optional(string, "")
  }))
}

locals {
  dir = coalesce(var.policy_dir, "${path.module}/../../../policies/cluster")
  rendered = {
    for k, p in var.policies : k => replace(
      templatefile("${local.dir}/${k}.json", {
        environment = var.environment
        policy_name = "cp-${var.environment}-${replace(k, "_", "-")}"
        max_workers = p.max_workers
      }),
      "\"${p.max_workers}\"", tostring(p.max_workers) # unquote numeric placeholder
    )
  }
}

resource "databricks_cluster_policy" "this" {
  for_each    = var.policies
  name        = "cp-${var.environment}-${replace(each.key, "_", "-")}"
  description = each.value.description
  definition  = jsonencode(jsondecode(local.rendered[each.key])) # normalise + validate JSON
}

resource "databricks_permissions" "use" {
  for_each          = var.policies
  cluster_policy_id = databricks_cluster_policy.this[each.key].id
  dynamic "access_control" {
    for_each = toset(each.value.users)
    content {
      group_name       = access_control.value
      permission_level = "CAN_USE"
    }
  }
}

output "policy_ids" {
  value = { for k, p in databricks_cluster_policy.this : k => p.id }
}
