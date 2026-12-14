-- WP-13 | Job reliability over 30 days (one row per job, run_id de-duplicated across timeline slices)
WITH runs AS (
  SELECT workspace_id, job_id, run_id,
         max_by(result_state, period_end_time)  AS result_state,
         min(period_start_time)                 AS started,
         max(period_end_time)                   AS ended
  FROM system.lakeflow.job_run_timeline
  WHERE period_start_time >= current_timestamp() - INTERVAL 30 DAYS
  GROUP BY ALL
),
jobs AS (
  SELECT workspace_id, job_id, name, run_as,
         row_number() OVER (PARTITION BY workspace_id, job_id ORDER BY change_time DESC) rn, delete_time
  FROM system.lakeflow.jobs
)
SELECT r.workspace_id, r.job_id, j.name, j.run_as,
       count(*)                                                     AS runs,
       count_if(r.result_state IN ('FAILED','ERROR','TIMED_OUT'))   AS failed,
       round(100 * count_if(r.result_state = 'SUCCEEDED') / count(*), 1) AS success_pct,
       round(percentile(timestampdiff(SECOND, r.started, r.ended), 0.95) / 60, 1) AS p95_minutes
FROM runs r
LEFT JOIN jobs j ON j.workspace_id = r.workspace_id AND j.job_id = r.job_id AND j.rn = 1
GROUP BY ALL
ORDER BY failed DESC, runs DESC;
