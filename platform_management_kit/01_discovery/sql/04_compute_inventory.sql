-- WP-11 | Latest configuration of each live cluster vs guardrails
WITH latest AS (
  SELECT *, row_number() OVER (PARTITION BY workspace_id, cluster_id ORDER BY change_time DESC) AS rn
  FROM system.compute.clusters
)
SELECT workspace_id, cluster_id, cluster_name, cluster_source, owned_by, dbr_version,
       data_security_mode, policy_id, auto_termination_minutes,
       min_autoscale_workers, max_autoscale_workers, worker_count,
       driver_node_type, worker_node_type,
       CASE WHEN policy_id IS NULL AND cluster_source = 'UI'            THEN 'no_policy'
            WHEN auto_termination_minutes IS NULL OR auto_termination_minutes = 0
                 OR auto_termination_minutes > 60                        THEN 'weak_autotermination'
            WHEN data_security_mode NOT IN ('USER_ISOLATION','SINGLE_USER','DATA_SECURITY_MODE_STANDARD','DATA_SECURITY_MODE_DEDICATED')
                                                                         THEN 'non_uc_access_mode'
            ELSE 'ok' END AS guardrail_flag
FROM latest
WHERE rn = 1 AND delete_time IS NULL
ORDER BY guardrail_flag DESC, workspace_id;

-- Runtime spread (pin the supported LTS versions in policies)
SELECT dbr_version, count(*) AS clusters
FROM (SELECT *, row_number() OVER (PARTITION BY workspace_id, cluster_id ORDER BY change_time DESC) rn
      FROM system.compute.clusters) WHERE rn = 1 AND delete_time IS NULL
GROUP BY dbr_version ORDER BY clusters DESC;
