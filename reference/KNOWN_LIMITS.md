# Known limits of v1.0.0

## Scope of the channel table

The channel table records the state payments for special education that the project found and tied to a fiscal year in a saved record. It is not a complete census of small state appropriations: named schools for deaf or blind pupils, preschool and early-intervention programs, capital projects, training grants and similar items are stored for some states and years and not for others, and their absence from a year does not show that the state paid nothing. `formula_type`, `allocation_mechanism` and the other label columns are computed from the channels the table holds.

Of the rows of `funded_channels`, 324 are marked unclear and 57 are marked no in `funded`. In 58 of 1,581 state-years no named funded main channel is stored. In 48 of these 58 state-years `formula_type` is filled. In 14 of them no main channel is stored. They are New Hampshire 2005 and Rhode Island 2013-2025, all stored as `High-cost reimbursement`. In 16 the main channel is marked no in `funded`. They are Connecticut 2003-2005, stored as `High-cost reimbursement`, and Rhode Island 1999-2006 and 2008-2012, stored as `No separate SPED allocation`. In 18 the main channel is marked unclear. They are Connecticut 2008-2025, stored as `High-cost reimbursement`. In the other 10 state-years `formula_type` is blank.

## Payments printed in saved records and not stored

These payments are printed in saved records and not stored, or stored for fewer years than the records print. None is a main formula except where stated.

1. Alabama: Institute for Deaf and Blind children and youth programs FY1996-98 and FY2003, preschool special education FY2009-15 and FY2017, Southwest School of Deaf and Blind FY2005-23 and FY2025, special-education professional development FY2019-23 and FY2025.
2. Alabama FY2024, main: the special-education teacher stipend ($4,641,710, $1,000 for each state-funded special-education teacher, Act 2023-379). `formula_type` for FY2024 is stored as Census-based without it. FY2025 stores the stipend and is Hybrid.
3. California state special schools FY2014-20. Connecticut American School for the Deaf FY2005, FY2018-20 and FY2025, and aid for blind children FY2018-20.
4. Florida School for the Deaf and the Blind FY2001-25. It is stored for FY1997 only. The acts of FY1996 and FY1998-2000 also print it.
5. Georgia: three state schools FY1995-2004, special education at state institutions FY2001-05, residential treatment facilities FY2014.
6. Hawaii capital items for special-education classrooms and barriers FY1996, FY2000-01, FY2006-07 and FY2012-13.
7. Illinois Early Intervention FY1997. Massachusetts collaborative transportation grants FY2006. Michigan MiBLSI FY2020. Maryland non-public placements FY1995-96.
8. New Jersey FY2003-08: nonpublic handicapped transportation aid and the Katzenbach School. Distance learning grants FY2003.
9. New York FY1995-97: declassification support services aid, save-harmless aid, the summer component of twelve-month programs and aid for agency placements (stored from FY1998). In 3 cells of `annual_applicability` the reason is `applicability_not_established` for this cause.
10. North Dakota family transportation FY2015-17 and FY2021. South Carolina BabyNet autism therapy FY2015 and FY2024-25. Texas dyslexia coordinators FY2019-20 and the dyslexia allotment of FY2020. Virginia jails FY2001-02.
11. Washington School for the Blind FY1996-2002 and FY2004-17 and School for the Deaf FY1996-2017. Wisconsin open-enrollment transfer FY2017.

Stored rows whose `funded` flag is unclear or no although a saved line prints an amount: Utah UT-C10 and UT-C11 FY2019 (the line is in a budget table marked DRAFT), MD-RETURNEES FY1995, NM-C13 FY2018, NM-C18 FY2025, VT-UNUSUAL FY2025, WV-C6 FY2025, WV-C7 FY2022-23, OR-P FY2004-17, WA-OMBUD FY2015, CO-PRESCHOOL FY2025.

Arizona AZ-EXTRA FY2002-03 is stored as a main channel. The act makes it a grant on application.

The search for such payments did not cover every state-year. It did not cover Delaware, Idaho, Indiana, Kentucky, Louisiana, Nebraska, Ohio, Oklahoma and Rhode Island.

