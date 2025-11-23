-- Macro Growth Trends (YoY)
-- Requires MySQL 8.0+ for Window Functions

SELECT
    year,
    SUM(`Total Value (INR)`)   AS total_value_inr,
    SUM(`Duty Paid (INR)`)     AS duty_paid_inr,
    SUM(grand_total_inr)       AS grand_total_inr,
    
    100.0 * (SUM(`Total Value (INR)`) - LAG(SUM(`Total Value (INR)`)) OVER (ORDER BY year))
        / LAG(SUM(`Total Value (INR)`)) OVER (ORDER BY year) AS yoy_total_value_pct,
        
    100.0 * (SUM(`Duty Paid (INR)`) - LAG(SUM(`Duty Paid (INR)`)) OVER (ORDER BY year))
        / LAG(SUM(`Duty Paid (INR)`)) OVER (ORDER BY year) AS yoy_duty_paid_pct,
        
    100.0 * (SUM(grand_total_inr) - LAG(SUM(grand_total_inr)) OVER (ORDER BY year))
        / LAG(SUM(grand_total_inr)) OVER (ORDER BY year) AS yoy_grand_total_pct
FROM shipments
GROUP BY year
ORDER BY year;
