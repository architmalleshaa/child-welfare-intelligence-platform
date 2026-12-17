# Child Welfare Intelligence Platform

## Day 1, Stage 1 - Illinois workflow and evidence question

**Day 1 began November 27, 2026.** Stage 1 is complete. This stage documented the Illinois process and selected an Illinois-specific question that public data can answer.

## 1. Illinois child-welfare pathway in plain language

Illinois DCFS introduced the Forward Together workflow on July 1, 2026. It provides current agency context and postdates the Illinois state FY2018–FY2024 entry cohorts in this project.

1. **A concern reaches the 24-hour Child Abuse and Neglect Hotline.** Hotline staff decide whether the information meets Illinois legal criteria for a child-protection response.
2. **An accepted report begins with a Family Safety Review.** It does not automatically begin as a formal investigation. A child protection specialist gathers information through family interviews, collateral contacts, home observation, and a structured Family Functioning Assessment. Child safety is assessed from the first contact onward.
3. **Immediate danger can trigger a safety plan or protective custody.** DCFS says it must consider the least intrusive option that can keep the child safe. If a child is taken into temporary protective custody without a prior court order, a judge holds a hearing within 48 hours, excluding weekends and holidays.
4. **The Family Safety Review ends in one of two paths.** If there is no good-faith indication of abuse or neglect, the review ends and the family may choose voluntary support. If a good-faith indication exists, the matter becomes a formal investigation.
5. **A formal investigation ends with an unfounded or indicated finding.** This is different from the earlier Family Safety Review ending without a formal allegation.
6. **Foster care is not the automatic result of a hotline report or investigation.** When a child cannot safely remain at home and enters DCFS care, Illinois says it first works to identify relatives or fictive kin. If that is not possible, it seeks a foster family or another placement based on the child's needs.
7. **The case then moves toward permanency.** Reunification, guardianship, and adoption are distinct permanency paths. The correct path and timeline depend on safety, the child's and family's circumstances, services, agency practice, and court decisions.

Official workflow sources:

