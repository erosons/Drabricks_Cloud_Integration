-- WP-02 / migration | Lineage and table usage over 90 days
-- Edges between tables (feeds dependency_register and migration slicing)
SELECT source_table_full_name, target_table_full_name, entity_type,
       count(*) AS events, max(event_time) AS last_seen
FROM system.access.table_lineage
WHERE event_date >= date_sub(current_date(), 90)
  AND source_table_full_name IS NOT NULL AND target_table_full_name IS NOT NULL
GROUP BY ALL ORDER BY events DESC;

-- Tables with no reads or writes in 90 days (decommission / archive candidates)
SELECT t.table_catalog, t.table_schema, t.table_name, t.table_type, t.last_altered
FROM system.information_schema.tables t
LEFT JOIN (
  SELECT DISTINCT coalesce(source_table_full_name, target_table_full_name) AS fqn
  FROM system.access.table_lineage WHERE event_date >= date_sub(current_date(), 90)
) l ON l.fqn = t.table_catalog || '.' || t.table_schema || '.' || t.table_name
WHERE l.fqn IS NULL AND t.table_catalog NOT IN ('system', '__databricks_internal')
  AND t.table_schema <> 'information_schema'
ORDER BY t.last_altered;

-- Paths read from outside UC tables (raw files, external sources) — inbound integrations
SELECT source_path, source_type, entity_type, count(*) AS events
FROM system.access.table_lineage
WHERE event_date >= date_sub(current_date(), 30) AND source_path IS NOT NULL
GROUP BY ALL ORDER BY events DESC LIMIT 200;
