# Recruiter presentation viewing guide

Open the [three-slide PDF](illinois-permanency-brief.pdf) for a presentation you can download or share directly from GitHub. Its chart shows the same 28 verified rates as the Power BI report.

Open [the three-slide presentation](index.html) from a downloaded or cloned copy of this repository. Keep [the chart](chart.svg) in the same folder. It shows the same verified rates as the [Power BI report preview](../power-bi/illinois-permanency-preview.png) at a size suitable for a presentation. Use the on-screen buttons or the left and right arrow keys to move between slides. A browser's Print command can save the slides as a landscape PDF.

The presentation takes about two minutes to deliver. Use the slides as prompts, and explain the calculations in your own words.

1. **Business question.** A DCFS permanency program manager wants to know which age groups to review more closely. The rate is the number of eligible entrants who reached permanency within 12 months divided by all eligible entrants in the same Illinois fiscal year and age group. [Measure definition](../business-requirements.md#define-12-month-permanency)
2. **Finding and trace.** Ages 0 to 2 had the lowest rate in five of seven years. Ages 12 to 17 were lowest in FY2021 and FY2023. For the FY2023 ages 0 to 2 point, 345 divided by 2,247 equals 15.4% after rounding. Both counts come from the saved Illinois age-group table and reconcile through the SQL export and Excel workbook. [Original source](../data/raw/ind3g_age_.csv) · [Validation](../docs/data-validation.md)
3. **Decision and limit.** The manager could begin a closer review of cases for ages 0 to 2, then look at the two years in which ages 12 to 17 had the lowest rate. Case histories would be needed to investigate possible delays in planning, services, or court work. The chart by itself does not establish a cause. [Illinois workflow research](../day-1-stage-1-illinois-research-brief.md)

The chart uses the saved July 5, 2026 Illinois extract for FY2018–FY2024. The live publisher page may show revised values. The [saved CSV](../data/processed/illinois_age_group_rates.csv) is the version to use when reproducing this presentation.
