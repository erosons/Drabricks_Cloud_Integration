"""Lakeflow Declarative Pipeline: bronze (Auto Loader) -> silver with expectations.

Replace the example `trades` schema with your product's contract. Expectations follow
05_standards/testing_and_quality.md: `expect_or_drop` for record-level validity, `expect_or_fail`
for contract breaks, plain `expect` to monitor.
"""
import dlt
from pyspark.sql import functions as F

SOURCE = spark.conf.get("source_path")  # noqa: F821  (spark is injected by the runtime)


@dlt.table(name="bronze_trades_raw", comment="Raw files as landed; schema evolves, bad columns rescued.",
           table_properties={"quality": "bronze"})
def bronze_trades_raw():
    return (spark.readStream.format("cloudFiles")  # noqa: F821
            .option("cloudFiles.format", "json")
            .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
            .option("rescuedDataColumn", "_rescued_data")
            .load(SOURCE)
            .withColumn("_ingested_at", F.current_timestamp())
            .withColumn("_source_file", F.col("_metadata.file_path")))


@dlt.table(name="trades", comment="Conformed trades, one row per trade_id version.",
           table_properties={"quality": "silver"}, cluster_by=["trade_date"])
@dlt.expect_or_fail("contract_has_key", "trade_id IS NOT NULL")
@dlt.expect_or_drop("valid_quantity", "quantity IS NOT NULL")
@dlt.expect("no_rescued_data", "_rescued_data IS NULL")
def trades():
    return (dlt.read_stream("bronze_trades_raw")
            .select(F.col("trade_id").cast("string"),
                    F.to_date("trade_date").alias("trade_date"),
                    F.col("book").cast("string"),
                    F.col("quantity").cast("decimal(38,6)"),
                    F.col("price").cast("decimal(38,6)"),
                    "_rescued_data", "_ingested_at", "_source_file"))
