# Controls and evidence

> **Generated** by `tools/generate_as_built.py` from `registers/`. Do not edit — change the registers or rerun discovery.

## Status by domain

| Domain | Pass | Partial | Fail | Exception | Not tested |
|---|---|---|---|---|---|
| finops |  | 1 |  |  |  |
| identity | 1 |  |  |  |  |
| network |  |  | 1 |  |  |

## Open findings (severity order)

| control_id | domain | requirement | gap | severity | owner | due_date | evidence_id |
|---|---|---|---|---|---|---|---|
| SEC-NET-01 | network | Workspace public network access disabled | publicNetworkAccess=Enabled | high | Network lead |  |  |
| FIN-01 | finops | All-purpose compute governed by policy | 1 of 1 shared clusters has policy; tags missing | medium | Platform engineer |  |  |
