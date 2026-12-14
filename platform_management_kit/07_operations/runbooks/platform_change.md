# Platform change runbook

1. **Raise**: add a row to `change_register.csv` with scope, affected asset IDs, risk, test plan, rollback plan and window.
2. **Design**: does it need an ADR? It does if it sets a pattern, adds a workspace, catalog or network path, or makes an exception.
3. **Implement**: Terraform PR (platform) or bundle PR (workload). CI passes: fmt, validate, plan, naming, tests.
4. **Review**: plan reviewed by a second engineer; security review for identity, network or grant changes.
5. **Approve**: environment protection approver per the RACI; CAB for high-risk changes.
6. **Apply**: through the pipeline only. Watch for errors and alerts during the window.
7. **Verify**: run the test plan; rerun discovery for the affected scope; `make as-built`; set `docs_updated=yes`.
8. **Close**: record the result. If it failed, roll back or forward-fix and open an incident if users were affected.
