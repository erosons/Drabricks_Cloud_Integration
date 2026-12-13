-- WP-09 | 90-day cost baseline at LIST price (replace with contract rates for finance sign-off)
WITH usage AS (
  SELECT u.workspace_id, u.billing_origin_product AS product, u.sku_name, u.usage_unit,
         u.usage_date, u.usage_quantity, u.cloud, u.usage_start_time
  FROM system.billing.usage u
  WHERE u.usage_date >= date_sub(current_date(), 90)
),
priced AS (
  SELECT us.*, us.usage_quantity * lp.pricing.default AS list_cost
  FROM usage us
  LEFT JOIN system.billing.list_prices lp
    ON  us.sku_name = lp.sku_name AND us.cloud = lp.cloud AND us.usage_unit = lp.usage_unit
    AND us.usage_start_time >= lp.price_start_time
    AND (lp.price_end_time IS NULL OR us.usage_start_time < lp.price_end_time)
)
SELECT workspace_id, product, sku_name,
       round(sum(usage_quantity), 2) AS dbus,
       round(sum(list_cost), 2)      AS list_cost_usd,
       round(100 * sum(list_cost) / sum(sum(list_cost)) OVER (), 2) AS pct_of_total
FROM priced
GROUP BY ALL
ORDER BY list_cost_usd DESC;

-- Monthly trend by product (for the Day-30 baseline chart)
SELECT date_trunc('month', usage_date) AS month, billing_origin_product AS product,
       round(sum(usage_quantity), 2) AS dbus
FROM system.billing.usage
WHERE usage_date >= date_sub(current_date(), 180)
GROUP BY ALL ORDER BY month, product;
