-- WP-05 | Unity Catalog grants and ownership (export -> registers/access_matrix.csv expected rows)
SELECT 'catalog' AS securable_type, catalog_name AS securable, grantee, privilege_type, inherited_from
FROM system.information_schema.catalog_privileges
UNION ALL
SELECT 'schema', catalog_name || '.' || schema_name, grantee, privilege_type, inherited_from
FROM system.information_schema.schema_privileges
UNION ALL
SELECT 'table', table_catalog || '.' || table_schema || '.' || table_name, grantee, privilege_type, inherited_from
FROM system.information_schema.table_privileges
WHERE inherited_from = 'NONE'          -- direct grants only, inherited ones are implied
ORDER BY securable_type, securable, grantee;

-- Direct grants to individual users (should be groups) and broad grants to account users
SELECT 'catalog' AS level, catalog_name AS securable, grantee, privilege_type
FROM system.information_schema.catalog_privileges
WHERE grantee LIKE '%@%' OR grantee = 'account users'
UNION ALL
SELECT 'schema', catalog_name || '.' || schema_name, grantee, privilege_type
FROM system.information_schema.schema_privileges
WHERE (grantee LIKE '%@%' OR grantee = 'account users') AND inherited_from = 'NONE';

-- Ownership by individuals rather than groups
SELECT 'catalog' AS level, catalog_name AS securable, catalog_owner AS owner FROM system.information_schema.catalogs WHERE catalog_owner LIKE '%@%'
UNION ALL
SELECT 'schema', catalog_name || '.' || schema_name, schema_owner FROM system.information_schema.schemata WHERE schema_owner LIKE '%@%';
