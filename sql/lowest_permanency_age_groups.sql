-- Calculate rates from the two source counts. Keep full precision for ranking.
WITH rates AS (
    SELECT fiscal_year,
           age_group,
           children_entering_care,
           children_reaching_permanency,
           100.0 * children_reaching_permanency / children_entering_care AS rate_pct
    FROM illinois_age_groups
    WHERE fiscal_year BETWEEN 2018 AND 2024
),
ranked AS (
    SELECT rates.*,
           RANK() OVER (
               PARTITION BY fiscal_year
               ORDER BY rate_pct ASC
           ) AS rate_rank
    FROM rates
)
-- If groups are tied for lowest in a year, each gets its own result row.
SELECT fiscal_year,
       age_group,
       children_entering_care,
       children_reaching_permanency,
       ROUND(rate_pct, 1) AS permanency_rate_pct,
       COUNT(*) OVER (PARTITION BY age_group) AS years_at_lowest
FROM ranked
WHERE rate_rank = 1
ORDER BY fiscal_year, age_group;
