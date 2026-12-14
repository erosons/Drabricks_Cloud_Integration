# Ingestion standard

## Decision guide

```mermaid
flowchart TD
  A[New source] --> B{Managed Lakeflow Connect connector available?}
  B -- yes --> LC[Lakeflow Connect]
  B -- no --> C{Database with CDC needed?}
  C -- yes --> CDC[Log-based CDC tool → files/stream → Auto Loader → AUTO CDC / APPLY CHANGES]
  C -- no --> D{Files / object storage / SFTP?}
  D -- yes --> AL[Auto Loader from UC volume or external location]
  D -- no --> E{Event stream?}
  E -- yes --> ST[Structured Streaming from Event Hubs / Kafka]
  E -- no --> F{Query-in-place acceptable?}
  F -- yes --> FED[Lakehouse Federation (read-only bridge)]
  F -- no --> J[JDBC batch with a watermark column]
```

## Rules
1. **Land once, read many.** Each source lands in exactly one bronze schema. Downstream teams consume from silver or gold, not by re-extracting from the source.
2. **Watermarks are explicit.** CDC LSN/SCN, file path or modification time, or an `updated_at` column is stored on every bronze row.
3. **Replayable.** You can rebuild bronze from landing (files kept for the retention period) or from the CDC log within its retention. Document the replay method in `integration_register.csv`.
4. **Schema drift is expected.** Auto Loader uses `addNewColumns` plus a rescued-data column. Breaking changes fail the pipeline through an `expect_or_fail` contract in silver.
5. **Credentials** come from UC connections or Key Vault-backed secret scopes, never from notebooks or bundle files.
6. **Network.** Sources are reached over private connectivity. Any public endpoint needs a security exception.
7. **Register it.** Every new source adds a row to `integration_register.csv` (direction, protocol, frequency, replay, reconciliation, owner, SLO) and to `migration_inventory.csv` if it's part of a migration.

## Smart-meter / interval data note
High-volume interval data (for example 15-minute meter reads) should land as files or a stream and
go into bronze through Auto Loader. In silver, partition logically by read date and cluster by
meter/ESI ID. Late and corrected reads are handled as upserts keyed on (meter, interval_start, version).