## Errors found after the release

For `law_text`, AI models compared each printed passage with the saved document, and with the page image where the text copy was damaged or words could be struck out. We traced how each doubtful entry had been decided before we called it an error. [`known_errors.csv`](known_errors.csv) lists the same entries by state, year and table. The entries below are wrong in v1.0.0 and are not yet changed. Three concern a column of `sped_formula_parameters_panel`. They are the formula class of Alabama 2024 and the lowest weight and the number of weights of Oklahoma in 2023 to 2025. No rate and no `primary_weight_value` is among them. One base amount is open (Kentucky, fiscal 2001, below).

| State | Entry | Fiscal years | In the release | In the law |
|---|---|---|---|---|
| Alabama | `schedule_entries` AL-S1, pupils per teacher unit in grades 9 to 12 | 2009 | 38 | 18 |
| Alabama | `formula_type`, the class of the year | 2024 | Census-based, without the stipend for special-education teachers | Act 2023-379 pays the stipend. With it the class would be Hybrid, as in fiscal 2025 |
| Arizona | `schedule_entries` AZ-INSTITUTION-RATES | 1996 | damaged digits | 9,924.71, 8,493.84, 8,832.27 and 12,788.94 |
| Arizona | `schedule_entries` AZ-INSTITUTION-RATES | 1997 | damaged digits | 9,979.46, 9,374.76, 11,425.26 and 13,776.86 |
| Arizona | `schedule_entries` AZ-INSTITUTION-RATES | 1998 | damaged digits | 13,222.99, 10,404.24, 11,341.36 and 14,718.45 |
| Arizona | `schedule_entries` AZ-RESIDENTIAL-RATES | 1995 | damaged digits | 5,215.69, 6,929.24 and 7,199.67 |
| Arizona | `schedule_entries` AZ-S1, kindergarten weight 1.352 | 2011 | in force | struck out in the act |
| Delaware | `funded_channels` DE-C4, Program for Children with Disabilities | 2011 | listed, with `funded` = unclear | replaced by 77 Del. Laws ch. 363, approved July 12, 2010 |
| Massachusetts | `funded_channels` MA-C17, count that drives the preschool enrollment | 2015-2019 | identified pupils | pupils enrolled in preschool programs. Fiscal 2020 and 2021 rest on the same reading and are not settled |
| Michigan | `funded_channels` MI-C33, autism center | 2004 | funded | section repealed by 2003 PA 158, effective October 1, 2003 |
| New Mexico | `funded_channels` NM-C10 | 2008-2009 | funded | item vetoed |
| New Mexico | `funded_channels` NM-C11 | 2014 | funded | item vetoed |
| Ohio | `funded_channels` OH-O2, one-eighth payment for related services | 2000-2001 | funded as a separate payment | paid in fiscal 1999 only. Am. Sub. H.B. 282 of 1999 drops the payment from section 3317.024 and makes one-eighth part of a rule on what a district must spend |
| Oklahoma | `min_weight_value` | 2023-2025 | 0 | 0.05. Under the department's guidance a pupil with developmental delay receives the weight of the suspected disability, so the 0.000 printed beside a count of 0 pupils is not a weight |
| Oklahoma | `n_weight_categories` | 2023-2025 | 13 | 12, without the line for developmental delay |
| Tennessee | `schedule_entries` TN-MATERIALS, label of the entry 11.25 | 2011 | Academic exit exam | Technical exit exam |
| Tennessee | `schedule_entries` TN-S1, label of the entry 350 | 2011 | Elementary guidance | Secondary guidance |

Some blanks can be filled from the page image. They are the general grade weights of the District of Columbia (DC-G1) for fiscal 2015 and 2016, its general add-on weights (DC-S1) for fiscal 2012, three general program weights of Georgia (GA-S1) for fiscal 2006 and two transportation percentages of Michigan (MI-S1) for fiscal 1995.

