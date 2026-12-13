# Unity Catalog as-built

> **Generated** by `tools/generate_as_built.py` from `registers/`. Do not edit — change the registers or rerun discovery.

```mermaid
flowchart LR
  n7fa245f970[("ms_acme_eus2<br/>metastore")]
  nee7be6ad4a["energy_prd"]
  n7fa245f970 --> nee7be6ad4a
  ndbf16be767(["silver_trading"])
  nee7be6ad4a --> ndbf16be767
  n688b300643["el_energy_prd_landing"] -. authorized_by .-> naa357db44d["sc_energy_prd_managed"]
```

## Metastore

| actual_name | parent_asset_id | owner_group | environment | managed_by |
|---|---|---|---|---|
| ms_acme_eus2 |  | grp-dbx-platform-admin |  |  |

## Catalog

| actual_name | parent_asset_id | owner_group | environment | managed_by |
|---|---|---|---|---|
| energy_prd | ms-ms-1 | grp-energy | prd |  |

## Schema

| actual_name | parent_asset_id | owner_group | environment | managed_by |
|---|---|---|---|---|
| silver_trading | cat-energy_prd | grp-energy |  |  |

## External location

| actual_name | parent_asset_id | owner_group | environment | managed_by |
|---|---|---|---|---|
| el_energy_prd_landing |  | grp-admin |  |  |

## Storage credential

| actual_name | parent_asset_id | owner_group | environment | managed_by |
|---|---|---|---|---|
| sc_energy_prd_managed |  | grp-admin |  |  |

## Access tests

_None recorded._
