# 05 Engineering standards

These standards are binding for new work once ratified (backlog `I01`). Existing assets that
don't comply are recorded as exceptions; they aren't rewritten on day one. Every standard
states **how compliance is checked**. A rule nobody can check is only a suggestion.

| Standard | Scope | Enforced by |
|---|---|---|
| [naming_and_tagging.md](naming_and_tagging.md) | Names and mandatory tags for every Azure, Databricks and UC asset | `tools/validate_names.py`, compute policies, CI |
| [medallion_and_domains.md](medallion_and_domains.md) | Catalogs, schemas, layers, table types, ownership | `uc_domain_catalog` module, ADR-0001 |
| [ingestion.md](ingestion.md) | Choosing and implementing ingestion patterns | Design review checklist, bundle template |
| [pipelines.md](pipelines.md) | Lakeflow Declarative Pipelines, jobs, streaming, idempotency | Bundle template, code review |
| [sdlc_and_bundles.md](sdlc_and_bundles.md) | Repos, branching, environments, promotion, bundles | CI templates, `mode: production` |
| [testing_and_quality.md](testing_and_quality.md) | Unit / integration tests, expectations, reconciliation | CI, expectations metrics, quality gate |
| [data_modeling.md](data_modeling.md) | Silver conformance, gold modelling, keys, SCD, documentation | Design review, `10_table_estate.sql` |
| [security_and_access.md](security_and_access.md) | Grants, classification, masking, secrets, identities | `08_uc_grants_and_ownership.sql`, ADR-0004 |
| [sharing_federation_and_ai.md](sharing_federation_and_ai.md) | Delta Sharing, Lakehouse Federation, Genie, model serving, apps | Design review |

Exceptions go in `registers/raid_register.csv` (type `assumption` or `issue`) or as an ADR, each with an expiry date.
