-- WP-10 | How much spend carries the mandatory cost tags (target: 98% or approved exception)
-- Tag keys must match 05_standards/naming_and_tagging.md.
WITH u AS (
  SELECT usage_quantity,
         custom_tags['cost_center'] AS cost_center,
         custom_tags['owner_group'] AS owner_group,
         custom_tags['environment'] AS environment,
         billing_origin_product     AS product,
         coalesce(usage_metadata.job_id, usage_metadata.warehouse_id, usage_metadata.cluster_id,
                  usage_metadata.dlt_pipeline_id, usage_metadata.endpoint_name) AS resource_ref
  FROM system.billing.usage
  WHERE usage_date >= date_sub(current_date(), 30)
)
SELECT product,
       round(sum(usage_quantity), 1) AS dbus,
       round(100 * sum(CASE WHEN cost_center IS NOT NULL THEN usage_quantity END) / sum(usage_quantity), 1) AS pct_cost_center,
       round(100 * sum(CASE WHEN owner_group IS NOT NULL THEN usage_quantity END) / sum(usage_quantity), 1) AS pct_owner_group,
       round(100 * sum(CASE WHEN environment IS NOT NULL THEN usage_quantity END) / sum(usage_quantity), 1) AS pct_environment
FROM u GROUP BY product ORDER BY dbus DESC;

-- Top untagged resources (fix these first)
SELECT billing_origin_product AS product,
       coalesce(usage_metadata.job_id, usage_metadata.warehouse_id, usage_metadata.cluster_id,
                usage_metadata.dlt_pipeline_id, usage_metadata.endpoint_name) AS resource_ref,
       identity_metadata.run_as AS run_as, round(sum(usage_quantity), 1) AS dbus
FROM system.billing.usage
WHERE usage_date >= date_sub(current_date(), 30) AND custom_tags['cost_center'] IS NULL
GROUP BY ALL ORDER BY dbus DESC LIMIT 50;