- [Illinois DCFS - Family Safety Reviews and child abuse or neglect investigations](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/safe-kids/reporting-child-abuse-and-neglect/documents/what-you-need-to-know-about-a-child-abuse-investigation-english.pdf)
- [Illinois DCFS - Forward Together and the SAFE Model](https://dcfs.illinois.gov/safe-kids/forward-together-and-the-safe-model.html)
- [Illinois DCFS - 2025 Annual Report](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/about-us/reports-and-statistics/documents/illinois-dcfs-annual-report-2025.pdf)

### The analytical lesson

This pathway is not one simple funnel. A hotline call, an accepted report, a child on an investigated report, a formal finding, a foster-care entry, a placement, and a permanent exit are different events and populations. We must not add or divide their counts without a valid definition and denominator.

## 2. The Illinois problem documented by official sources

- The Illinois Child and Family Services Review (CFSR) Round 4 Statewide Assessment reports an **observed rate of 14.6%** for reaching permanency within 12 months of foster care entry in **federal FY2023**. The fixed Round 4 national reference for this indicator is **35.2%**. For the formal federal comparison, the Children's Bureau adjusts for factors such as age at entry and compares the resulting risk-standardized performance interval with the national reference. [Illinois CFSR Round 4 Statewide Assessment, p. 19](https://www.cfsrportal.acf.hhs.gov/document/download/OMPOKE#page=19) · [CFSR Technical Bulletin 13A, p. 2](https://www.cfsrportal.acf.hhs.gov/document/download/KgWBMO#page=2)
- Illinois' FY2027 Annual Progress and Services Report says its CFSR permanency indicators have been consistently low compared with national performance, even while later-term permanency and placement-stability measures have improved.
- Illinois' 2025 annual report says overall permanency improved to 36.2% in FY2025. That is encouraging, but it is not the same measure as the federal 12-month entry-cohort indicator and must not be presented as if it were.
- The 2025 Waiting for Placement report records **1,807 placement-wait instances** in FY2025. It describes barriers such as behavioral and developmental needs, specialized treatment needs, staffing shortages, and provider waitlists.
- The same report shows a source-level data-quality issue that must be reconciled. For emergency placements of 30 or more days, it reports an average age of 10.87, while the published age counts sum to 381 and imply an average of about 14.59; the report also states that 64.57% were ages 13-17 and 15.49% were age 18. We will log this as a source anomaly rather than silently choosing one value.

Official evidence sources:

- [Illinois DCFS - FY2027 Annual Progress and Services Report](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/about-us/reports-and-statistics/documents/apsr-2027.pdf)
- [Illinois DCFS - 2025 Annual Report](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/about-us/reports-and-statistics/documents/illinois-dcfs-annual-report-2025.pdf)
- [Illinois DCFS - 2025 Youth in Care Waiting for Placement Report](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/about-us/reports-and-statistics/documents/annual-youth-in-care-waiting-for-placement-report.pdf)

## 3. First reporting question

> Among children entering Illinois foster care in state fiscal years 2018 through 2024, which age groups had the lowest rates of reaching permanency within 12 months, and did those patterns repeat across years?

A DCFS permanency program manager can use the results to decide which age groups to review more closely. The Illinois workflow and reports give the manager specific practices to consider during that review, such as concurrent planning.

## 4. Data sources and their roles

| Source | Role in the project |
|---|---|
| **Illinois DCFS data** | The University of Illinois Children and Family Research Center uses DCFS records to publish the age-group table. The first report uses this table for both the count entering care and the count reaching permanency within 12 months. DCFS publications describe the Illinois workflow and operating conditions. |
| **Adoption and Foster Care Analysis and Reporting System (AFCARS)** | The project cites the published CFSR statewide permanency result for Illinois, which the Children's Bureau calculates from AFCARS submissions under federal rules. |
| **National Child Abuse and Neglect Data System (NCANDS)** | The project cites a published aggregate from the federal *Child Maltreatment 2024* report to describe Illinois child-protection intake. |

The Illinois table uses a July–June fiscal year, and federal fiscal years run October–September. The project's data pipeline uses the published Illinois age-group counts. The federal figures are cited as context. Checking whether the same child or stay appears across sources would require authorized case records and a way to match them. [Illinois age-group table and notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g) · [Federal AFCARS data guide](https://www.ndacan.acf.hhs.gov/datasets/pdfs_user_guides/afcars-foster-care-6-month-file-user-guide.pdf#page=11)

Additional source documentation is available through the dataset catalogs and the Illinois report index. [NDACAN AFCARS Foster Care AB File FY2024](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=310) · [NDACAN NCANDS Child File FFY2024](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=306) · [Illinois DCFS Reports and Statistics](https://dcfs.illinois.gov/contact-us/media-room/reports.html)

### Illinois child-protection intake

In federal FY2024, Illinois reported **72,267 screened-out referrals** to NCANDS. The unit is referrals, and the count describes child-protection intake. The Children's Bureau identifies the NCANDS Agency File as the source for screened-out referral counts. [Children's Bureau, *Child Maltreatment 2024*, table 2–3, Illinois row (archived report)](https://omb.report/downloads/child-maltreatment-the-administration-for-children-and-families/pdf#page=33) · [NDACAN NCANDS Agency File catalog](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=308)

## 5. First measure and options for later reports

The first report measures permanency within 12 months of entering care, by age group. Possible measures for later reports include:

- Permanency within 12 months for children already in care for 12–23 months or for 24 months or more.
- Placement moves per 1,000 days in care.
- Re-entry to foster care within 12 months.
- Time to exit by reunification, guardianship, adoption, and other exit reason.
- Share of placements in family homes, institutions, and group homes.
- Emergency or inappropriate placement-wait instances by age and setting.
- Data quality measures such as missing values, differences between reported and recalculated totals, and the date of the latest release.

## 6. Why this question fits the Senior Business Data Analyst role

The question requires the candidate to demonstrate business requirements, precise KPI definitions, stakeholder-sensitive interpretation, SQL analysis, reusable data modeling, data quality controls, Power BI storytelling, Excel reconciliation, governance, and executive communication. It also builds on the candidate's existing strengths in SQL, Power BI, data engineering, entity resolution, reconciliation, and performance optimization while adding the Illinois child-welfare and business-analysis depth emphasized by the role.

## 7. Decision log

- **First report:** Use the Illinois age-group table for state fiscal years 2018 through 2024. The publisher marks FY2025 as incomplete in the July 5, 2026 extract.
- **Not chosen:** A generic Illinois-versus-national dashboard. It is too broad and would duplicate reporting that agencies already publish.
- **Not chosen:** A causal claim that placement type causes permanency. Public observational data cannot establish that.
- **Data preparation and reporting.** Python prepares the Illinois CSVs, SQLite stores and queries the verified data, and Excel reconciles the SQL output against the published source. The SQLite export provides the data for Power BI. [Data design and database choice](docs/data-design.md) · [Validation results](docs/data-validation.md)

## 8. Day 1 checkpoint

Stage 1 is complete when the learner can explain:

- why a hotline call is not the same as an investigation or foster-care entry;
- what changed in Illinois on July 1, 2026;
- why placement stability and timely permanency are different outcomes;
- why NCANDS, AFCARS, and Illinois DCFS cannot be blindly joined;
- and the exact question the project will answer.

The [first business requirement](business-requirements.md) records who will use the report, the decision it supports, and how to check each of the 28 age-group rows.
