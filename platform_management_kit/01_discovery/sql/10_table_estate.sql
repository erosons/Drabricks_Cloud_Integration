-- WP-05 / WP-18 | Table estate profile per catalog
SELECT table_catalog, table_type, data_source_format, count(*) AS tables
FROM system.information_schema.tables
WHERE table_catalog NOT IN ('system', '__databricks_internal') AND table_schema <> 'information_schema'
GROUP BY ALL ORDER BY table_catalog, tables DESC;

-- Non-Delta or EXTERNAL tables (migration to managed tables, predictive optimization eligibility)
SELECT table_catalog, table_schema, table_name, table_type, data_source_format, table_owner
FROM system.information_schema.tables
WHERE (table_type = 'EXTERNAL' OR data_source_format <> 'DELTA')
  AND table_catalog NOT IN ('system', '__databricks_internal') AND table_schema <> 'information_schema'
ORDER BY table_catalog, table_schema;

-- Tables without comments (documentation / Genie readiness gap)
SELECT table_catalog, count(*) AS tables, count_if(comment IS NULL OR comment = '') AS undocumented
FROM system.information_schema.tables
WHERE table_catalog NOT IN ('system', '__databricks_internal') AND table_schema <> 'information_schema'
GROUP BY table_catalog ORDER BY undocumented DESC;
