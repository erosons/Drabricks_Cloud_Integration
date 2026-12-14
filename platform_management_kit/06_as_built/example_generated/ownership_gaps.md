# Ownership and hygiene gaps

> **Generated** by `tools/generate_as_built.py` from `registers/`. Do not edit — change the registers or rerun discovery.


## Assets without owner_group (8)

| asset_id | resource_type | actual_name |
|---|---|---|
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01 | Resource group | rg-acme-energy-prd-eus2-01 |
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01/providers/microsoft.network/networksecuritygroups/nsg-energy-dbx-prd-eus2-01 | NSG | nsg-energy-dbx-prd-eus2-01 |
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01/providers/microsoft.network/privateendpoints/pe-dfs-energy-prd-eus2-01 | Private endpoint | pe-dfs-energy-prd-eus2-01 |
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01/providers/microsoft.network/virtualnetworks/vnet-acme-data-prd-eus2-01 | VNet | vnet-acme-data-prd-eus2-01 |
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01/providers/microsoft.network/virtualnetworks/vnet-acme-data-prd-eus2-01/subnets/snet-dbx-host-01 | Subnet | snet-dbx-host-01 |
| arm-/subscriptions/sub1/resourcegroups/rg-acme-energy-prd-eus2-01/providers/microsoft.network/virtualnetworks/vnet-acme-data-prd-eus2-01/subnets/snet-pe-01 | Subnet | snet-pe-01 |
| cp-555-P1 | Compute policy | cp-prd-engineer-jobs |
| ws-555 | Workspace | dbw-acme-energy-prd-eus2-01 |

## Unmanaged by IaC (0)

From `tools/tf_drift.py`.

_None recorded._

## Naming violations (1)

| asset_id | resource_type | name | rule |
|---|---|---|---|
| pl-555-pl1 | Pipeline | Silver Trades | ^pl\-[a-z0-9]+\-[a-z0-9]+(?:\-[a-z0-9]+)*\-(?:dev\|tst\|uat\|prd\|dr)\-[a-z0-9]+$ |

## Orphaned or drifted

_None recorded._
