# Pipeline standard

## Default building blocks
- **Lakeflow Declarative Pipelines** (formerly DLT) for bronze → silver → gold transformations. Use serverless by default.
- **Lakeflow Jobs** for orchestration, including non-pipeline tasks such as quality gates, exports, ML and notifications.
- **Notebooks** are for exploration only. Production code lives in `.py` / `.sql` files inside a bundle.

## Rules
1. **Idempotent.** Re-running any task for the same input produces the same output: `MERGE` / `AUTO CDC` on keys; no blind `INSERT`; streaming checkpoints owned by the pipeline.
2. **One owner, one bundle.** A pipeline belongs to exactly one data product bundle and one owner group.
3. **Run as a service principal** in tst/prd (ADR-0004). Never as a person.
4. **Bounded.** Every job sets `timeout_seconds`, `max_concurrent_runs`, retries for transient failures only, and a duration health rule.
5. **Observable.** Failure notifications go to the owner route in `alert_register.csv`. Freshness and volume are checked by a quality gate (see the bundle template). Expectation metrics are monitored.
6. **Batch vs streaming** follows the latency requirement in the SLO. Don't run continuous pipelines for daily consumers. Use triggered or available-now streaming.
7. **Compute.** Serverless jobs and pipelines where supported. Classic job clusters only under the `jobs_standard` policy. All-purpose clusters are never used for production schedules.
8. **Parameters, not copies.** Environment differences (catalog, paths, schedules) are bundle variables. The code is identical across environments.

## Review checklist (PR template)
- [ ] Names match the standard; tags set (`domain`, `cost_center`, `owner_group`, `environment`)
- [ ] Expectations on silver; contract checks (`expect_or_fail`) on keys and required columns
- [ ] Idempotency explained for each write
- [ ] SLO row and alert row added or updated
- [ ] Integration / lineage registered for new sources or consumers
- [ ] Unit tests for transformation logic; `bundle validate` passes
