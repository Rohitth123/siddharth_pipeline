-- Supplier Analysis: Active vs Churned
-- Active in 2025: Has shipments in 2025
-- Churned: Had shipments before 2025 but none in 2025

WITH supplier_years AS (
    SELECT DISTINCT `Supplier Name` as supplier_name, year
    FROM shipments
    WHERE `Supplier Name` IS NOT NULL AND `Supplier Name` != ''
)
SELECT
    s.supplier_name,
    CASE
        WHEN EXISTS (
            SELECT 1 FROM supplier_years sy
            WHERE sy.supplier_name = s.supplier_name
              AND sy.year = 2025
        ) THEN 'Active_2025'
        ELSE 'Churned_or_Inactive_2025'
    END AS status_2025,
    COUNT(DISTINCT s.year) as active_years_count,
    MIN(s.year) as first_seen,
    MAX(s.year) as last_seen
FROM supplier_years s
GROUP BY s.supplier_name;
