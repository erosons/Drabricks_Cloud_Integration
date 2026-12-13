-- Read-only starter queries. Run in an approved SQL warehouse with system table access.
-- Validate regional coverage, permissions and schema before running.
SHOW SCHEMAS IN system;
DESCRIBE TABLE system.billing.usage;
SELECT workspace_id, sku_name, usage_unit, SUM(usage_quantity) AS net_usage
FROM system.billing.usage WHERE usage_date >= date_sub(current_date(),90)
GROUP BY workspace_id, sku_name, usage_unit ORDER BY net_usage DESC;
-- Audit event inventory, not a threat detection rule.
SELECT service_name, action_name, count(*) AS events FROM system.access.audit
WHERE event_date >= date_sub(current_date(),7) GROUP BY service_name, action_name ORDER BY events DESC;
-- Count distinct job runs rather than timeline slices.
SELECT workspace_id, job_id, count(DISTINCT run_id) AS runs
FROM system.lakeflow.job_run_timeline WHERE period_start_time >= current_timestamp() - INTERVAL 7 DAYS
GROUP BY workspace_id, job_id;
