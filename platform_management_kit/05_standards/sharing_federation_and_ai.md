# Sharing, federation and AI workloads

| Capability | Use for | Rules |
|---|---|---|
| **Delta Sharing** (Databricks-to-Databricks or open) | Partners, subsidiaries, regulators | Share only gold; one share per recipient purpose; recipients and expiry recorded in `integration_register.csv`; audit share access |
| **Lakehouse Federation** | Transitional query-in-place on legacy databases; low-volume lookups | Not a substitute for ingestion; connection owned by a group; query load agreed with the source owner |
| **Genie spaces / AI/BI dashboards** | Self-service analytics | Built on gold + metric views; space owner named; certified questions curated; usage reviewed monthly |
| **Model Serving / AI Gateway** | ML models, LLM endpoints | Endpoints tagged; AI Gateway usage tracking, rate limits and guardrails on; inference tables on for production endpoints |
| **Databricks Apps** | Internal data apps | Run as an app SP with least privilege; deployed by bundle; owner and support route recorded |
| **Agents / Agent Bricks** | Domain assistants, document extraction | Evaluation set and quality bar defined before production; tools restricted to UC functions with grants |

All of these are assets in `asset_register.csv` (Serving endpoint, Databricks app, Federation
connection), so they show up in the as-built and the cost attribution.
