-- WP-08 | System table availability and history depth
SELECT table_schema, table_name
FROM system.information_schema.tables
WHERE table_catalog = 'system'
ORDER BY table_schema, table_name;

SELECT 'billing.usage'          AS source, min(usage_date)             AS earliest, max(usage_date)             AS latest FROM system.billing.usage
UNION ALL SELECT 'access.audit',           min(event_date),                     max(event_date)                     FROM system.access.audit
UNION ALL SELECT 'lakeflow.job_run_timeline', min(to_date(period_start_time)),  max(to_date(period_start_time))  FROM system.lakeflow.job_run_timeline
UNION ALL SELECT 'query.history',          min(to_date(start_time)),            max(to_date(start_time))            FROM system.query.history
UNION ALL SELECT 'compute.clusters',       min(to_date(change_time)),           max(to_date(change_time))           FROM system.compute.clusters;

-- Workspaces visible in billing (compare with asset_register Workspace rows)
SELECT workspace_id, min(usage_date) AS first_seen, max(usage_date) AS last_seen
FROM system.billing.usage GROUP BY workspace_id ORDER BY last_seen DESC;