New Jersey in fiscal 2012 is open and its class stays Census-based. The budget act set the aid of most districts at the amount of 2011 plus part of the cut made that year. The former Abbott districts had to be funded under the 2007 school funding law, which pays on total enrollment (Office of Legislative Services, analysis of the fiscal 2013 budget of the Department of Education, pages 16 and 17). No coding rule covers a year in which one program pays districts in two ways. The rows of 2012 for the programs NJ-C6 and NJ-C8 cite the 2007 law and not the records of 2012. This page first listed the class and the two rows as errors and said that the class would be Stipulated. That was wrong because it left out the former Abbott districts. `census_pct` stores 14.69, the percentage of the 2007 law. The amounts of most districts were not computed with it that year.

Three notes are inexact and their entries stand. The payer named for Connecticut CT-C11 in fiscal 2013 to 2015 changed on July 1, 2012. The attorney-fee clause named for Minnesota MN-C17 is absent from the editions of the statute after 1998. The North Dakota label "185125" in fiscal 2014 and 2015 should read 125.

The count of Oklahoma's weights rests on two sources. `n_weight_categories` is 10 in fiscal 2011 and 2017, when it follows the ten special-education weights of the statute. It is 11 in the years before and after, when it follows the worksheet of the State Department of Education. The worksheet adds autism and traumatic brain injury at 2.4 and joins two of the statute's categories at 1.3. The printed weights are the same in both.

Arkansas's `high_cost_threshold` and `high_cost_rate_pct` are blank with the class `NO_RECORD` in fiscal 2000 to 2004, although a document exists. The rule of those years (ADE 108) makes a case eligible when a student's cost reaches $30,000. It then pays 60 percent of the first $20,000, 40 percent of the cost up to $60,000 and 30 percent above that, to a limit of $30,000. The rule states no single threshold and share in the form the columns hold and we have not settled what they should store.

Kentucky's `base_perpupil_amount` for fiscal 2001 is 3,046. A later legislative table built from the department's final calculations prints it. The 2000 budget act (Kentucky Acts 2000, chapter 549) prints 2,994 for that year. Rule US-R10 stores the enacted amount and not the amount paid, so the value probably has to change to 2,994. When we stored 3,046 the figure of the act had not been quoted.

## Policy values

- South Dakota: the minimum weight value rises from 8,111.33 in FY2019 to 13,074.98 in FY2020 because Level 6 is flagged as not school-age from FY2020. Earlier years flag it as unclear.
- Iowa FY1995-97 store three categories by convention. The schedule has no entries before FY1998.
- Alaska FY1995-98 has no base amount per pupil. The law of those years sets a value for one instructional unit.
- In 62 rows of `statute_quotes_panel` the quoted text was not located. Their URL and locator have not been verified against source text.
- `reform_event` is 1 in 140 state-years of `sped_formula_parameters_panel` and `sped_master_panel`, 138 of `sped_master_clean` and 93 of `sped_master_gold`. Through `reform_id`, these state-years carry 144 of the 145 rows of `sped_reforms_long`. Only `35_2019_117` (New Mexico 2019) is not attached. The flag is therefore 1 in the state-year of every attached row, whatever its `reform_type`. Eight attached rows describe a proposal, a commission or an agency analysis, not an enacted change. They are `02_2025_7` (Alaska 2025), `10_2024_35` (Delaware 2024), `16_2023_56` (Idaho 2023), `32_2021_105` (Nevada 2021), `33_2025_109` (New Hampshire 2025), `41_2024_139` (Oregon 2024), `41_2025_140` (Oregon 2025) and `54_2025_189` (West Virginia 2025). `39_2009_130` (Ohio 2009) describes a model that was proposed and not fully implemented. `55_2024_193` (Wisconsin 2024) describes rate targets that were proposed and not enacted, and a budget amount. To select reforms by kind, split `reform_id` at the vertical bar, join the parts to `sped_reforms_long` on `reform_id` and filter on `reform_type`.
- In `sped_reforms_long`, two Maine rows cite LD 1 and give different enactment years. `23_2005_78` (`legislation` "LD 1 sec. 15753") has `year_enacted` 2005. `23_2006_77` (`legislation` "LD 1 (P.L. 2005 Ch. 2)") has `year_enacted` 2004.
- In `sped_reforms_long`, the `legislation` text of `53_2021_182` (Washington) refers to "the FY2020 row above". That row is `53_2020_181`. The reference depends on the order of the rows.

