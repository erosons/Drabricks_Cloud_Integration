# Data product bundle template

The starting point for every new pipeline (ADR-0003, [SDLC standard](../../05_standards/sdlc_and_bundles.md)).
It includes:

- `databricks.yml`: dev / tst / prd targets. dev uses `mode: development`; prd uses `mode: production` with a service-principal `run_as`
- `resources/pipeline.yml`: serverless Lakeflow Declarative Pipeline writing to `{domain}_{env}.silver_{product}`
- `resources/job.yml`: orchestration job: pipeline refresh, then the quality gate, with failure email and a duration health rule
- `src/pipelines/silver.py`: Auto Loader bronze → silver with expectations
- `src/lib/quality_gate.py` + `tests/`: freshness and volume gate with unit tests

```bash
databricks bundle validate -t dev
databricks bundle deploy   -t dev
databricks bundle run      -t dev product_job
pytest tests -q
```

All names follow the naming standard (`pl-…`, `job-…`). The mandatory tags are set on every
resource. CI (`04_implementation/ci/`) runs `bundle validate` and the tests on every PR, deploys
to tst on merge, and deploys to prd after approval.
