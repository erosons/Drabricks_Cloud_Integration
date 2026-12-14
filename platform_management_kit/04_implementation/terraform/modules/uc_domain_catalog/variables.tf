variable "domain" {
  description = "Business domain token, lowercase (e.g. energy). Used in catalog and group names."
  type        = string
  validation {
    condition     = can(regex("^[a-z][a-z0-9]{1,20}$", var.domain))
    error_message = "domain must be lowercase alphanumeric, 2-21 chars."
  }
}

variable "environment" {
  description = "SDLC environment."
  type        = string
  validation {
    condition     = contains(["dev", "tst", "uat", "prd", "dr"], var.environment)
    error_message = "environment must be one of dev, tst, uat, prd, dr."
  }
}

variable "storage_root" {
  description = "abfss:// URL for the catalog's managed storage. Must sit under an existing external location."
  type        = string
}

variable "workspace_ids" {
  description = "Workspace IDs the catalog is bound to (catalog is ISOLATED). Usually the workspaces of this environment only."
  type        = list(number)
}

variable "read_only_workspace_ids" {
  description = "Optional workspaces with read-only binding (e.g. prd catalog read from a tst workspace for testing)."
  type        = list(number)
  default     = []
}

variable "schemas" {
  description = "Schemas to create, keyed by name ({layer}_{subject}). Each may add extra grants beyond the catalog-level defaults."
  type = map(object({
    comment = optional(string, "")
    grants  = optional(map(list(string)), {})
  }))
  default = {}
  validation {
    condition     = alltrue([for k in keys(var.schemas) : can(regex("^(bronze|silver|gold|sandbox|ops)_[a-z0-9_]+$", k))])
    error_message = "schema names must match {layer}_{subject}, layer in bronze|silver|gold|sandbox|ops."
  }
}

variable "group_prefix" {
  description = "Prefix of account groups. Groups are expected to exist (SCIM-synced): {prefix}-{domain}-{env}-{owner|engineer|reader}."
  type        = string
  default     = "grp-dbx"
}

variable "extra_catalog_grants" {
  description = "Additional catalog grants: principal => privileges."
  type        = map(list(string))
  default     = {}
}

variable "properties" {
  description = "Catalog properties / tags (cost_center, data_classification, ...)."
  type        = map(string)
  default     = {}
}

variable "comment" {
  type    = string
  default = ""
}
