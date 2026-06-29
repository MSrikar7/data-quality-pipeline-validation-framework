-- Duplicate key check
SELECT order_id, COUNT(*) AS duplicate_count
FROM fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1;

-- Null-rate monitoring
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS null_customer_id_count,
    SUM(CASE WHEN region IS NULL THEN 1 ELSE 0 END) AS null_region_count
FROM fact_orders;

-- Negative revenue anomaly check
SELECT *
FROM fact_orders
WHERE revenue < 0;

-- Source-to-target reconciliation
SELECT
    source.source_count,
    target.target_count,
    source.source_count - target.target_count AS row_count_difference
FROM
    (SELECT COUNT(*) AS source_count FROM raw_orders) source
CROSS JOIN
    (SELECT COUNT(*) AS target_count FROM fact_orders) target;
