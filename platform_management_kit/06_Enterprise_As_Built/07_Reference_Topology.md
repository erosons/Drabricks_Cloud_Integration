# Reference topology (illustrative, not deployed)
```mermaid
flowchart LR
  A[Databricks account] --> M[Regional UC metastore]
  A --> W[Production workspace]
  M --> W
  subgraph Azure landing zone
    H[Hub VNet: firewall / DNS / VPN] --- S[Data spoke: classic compute]
    S --> P[Storage private endpoints]
    P --> D[ADLS Gen2: landing and managed storage]
    I[Access connector managed identity] -. authorization .-> D
  end
  W --> S
  W --> N[Serverless compute / NCC where supported]
  N --> D
  X[Oracle / SAP / ETRM] --> E[ADF / Event Hubs / approved ingestion]
  E --> D
  D --> W
  W --> B[SQL warehouse / Power BI / API]
```
Account and metastore arrows denote management relationships, not packet routes. Serverless path is separate from classic VNet; verify supported private connectivity, DNS and storage access. Access connector is an identity, not a network proxy. Capture actual ingress and egress separately; include source/destination, protocol, port, DNS, route, identity and evidence. No topology above is asserted to exist.
