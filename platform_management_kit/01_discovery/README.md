# 01 Discovery: what exists today, with evidence

**Goal:** an evidence-backed inventory of the existing platform, from account to workspace, in
10–15 working days. You get this without making any change to production.

Discovery works on three tracks at once. Each track fills the same registers, so the outputs
reconcile with each other.

| Track | Tool | Output | Work packages |
|---|---|---|---|
| **Automated inventory** | `tools/discover.py` (Databricks SDK + Azure Resource Graph) | `asset_register.csv`, `dependency_register.csv`, raw JSON | WP-01, 02, 03, 04, 06, 07 |
| **IaC reconciliation** | `tools/tf_drift.py` on `terraform show -json` | managed / unmanaged / missing, `import {}` blocks | WP-02, 19 |
| **Telemetry baseline** | `01_discovery/sql/*.sql` on system tables | cost, reliability, audit and grants evidence | WP-05, 08–15 |
| **People and process** | `interview_guide.md` | RAID items, pain points, SLO candidates, owners | WP-16, 20 |

## Day-by-day

| Days | Activity | Done when |
|---|---|---|
| 1–3 | Confirm read-only access (see [access checklist](#access-checklist)). Copy `discovery_config.example.yaml` to `discovery_config.yaml`. | Each profile authenticates with `databricks auth describe`. |
| 3–5 | `python tools/discover.py all --config 01_discovery/discovery_config.yaml` | Asset register populated, `collection_log.json` has no unexplained errors. |
| 3–7 | Run SQL pack 01–04, export CSVs as evidence | Cost baseline and compute inventory are attached. |
| 5–10 | `terraform show -json` per root module → `tools/tf_drift.py` | Each Databricks/Azure asset is classed as managed, unmanaged or missing. |
| 5–12 | Interviews: sponsor, platform, security, network, FinOps, 3–5 domain teams | RAID and SLO candidates recorded. |
| 8–12 | Run SQL pack 05–10; `python tools/validate_names.py --propose-exceptions` | Reliability, audit and grants evidence attached; naming gaps listed. |
| 10–15 | Owner walkthroughs: each owner confirms their rows and sets `status=verified` | Every tier0/tier1 asset has an owner and has been verified. |
| 15 | `make as-built` → review `06_as_built/generated/index.md` with sponsor | **Day-15 checkpoint:** inventory signed or exceptions logged. |

## Access checklist

| Scope | Minimum | Why |
|---|---|---|
| Databricks account | Account admin (time-boxed, logged) or a read-only delegate | Lists workspaces, metastores, groups and SPs. There is no read-only account role, so use it under change control. |
| Each workspace | Workspace admin (read-only use) | Lists clusters, jobs, policies, secret-scope **names** and token **metadata** |
| Unity Catalog | `BROWSE` on catalogs + `USE`/`SELECT` on `system.*` | Grants, lineage and the system-table SQL pack |
| Azure | `Reader` on the platform subscriptions | Resource Graph inventory and the security posture KQL |
| Terraform | Read access to state (download via pipeline, never commit it) | Drift reconciliation |
| Evidence store | Write access to the approved location | `evidence_register.csv` URIs must resolve |

## Rules of engagement

1. **Read-only.** The scripts only list and get. Any change goes through `change_register.csv`.
2. **No secrets in evidence.** Secret scopes and tokens are collected as metadata only. Terraform state is never committed. `.gitignore` excludes `01_discovery/output/` and `*.tfstate*`.
3. **IDs are the keys, not names.** Assets are keyed by provider IDs (`ws-<workspace_id>`, `cat-<name>`, `arm-<resource id>`), so you can rename without breaking links.
4. **Rerun freely.** Discovery upserts. Curated columns (owner, criticality, cost_center) are kept when the API returns blanks.
5. **Unknown is a finding.** If something can't be collected, log it in `raid_register.csv`. Don't skip it quietly.

## Outputs at a glance

```
01_discovery/output/<date>/<label>/*.json      raw API payloads (git-ignored, evidence)
01_discovery/output/<date>/tf_drift/           drift_report.csv, import_blocks.tf
registers/asset_register.csv                   canonical inventory
registers/dependency_register.csv              network, identity and UC relationships
registers/evidence_register.csv                one row per discovery run / SQL export
06_as_built/generated/                         regenerated docs (make as-built)
```

## Adopting unmanaged resources into Terraform

`tf_drift.py` writes `import_blocks.tf` for unmanaged Databricks resources. Review it, then copy
the relevant blocks into the owning root module and run
`terraform plan -generate-config-out=generated.tf` to draft the resource code. Approve and apply
through the normal change process. This lets you adopt a hand-built platform into IaC without
recreating anything. The Databricks Terraform exporter (`terraform-provider-databricks exporter`)
is an alternative for large workspaces.
