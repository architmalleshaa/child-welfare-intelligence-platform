-- Store the rate as a decimal so Power BI can format it as a percentage.
SELECT fiscal_year,
       age_group,
       children_entering_care,
       children_reaching_permanency,
       ROUND(
           1.0 * children_reaching_permanency / children_entering_care,
           3
       ) AS permanency_rate
FROM illinois_age_groups
WHERE fiscal_year BETWEEN 2018 AND 2024
ORDER BY fiscal_year, age_group;
