# Reference architecture — proposed, not as-built

```mermaid
flowchart TD
 A[Databricks account] --> B[Regional Unity Catalog metastore]
 A --> C[Dev workspace]
 A --> D[Prod workspace]
 B --> C
 B --> D
 C --> E[Regional system tables]
 D --> E
 F[Cloud billing and inventory] --> G[Platform operations data products]
 E --> G
 G --> H[FinOps and reliability dashboards]
 G --> I[Approved SIEM and incident routing]
```

Account: identity, workspace assignment, billing and account administration. Workspace: compute, jobs, pipelines and application permissions. Unity Catalog: data access and storage governance. Cloud: network, storage, encryption and infrastructure billing. Serverless and classic network paths must be assessed independently. Keep operational data restricted and retain only approved fields. Deploy regional collectors if coverage requires it.
