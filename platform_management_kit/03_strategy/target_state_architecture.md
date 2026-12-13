# Target-state architecture

Status: PROPOSED · Owner: Data Tech Lead · Approver: Architecture board · Linked ADRs: 0001–0004

This describes the platform you're steering toward. It is **not** the as-built (see
[06_as_built](../06_as_built/)). Each delta between the two appears as a roadmap item with an
owner. The diagrams are generic; change the domains and regions to fit the client.

## 1. Principles
1. **One governance plane.** Unity Catalog governs every table, volume, model and function. The hive_metastore is read-only, then retired.
2. **Isolate by environment, organize by domain.** Workspaces separate the SDLC environment (and blast radius). Catalogs separate the domain and the environment.
3. **Everything is code.** Terraform for platform resources, bundles for workloads, SQL/Python for policies. Manual changes count as drift.
4. **Identity, not secrets.** Workloads run as service principals with OAuth or workload identity federation. Humans get access through groups.
5. **Private by default.** No public data-plane exposure. Storage reachable only through private endpoints or the approved serverless path.
6. **Pay for what you use, and know who uses it.** Compute policies and tags on everything; serverless where it fits.
7. **Documented as built.** The inventory is regenerated from the platform; narrative docs only cover intent and decisions.

## 2. Logical layers

```mermaid
flowchart TB
  subgraph Account["Databricks account (control)"]
    IDP[Entra ID → SCIM → account groups / SPs]
    MS[(Regional UC metastore)]
    BUD[Budgets · usage policies · system tables]
  end
  subgraph Envs["Workspaces (isolation by environment)"]
    DEV[dbw-*-dev] --- TST[dbw-*-tst] --- PRD[dbw-*-prd]
  end
  subgraph UC["Unity Catalog (organization by domain)"]
    C1[domain_dev] --> C2[domain_tst] --> C3[domain_prd]
    C3 --> L1[bronze_*] --> L2[silver_*] --> L3[gold_*]
  end
  subgraph Serve["Consumption"]
    WH[SQL warehouses / Power BI]
    GN[Genie / AI/BI dashboards]
    SV[Model serving / Apps]
    DS[Delta Sharing]
  end
  SRC[Sources: ETRM · ERP · CRM · meter data · files · streams] --> ING[Lakeflow Connect · Auto Loader · CDC]
  ING --> L1
  Account --> Envs
  MS --> UC
  Envs -->|workspace bindings| UC
  L3 --> Serve
```

## 3. Workspace topology options (decide in ADR-0002)

| Option | Shape | When it fits | Trade-offs |
|---|---|---|---|
| A. Env-only | dev / tst / prd shared by all domains | < 10 domains, central platform team | Simple, cheapest. Weaker blast-radius isolation per domain |
| B. Env × domain group | dev / prd per business unit (e.g. trading, retail, corporate) | Distinct regulatory or ops boundaries | More workspaces to govern; still one metastore per region |
| C. Hub + spokes | Shared platform workspace + domain workspaces + sandbox | Federated or mesh operating model | Highest flexibility. Needs strong IaC and onboarding automation |

Default recommendation: **A**, with a separate `prd` workspace for any workload that has
segregation requirements (e.g. trading MNPI). Upgrade to B only when a boundary needs it.

## 4. Unity Catalog structure (decide in ADR-0001)
- Catalog: `{domain}_{env}` (`energy_prd`), bound to the matching environment's workspaces only.
- Schema: `{layer}_{subject}` (`silver_trading`). Layers: `bronze`, `silver`, `gold`, plus `sandbox` (dev only).
- Managed tables by default. External tables only for an approved reason, recorded in an ADR.
- Storage: one managed location per catalog on a dedicated ADLS container, reached through an access connector.
- Ownership: catalogs are owned by `grp-dbx-{domain}-{env}-owner`. Never by an individual.
- Fine-grained access: classification tags and ABAC policies (or masks and row filters) at the catalog or schema level.

## 5. Identity and access
- Account groups mirror Entra groups through SCIM: `grp-dbx-{domain}-{env}-{role}` (reader, engineer, owner, admin).
- Production jobs `run_as` a per-domain service principal. Deployment uses a separate CI service principal (OAuth federation from GitHub Actions or Azure DevOps).
- PATs are disabled in prd, or restricted to an exception group with expiry.

## 6. Network
VNet injection with secure cluster connectivity; Private Link for front-end and back-end; storage
firewalls deny public access. Serverless egress goes through a network connectivity config with
private endpoints to storage, plus serverless network policies to restrict outbound. The curated
LLD records every flow.

## 7. SDLC
Terraform root modules: `account`, `workspace-{env}`, `uc-{domain}`. Bundles per data product,
using the template in [04_implementation/bundle_template](../04_implementation/bundle_template/).
CI runs `bundle validate`, unit tests, naming and register checks. CD deploys to dev on merge,
then tst and prd with approval. See [05_standards/sdlc_and_bundles.md](../05_standards/sdlc_and_bundles.md).

## 8. Observability and FinOps
System tables are the single telemetry source. A platform-ops catalog holds the curated views
(cost, reliability, audit), and AI/BI dashboards sit on top. Budgets and serverless usage
policies are set per domain. Alerts are defined in `alert_register.csv` and routed to owners.

## 9. Gap to target
Keep this as a table. Each row links to `backlog.csv` or an ADR.

| Area | As-built (today) | Target | Gap | Backlog / ADR |
|---|---|---|---|---|
| | | | | |
