# Security and access standard

1. **Groups only.** Grants go to account groups (`grp-dbx-{domain}-{env}-{role}`), never to individual users. Owners are groups.
2. **Least privilege by layer.** Readers get gold (and silver where justified). Engineers write in dev/tst. In prd only run-as service principals write.
3. **Classification.** Columns with PII, MNPI or commercially sensitive data carry a classification tag. Masking and row filtering are applied through ABAC policies or masks / row filters bound to the tag, not table by table.
4. **No direct storage access.** Consumers can't read ADLS paths behind UC tables. External locations are restricted to the owning SP or group (tested as `storage_bypass` in `access_matrix.csv`).
5. **Identities.** Production runs as SPs (ADR-0004). PATs are disabled or restricted in prd. CI uses OIDC federation.
6. **Secrets.** Key Vault-backed scopes or UC connections. A secret is never printed, written to a table or stored in a bundle.
7. **Workspace isolation.** Catalogs are bound to their environment's workspaces. Dev workspaces can't read prd catalogs unless a read-only binding is approved.
8. **Audit.** Privilege changes, admin changes, token creation and failed logins are monitored (`07_audit_privileged_activity.sql`) and routed to the SIEM.

Compliance checks: `08_uc_grants_and_ownership.sql` (direct user grants, individual owners), the `access_matrix.csv` positive, negative and bypass tests, `security_posture.kql`, and `control_register.csv`.
