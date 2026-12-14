# WP-11 | Compute guardrails

FinOps | Workspace | Proposed owner: Platform engineer | Days 31–55 | Dependencies: 09

## Objective
Pilot policies for runtime, worker limits, autoscaling and termination; test exceptions.

## Execution checklist
- [ ] Inventory compute configurations and workload performance baselines.
- [ ] Create pilot policies with approved runtimes, worker limits and termination defaults.
- [ ] Test representative workloads and exceptions; roll out only after performance and cost review.

## Kit tooling (v3)
- `01_discovery/sql/04_compute_inventory.sql` (guardrail_flag)
- `04_implementation/policies/cluster/*.json` + `terraform/modules/compute_policies`

## Exit criteria
Acceptance: Approved policy library and pilot results.

## Change and evidence
Backlog tasks: `registers/backlog.csv` (`WP11.*`). Record baseline, scope, change ticket, test result, rollback or forward-fix plan, evidence URI and approver. Stop on unexpected production impact; escalate through client incident process.

| Field | Working entry |
|---|---|
| Assigned engineer | |
| Evidence URI | |
| Test result | |
| Exception / risk ID | |
| Approval and date | |
