# Registers

Every register is a CSV in this folder. Its columns, key, required fields, allowed values and
foreign keys are defined in [`schema/registers.yaml`](schema/registers.yaml) and enforced by
`tools/validate_registers.py` (`make validate`, and in CI).

**Why CSV:** you can diff and review it in a PR, it opens in Excel, it loads into Databricks (`read_files`) for
dashboards, and the scripts can upsert it. Edit in Excel if you like, but save as CSV UTF-8 and keep the header.

**IDs link everything:** `asset_id` is referenced by dependencies, integrations, controls, SLOs and exceptions.
`evidence_id` must resolve in `evidence_register.csv`.

## Inventory

| File | Key | Purpose | Columns |
|---|---|---|---|
| `asset_register.csv` | `asset_id` | Every account, cloud and Databricks asset. Replaces v1 Asset_Inventory + v2 Asset_Register. | 21 |
| `dependency_register.csv` | `dependency_id` |  | 10 |
| `integration_register.csv` | `integration_id` |  | 14 |
| `data_product_register.csv` | `product_id` |  | 13 |

## Security

| File | Key | Purpose | Columns |
|---|---|---|---|
| `access_matrix.csv` | `access_id` |  | 11 |
| `control_register.csv` | `control_id` | Merges v1 Control_Register and v2 Security_Evidence. | 15 |

## Operations

| File | Key | Purpose | Columns |
|---|---|---|---|
| `slo_register.csv` | `slo_id` |  | 11 |
| `alert_register.csv` | `alert_id` |  | 10 |
| `dr_test_register.csv` | `test_id` |  | 11 |
| `cost_allocation.csv` | `allocation_id` |  | 12 |

## Delivery and governance

| File | Key | Purpose | Columns |
|---|---|---|---|
| `backlog.csv` | `task_id` | Merges v1 Technical_Backlog and v2 Roadmap_Extension into one task register. | 9 |
| `raid_register.csv` | `raid_id` |  | 11 |
| `adr_register.csv` | `adr_id` | Index only. The decision body lives in 03_strategy/adr/NNNN-*.md. | 9 |
| `change_register.csv` | `change_id` |  | 10 |
| `evidence_register.csv` | `evidence_id` | Every evidence_id referenced anywhere must resolve here. | 8 |
| `weekly_status.csv` | `week` |  | 8 |
| `publication_register.csv` | `document_id` |  | 10 |

## Assessment and strategy

| File | Key | Purpose | Columns |
|---|---|---|---|
| `maturity_scorecard.csv` | `capability_id` |  | 9 |
| `migration_inventory.csv` | `object_id` | Source-system object inventory for migration / modernization programs. | 13 |
| `reconciliation_register.csv` | `recon_id` |  | 9 |

## Standards

| File | Key | Purpose | Columns |
|---|---|---|---|
| `naming_standard.csv` | `resource_type` |  | 5 |
| `naming_exceptions.csv` | `exception_id` |  | 10 |

## v1/v2 → v3 mapping

| v1/v2 file | v3 register |
|---|---|
| 04_Registers/Asset_Inventory.csv + 06/Asset_Register.csv | asset_register.csv |
| 04_Registers/Control_Register.csv + 06/Security_Evidence.csv | control_register.csv |
| 04_Registers/Technical_Backlog.csv + 06/Roadmap_Extension.csv | backlog.csv (all 60 + 9 tasks migrated, plus 15 lifecycle tasks) |
| 04_Registers/ADR.csv | adr_register.csv (index) + 03_strategy/adr/*.md |
| 06/Business_Products.csv | data_product_register.csv |
| 06/Naming_Standard.csv | naming_standard.csv (+ regex column) |
| Access_Matrix, Alert, Change, Cost_Allocation, DR_Test, SLO, Weekly_Status, Dependency, Integration, Naming_Exceptions, Publication | same name, snake_case columns |
| new | raid, evidence, maturity_scorecard, migration_inventory, reconciliation |
