# Network topology

> **Generated** by `tools/generate_as_built.py` from `registers/`. Do not edit — change the registers or rerun discovery.

Edges are derived from Azure Resource Graph properties. Management relationships (metastore assignment) are excluded; serverless/NCC paths must be documented in the curated LLD.

```mermaid
flowchart LR
  n8f8a534f57["pe-dfs-energy-prd-eus2-01"] -- placed_in --> nbc09d0c179["snet-pe-01"]
  n8f8a534f57["pe-dfs-energy-prd-eus2-01"] -- private_link (dfs) --> n590a039b9b["stacmeengprdeus201"]
  n835330d9d0["snet-dbx-host-01"] -- secured_by --> naf8511d75a["nsg-energy-dbx-prd-eus2-01"]
  neef63e0026["dbw-acme-energy-prd-eus2-01"] -- vnet_injected --> n59bf5e73ea["vnet-acme-data-prd-eus2-01"]
```

## Resource group

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| rg-acme-energy-prd-eus2-01 | eastus2 | sub1 |  |  |

## VNet

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| vnet-acme-data-prd-eus2-01 | eastus2 | sub1 |  |  |

## Subnet

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| snet-dbx-host-01 | eastus2 | sub1 |  |  |
| snet-pe-01 | eastus2 | sub1 |  |  |

## NSG

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| nsg-energy-dbx-prd-eus2-01 | eastus2 | sub1 |  |  |

## Private endpoint

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| pe-dfs-energy-prd-eus2-01 | eastus2 | sub1 |  |  |

## Storage account

| actual_name | region | subscription_id | owner_group | managed_by |
|---|---|---|---|---|
| stacmeengprdeus201 | eastus2 | sub1 | grp-platform |  |
