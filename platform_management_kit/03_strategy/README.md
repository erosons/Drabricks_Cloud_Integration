# 03 Strategy: where the platform is going, and why

| Artefact | Purpose | Gate |
|---|---|---|
| [target_state_architecture.md](target_state_architecture.md) | Principles, layers, topology options, UC structure, identity, network, SDLC | Day 45 |
| [roadmap.md](roadmap.md) | Outcomes by horizon, linked to maturity capabilities and the backlog | Day 45, then monthly |
| [adr/](adr/) | Architecture Decision Records; indexed in `registers/adr_register.csv` | Continuous |
| [migration_playbook.md](migration_playbook.md) | Strangler Fig slicing, ingestion patterns, reconciliation, cutover | Day 45 (if migration is in scope) |
| [reference_control_plane.md](reference_control_plane.md) | v1 reference showing account / workspace / UC / cloud responsibilities and the ops telemetry flow | n/a |

How the pieces relate:

```mermaid
flowchart LR
  D[Discovery evidence] --> A[Assessment findings + maturity gaps]
  A --> T[Target state]
  T --> ADR[ADRs]
  A --> R[Roadmap]
  T --> R
  R --> B[backlog.csv]
  ADR --> S[05_standards + 04_implementation]
  S --> AB[As-built regenerated]
  AB --> D
```

Seed ADRs 0001–0004 are **proposed defaults**. Confirm or change them using discovery evidence
before you accept them. Don't accept an ADR without a stated compliance check.
