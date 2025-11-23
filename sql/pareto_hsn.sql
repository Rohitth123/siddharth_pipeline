-- Pareto Analysis (Top 25 HSN Codes)
WITH hsn_totals AS (
    SELECT
        `HSN Code` AS hsn_code,
        SUM(`Total Value (INR)`) AS total_value_inr
    FROM shipments
    GROUP BY `HSN Code`
),
sorted_hsn AS (
    SELECT
        hsn_code,
        total_value_inr,
        total_value_inr * 1.0 / SUM(total_value_inr) OVER () AS share_of_total,
        SUM(total_value_inr) OVER (ORDER BY total_value_inr DESC) * 1.0
          / SUM(total_value_inr) OVER () AS cumulative_share
    FROM hsn_totals
)
SELECT *
FROM sorted_hsn
ORDER BY total_value_inr DESC
LIMIT 25;
