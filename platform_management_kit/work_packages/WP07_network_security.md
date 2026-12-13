# WP-07 | Network security

Security | Cloud/workspace | Proposed owner: Network lead | Days 8–35 | Dependencies: 01

## Objective
Map classic and serverless paths, private connectivity, DNS, firewall and public access; test connectivity.

## Execution checklist
- [ ] Map classic and serverless network paths separately; identify DNS, egress and private connectivity.
- [ ] Review public access and storage firewall rules with network team.
- [ ] Run approved connectivity and denial tests; record source, destination and result.

## Kit tooling (v3)
- `01_discovery/kql/security_posture.kql` blocks 1–4
- Generated `network_topology.md` (VNet injection, private endpoints, NSGs)
- Serverless/NCC paths: curated LLD §3

## Exit criteria
Acceptance: Approved network flows and exposure remediation plan.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP07.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
