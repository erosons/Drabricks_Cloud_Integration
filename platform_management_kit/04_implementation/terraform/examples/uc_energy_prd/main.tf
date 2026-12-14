# Example root module for one domain/environment. Copy per domain; state per root module.
# Auth: workspace-level provider (UC securables are managed through a workspace bound to the metastore).

terraform {
  required_version = ">= 1.5"
  required_providers {
    databricks = {
      source  = "databricks/databricks"
      version = ">= 1.80"
    }
  }
  backend "azurerm" {} # supply via -backend-config in CI; never commit state
}

provider "databricks" {
  host = var.workspace_host
}

variable "workspace_host" {
  type = string
}

variable "workspace_id" {
  type = number
}

variable "storage_root" {
  type = string
}

module "energy_prd" {
  source        = "../../modules/uc_domain_catalog"
  domain        = "energy"
  environment   = "prd"
  storage_root  = var.storage_root
  workspace_ids = [var.workspace_id]
  properties    = { cost_center = "CC100", data_classification = "confidential" }
  schemas = {
    bronze_etrm    = { comment = "Raw ETRM landing (CDC)" }
    silver_trading = { comment = "Conformed trades, positions, curves" }
    gold_positions = { comment = "Position and P&L marts for BI" }
  }
}

module "policies" {
  source      = "../../modules/compute_policies"
  environment = "prd"
  policies = {
    jobs_standard      = { max_workers = 16, users = ["grp-dbx-energy-prd-engineer"] }
    interactive_shared = { max_workers = 4, users = ["grp-dbx-energy-prd-engineer"] }
  }
}