## Outcome and finance series

- State per-pupil rate: the numerator is F-33 item C05, state revenue for special education programs, a categorical item that can be small and is not total state special-education aid.
- Per-pupil rates: each rate is the stored numerator over `sped_count_3_21` of the same row. A rate is blank where the count or the numerator is blank, or where the numerator is 0. In `sped_master_panel` the filled cells are `state_sped_perpupil` 797, `fed_idea_perpupil` 1,071, `combined_sped_perpupil` 1,091 and `teacher_sal_perpupil` 849.
- Graduation rates: in `sped_master_panel`, outside the District of Columbia, `sped_grad_rate` is blank in 22 state-years from 2005 to 2023. Thirteen of them are in the years 2011 to 2016. Of these 13, 9 are blank because the federal file suppresses the regular-diploma count. In the other 4, Illinois 2014-2016 and Ohio 2014, the federal file prints no count (* or -). The remaining 9 blank state-years are Louisiana 2018, New Mexico 2023, Oklahoma 2023, Texas 2007, Vermont 2006-2008 and 2017, and Washington 2006. This release does not record why they are blank.
- Exit rates: in `sped_master_panel`, outside the District of Columbia, `sped_dropout_rate` is blank in 15 state-years from 2005 to 2023 and `sped_transfer_rate` in 17. Six cells are blank because the federal file prints no count (x, or - for data not available). They are `sped_dropout_rate` in Hawaii 2005 (x) and New Mexico 2005 (x), and `sped_transfer_rate` in Washington 2005 (-), Washington 2007 (-), Washington 2008 (-) and Washington 2009 (x). The other 13 blank state-years are the same in both columns and are also blank in `sped_grad_rate`. They are Illinois 2014-2016, Louisiana 2018, New Mexico 2023, Ohio 2014, Oklahoma 2023, Texas 2007, Vermont 2006-2008 and 2017, and Washington 2006. This release does not record why they are blank. The years are the values of `year`.
- Exit rates, series break: From 2005 to 2007 the federal total exiting count includes students who transferred to regular education or moved and continued. From 2008 it does not. The three exit rates are not comparable across 2007 and 2008. The federal files show this in 124 of 124 state-years from 2005 to 2007 and in 768 of 768 state-years from 2008 to 2023 in which the total is printed and no category is suppressed (- counts as 0).
- District of Columbia: `sped_grad_rate`, `sped_dropout_rate`, `sped_transfer_rate`, `discipline_total_removals` and `discipline_oss_gt10` are blank in every year. Federal values exist and are not in this release.
- Civil Rights Data Collection: Hawaii 2020 stores 0 in `iss_idea` and in `oss_idea` with 294 reporting schools. The two zeros are not confirmed against the school files.
- QCEW: BLS withholds employment and wages in 44 state-years. They are blank.
- `moe_state_sped_appropriation` is not an IDEA maintenance-of-effort figure. In every filled row it equals `state_sped_revenue` of the same state and year. It is filled from 2014 to 2022.
- `moe_state_sped_pct_change_yoy` is 0 in every filled cell of 2023, 2024 and 2025, and `moe_state_sped_appropriation` is blank in those years. These zeros are not measured changes. Treat them as missing. There are 111 such rows in 37 states in `sped_master_panel`, `sped_master_clean` and `sped_policy_panels_long`, and 68 rows in 27 states in `sped_master_gold`.
- `annual_mean_wage_sped` is 0 for Hawaii 2011 in `bls_oes_sped_teachers_state_year`, `sped_master_panel` and `sped_master_clean`. The same rows give 1,250 in `emp_sped_teachers`. The 0 is not a measured wage. Treat it as missing. `sped_master_gold` has no Hawaii 2011 row.

## Source registry

- Three entries of `sources/SOURCES.csv` carry the text `https://pdftotext` in `url`. It is not a web address. In `7f17767a367c6349` and `d830311243b97ebb` it is the only value of `url`. In `cb8cdcb9689af243` it is the second of two values. The `hash_describes` value of these entries does not apply to that text.
