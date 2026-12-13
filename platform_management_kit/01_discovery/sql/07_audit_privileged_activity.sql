-- WP-15 | Privileged activity in the last 30 days (inventory for detection design, not detections)
SELECT event_date, workspace_id, service_name, action_name,
       user_identity.email AS actor, source_ip_address,
       response.status_code AS status, request_params
FROM system.access.audit
WHERE event_date >= date_sub(current_date(), 30)
  AND (
       (service_name = 'unityCatalog' AND action_name IN ('updatePermissions','updateSharePermissions','createStorageCredential','createExternalLocation','deleteCatalog','deleteSchema','deleteTable'))
    OR (service_name = 'accounts'     AND action_name IN ('addPrincipalToGroup','removePrincipalFromGroup','setAdmin','removeAdmin','createGroup','deleteGroup'))
    OR (service_name = 'accountsManager')
    OR (service_name = 'workspace'    AND action_name IN ('workspaceConfEdit','changeWorkspaceAcl'))
    OR (service_name = 'accounts'     AND action_name IN ('tokenLogin','generateDbToken'))
    OR (service_name = 'secrets'      AND action_name IN ('putSecret','deleteScope','putAcl'))
  )
ORDER BY event_date DESC
LIMIT 5000;

-- Failed authentication by actor and source (brute force / misconfigured service principal)
SELECT user_identity.email AS actor, source_ip_address, action_name, count(*) AS failures
FROM system.access.audit
WHERE event_date >= date_sub(current_date(), 7) AND response.status_code IN (401, 403)
GROUP BY ALL HAVING count(*) > 10 ORDER BY failures DESC;
