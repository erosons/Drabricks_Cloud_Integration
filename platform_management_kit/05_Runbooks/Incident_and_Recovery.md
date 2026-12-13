# Incident and recovery runbook

1. Confirm alert, affected workspace, workload, impact and incident severity. Assign incident commander and open ticket.
2. Preserve logs and run IDs; avoid copying sensitive data. For security incidents engage security immediately.
3. Check recent changes, upstream dependencies, compute health, permissions and data freshness. Avoid blind retries for non-idempotent workloads.
4. Contain impact using approved actions. Obtain approval before production changes; record rollback or forward-fix decision.
5. Recover using application-specific restore sequence. Validate data reconciliation, freshness and downstream consumers before reopening service.
6. Record recovery duration, data loss, timeline, root cause and corrective actions. Obtain owner signoff.

## Drill checklist
- [ ] Isolated recovery environment and approved test dataset
- [ ] Code/configuration redeployment and identity validation
- [ ] Data restore and checkpoint compatibility validated
- [ ] RTO/RPO measured against agreed targets
- [ ] Failback and cleanup approved
