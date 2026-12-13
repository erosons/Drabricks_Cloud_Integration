# RACI: platform activities

R = Responsible · A = Accountable · C = Consulted · I = Informed. Replace the role names with
real names and groups at mobilization. There should be exactly one **A** per row.

| Activity | Sponsor | Data Tech Lead | Platform eng | Security | Network | FinOps | Ent. architect | Domain / data owner | SRE / Ops |
|---|---|---|---|---|---|---|---|---|---|
| Platform strategy and roadmap | A | R | C | C | I | C | C | C | I |
| Architecture decisions (ADRs) | I | A | R | C | C | I | C | C | I |
| Engineering standards and templates | I | A | R | C | I | I | C | C | C |
| Account / workspace provisioning (IaC) | I | A | R | C | C | I | I | I | I |
| Network and private connectivity | I | C | R | C | A | I | C | I | I |
| Identity, groups, service principals | I | C | R | A | I | I | I | C | I |
| Unity Catalog structure and bindings | I | A | R | C | I | I | C | C | I |
| Data access grants (per product) | I | C | R | C | I | I | I | A | I |
| Data classification and masking policy | I | C | R | A | I | I | I | R | I |
| Cost attribution, budgets and alerts | I | C | R | I | I | A | I | C | I |
| Compute policies and guardrails | I | A | R | C | I | C | I | C | I |
| Pipeline build and promotion (DABs, CI/CD) | I | A | C | I | I | I | I | R | I |
| Monitoring, alerting and SLOs | I | C | R | I | I | I | I | C | A |
| Incident management | I | C | R | C | C | I | I | C | A |
| Disaster recovery design and drills | I | A | R | C | C | I | C | C | R |
| Migration waves and cutover | A | R | C | C | C | I | C | R | C |
| Reconciliation sign-off (migration parity) | I | C | R | I | I | I | I | A | I |
| As-built documentation and publication | I | A | R | C | C | I | C | C | I |
| Security exception approval | I | C | I | A | C | I | I | I | I |
