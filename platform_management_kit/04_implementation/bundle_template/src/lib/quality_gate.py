"""Post-pipeline quality gate: fails the job if freshness or volume checks breach thresholds.

Pure functions are unit-tested in tests/; the `main` entrypoint runs on Databricks.
"""
from __future__ import annotations

import argparse
import datetime as dt


def check_freshness(latest: dt.datetime | None, now: dt.datetime, max_age_hours: float) -> str | None:
    if latest is None:
        return "no data"
    age = (now - latest).total_seconds() / 3600
    return None if age <= max_age_hours else f"stale: {age:.1f}h > {max_age_hours}h"


def check_volume(today: int, trailing_avg: float, min_ratio: float = 0.5) -> str | None:
    if trailing_avg <= 0:
        return None
    ratio = today / trailing_avg
    return None if ratio >= min_ratio else f"volume drop: {today} vs avg {trailing_avg:.0f} ({ratio:.0%})"


def main() -> None:  # pragma: no cover - runs on Databricks
    from pyspark.sql import SparkSession
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--schema", required=True)
    ap.add_argument("--table", default="trades")
    ap.add_argument("--max-age-hours", type=float, default=26)
    a = ap.parse_args()
    spark = SparkSession.builder.getOrCreate()
    fqn = f"{a.catalog}.{a.schema}.{a.table}"
    row = spark.sql(f"""
        SELECT max(_ingested_at) AS latest,
               count_if(_ingested_at >= current_date()) AS today,
               count_if(_ingested_at >= date_sub(current_date(), 7) AND _ingested_at < current_date()) / 7 AS avg7
        FROM {fqn}""").first()
    errors = [e for e in (check_freshness(row.latest, dt.datetime.now(), a.max_age_hours),
                          check_volume(row.today, float(row.avg7 or 0))) if e]
    if errors:
        raise SystemExit(f"Quality gate failed for {fqn}: " + "; ".join(errors))
    print(f"Quality gate passed for {fqn}")


if __name__ == "__main__":
    main()
