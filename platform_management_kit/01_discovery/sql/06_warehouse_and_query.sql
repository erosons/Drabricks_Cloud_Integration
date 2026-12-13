-- WP-14 | SQL warehouse health over 14 days
SELECT compute.warehouse_id                                    AS warehouse_id,
       count(*)                                                AS statements,
       round(percentile(total_duration_ms, 0.95) / 1000, 1)    AS p95_seconds,
       round(avg(waiting_at_capacity_duration_ms) / 1000, 2)   AS avg_queue_seconds,
       count_if(waiting_at_capacity_duration_ms > 10000)       AS queued_over_10s,
       round(sum(spilled_local_bytes) / power(1024, 3), 1)     AS spilled_gib,
       count_if(execution_status = 'FAILED')                   AS failed
FROM system.query.history
WHERE start_time >= current_timestamp() - INTERVAL 14 DAYS AND compute.warehouse_id IS NOT NULL
GROUP BY ALL ORDER BY statements DESC;

-- Heaviest users by read volume (candidates for tuning / dedicated warehouse)
SELECT executed_by, compute.warehouse_id AS warehouse_id,
       count(*) AS statements, round(sum(read_bytes) / power(1024, 4), 2) AS read_tib,
       round(sum(total_duration_ms) / 3600000, 1) AS total_hours
FROM system.query.history
WHERE start_time >= current_timestamp() - INTERVAL 14 DAYS
GROUP BY ALL ORDER BY read_tib DESC LIMIT 25;
