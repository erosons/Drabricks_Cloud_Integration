# Data modelling

## Silver: conformed entities
- One table per business entity at its natural grain (trade, position, meter read, customer, invoice).
- Business keys are preserved, and surrogate keys are added only where history (SCD2) or multiple sources need them.
- History: SCD2 via `AUTO CDC ... STORED AS SCD TYPE 2` for entities whose history matters for reporting (counterparties, contracts, prices). SCD1 otherwise.
- Units, currencies and time zones are explicit columns. Timestamps are stored in UTC, with the market or local time zone as a separate column where it's needed.

## Gold: consumer models
- Star schemas (facts and conformed dimensions) for BI. Wide denormalised tables only for specific high-volume dashboards, and documented as such.
- Use **metric views** / a semantic layer for shared KPI definitions, so BI, Genie and APIs all get the same numbers.
- Every gold table documents its grain, keys, refresh cadence, owner and SLO (table comment + tags + `data_product_register.csv`).
- Constraints: declare `PRIMARY KEY` / `FOREIGN KEY` (informational) on gold dimensions and facts. They help BI tools and Genie.

## Naming inside schemas
`fact_{subject}`, `dim_{subject}`, `agg_{subject}_{grain}`, `bridge_{a}_{b}`, `vw_{purpose}` (see `registers/naming_standard.csv`).

## Genie / AI readiness
Gold tables used by Genie spaces need column comments, sample questions, trusted SQL examples, and a
metric view for any measure that has more than one plausible definition.
