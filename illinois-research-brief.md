# Illinois foster care permanency research brief

This brief explains how Illinois defines entry into care and why the report compares 12-month permanency rates by age.

## 1. Illinois child-welfare pathway from intake to permanency

The Illinois Department of Children and Family Services (DCFS) introduced the Forward Together workflow on July 1, 2026. It provides current agency context and postdates the Illinois state FY2018–FY2024 entry cohorts in this project.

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

### What the counts represent

Hotline calls, investigations and foster care entries count different events. The denominator for this rate includes only eligible entries into care. A referral count would include families whose children never entered care.

## 2. The Illinois problem documented by official sources

- The Illinois Child and Family Services Review (CFSR) Round 4 Statewide Assessment reports an **observed rate of 14.6%** for reaching permanency within 12 months of foster care entry in **federal FY2023**. The fixed Round 4 national reference for this indicator is **35.2%**. For the formal federal comparison, the Children's Bureau adjusts for factors such as age at entry and compares the resulting risk-standardized performance interval with the national reference. [Illinois CFSR Round 4 Statewide Assessment, p. 19](https://www.cfsrportal.acf.hhs.gov/document/download/OMPOKE#page=19) · [CFSR Technical Bulletin 13A, p. 2](https://www.cfsrportal.acf.hhs.gov/document/download/KgWBMO#page=2)
- Illinois' FY2027 Annual Progress and Services Report says its CFSR permanency indicators have been consistently low compared with national performance, even while later-term permanency and placement-stability measures have improved.

Official evidence sources:

- [Illinois DCFS - FY2027 Annual Progress and Services Report](https://dcfs.illinois.gov/content/dam/soi/en/web/dcfs/documents/about-us/reports-and-statistics/documents/apsr-2027.pdf)

## 3. Reporting question

> Among children entering Illinois foster care in state fiscal years 2018 through 2024, which age groups had the lowest rates of reaching permanency within 12 months, and did those patterns repeat across years?

A DCFS permanency program manager can use the results to decide which age groups to review more closely. The Illinois workflow and reports give the manager specific practices to consider during that review, such as concurrent planning.

## 4. Data sources and their roles

| Source | Role in the project |
|---|---|
| **Illinois DCFS data** | The University of Illinois Children and Family Research Center uses DCFS records to publish the age-group table. The report uses this table for both the count entering care and the count reaching permanency within 12 months. DCFS publications describe the Illinois workflow and operating conditions. |
| **Adoption and Foster Care Analysis and Reporting System (AFCARS)** | The project cites the published CFSR statewide permanency result for Illinois, which the Children's Bureau calculates from AFCARS submissions under federal rules. |
| **National Child Abuse and Neglect Data System (NCANDS)** | The project cites a published aggregate from the federal *Child Maltreatment 2024* report to describe Illinois child-protection intake. |

The Illinois table uses a July–June fiscal year, and federal fiscal years run October–September. The project's data pipeline uses the published Illinois age-group counts. The federal figures are cited as context. Checking whether the same child or stay appears across sources would require authorized case records and a way to match them. [Illinois age-group table and notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g) · [Federal AFCARS data guide](https://www.ndacan.acf.hhs.gov/datasets/pdfs_user_guides/afcars-foster-care-6-month-file-user-guide.pdf#page=11)

Additional source documentation is available through the dataset catalogs and the Illinois report index. [NDACAN AFCARS Foster Care AB File FY2024](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=310) · [NDACAN NCANDS Child File FFY2024](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=306) · [Illinois DCFS Reports and Statistics](https://dcfs.illinois.gov/contact-us/media-room/reports.html)

### Illinois child-protection intake

In federal FY2024, Illinois reported **72,267 screened-out referrals** to NCANDS. The unit is referrals, and the count describes child-protection intake. The Children's Bureau identifies the NCANDS Agency File as the source for screened-out referral counts. See Children’s Bureau, *Child Maltreatment 2024*, table 2–2, “Screened-out Referrals 2020–2024,” Illinois row, p. 14. [NCANDS Agency File catalog](https://www.ndacan.acf.hhs.gov/datasets/dataset-details.cfm?ID=308)

## 5. Interpretation and limits

A child can remain with one relative throughout the first year in care and reach legal guardianship later. That child can have zero placement moves and still miss the 12-month permanency threshold. The age-group counts cannot establish why an exit took longer.

## 6. Reporting decisions

- The July 5, 2026 extract marks FY2025 incomplete. The analysis covers the seven complete entry years in that extract.
- Each annual comparison ranks the four age groups using unrounded rates. The statewide total serves as a reconciliation check.
- Illinois and federal reporting calendars differ. The chart uses Illinois counts throughout to keep each comparison consistent.

The [business requirements](business-requirements.md) define eligibility and acceptance checks for all 28 age-group and year combinations. The [data design](docs/data-design.md) documents the calculation and refresh process.
