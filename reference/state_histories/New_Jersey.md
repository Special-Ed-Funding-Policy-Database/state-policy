# New Jersey: how the values were settled

New Jersey froze district special education aid in the mid 1990s, paid a dollar amount for each pupil by tier from 1998 to 2002, froze district amounts from 2003 to 2008 and from 2009 paid on an assumed share of total enrollment. In 2012 the budget act set the aid of most districts from the amounts of the year before. It also repaid part of very high pupil costs. Our first reading carried one tier amount and one base figure across many years and read the 2009 law a year early. Later checks entered the yearly tier amounts, emptied pupil fields in frozen years, moved rates for costly pupils to their own columns and set them by payment year.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NJ-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The annual budget act set each district special education aid at an earlier amount. In 1995 it was the 1993-94 entitlement and in 1997 it was the 1995-96 entitlement. In 1996 the act paid the 1994-95 entitlement and added a fixed appropriation shared by growth in special education aid units from 1991 to 1994. | `formula_type` Stipulated and Hybrid; `weight_unit` na | NJ-0001, NJ-0005, NJ-0007, NJ-0009 | NJ-R04 |
| 1998 | A new funding law paid a dollar amount for each classified pupil in four tiers. The first tier paid for related services. Its extraordinary aid for costs above 40000 dollars was not yet funded. | `formula_type` Categorical; `max_weight_value` 8250; `min_weight_value` 2945; `n_weight_categories` 4; `sped_perpupil_amount` 2945; `weight_unit` dollar_tier | NJ-0010, NJ-0023 | NJ-R03, NJ-R06 |
| 1999-2002 | The state kept the four tier amounts. It also paid extraordinary aid for a pupil cost above $40,000 from a fixed appropriation, one year after the cost. The law printed no share of the excess. | `formula_type` Categorical; `max_weight_value` 4 values from 8470 to 13037; `min_weight_value` 4 values from 3024 to 3260; `n_weight_categories` 4; `sped_perpupil_amount` 4 values from 3024 to 3260; `high_cost_threshold` 40000; `weight_unit` dollar_tier | NJ-0016, NJ-0026, NJ-0033, NJ-0037, NJ-0044 | NJ-R01, NJ-R03, NJ-R07 |
| 2003-2008 | The formula was not run after 2002. Districts kept amounts based on their 2002 characteristics. Extraordinary aid continued under a 2001 law with brackets of 60, 70 and 80 percent and later 100 percent of costs above $40,000. | `formula_type` Stipulated; `high_cost_threshold` 40000; `high_cost_rate_pct` 60 and 100, blank in other years; `realized_rate_pct` 4 values from 29.7 to 99.5, blank in other years; `weight_unit` na | NJ-0058, NJ-0184, NJ-0055, NJ-0065, NJ-0067, NJ-0069 | NJ-R02, NJ-R05, NJ-R06 |
| 2009-2018 | The 2007 school funding law paid special education aid on an assumed share of each district total enrollment. In 2012 the budget act set the aid of most districts at the amount of 2011 plus part of the cut made that year. The former Abbott districts had to be funded under the 2007 school funding law, which pays on total enrollment. Extraordinary aid paid 90 percent of costs above $40,000 for pupils in district programs, with 95 percent for the payment of 2010. In several years the paid share was below the law. | `formula_type` Census-based; `high_cost_threshold` 40000; `census_pct` 4 values from 14.69 to 14.92; `high_cost_rate_pct` 90 and 95; `realized_rate_pct` 7 values from 55 to 84, blank in other years; `weight_unit` na | NJ-0075, NJ-0078, NJ-0079, NJ-0094, NJ-0101, NJ-0116, NJ-0073, NJ-0186 | NJ-R06, NJ-R08 |
| 2019-2025 | The same census design continued with later classification rates from the state adequacy reports. Extraordinary aid stayed at 90 percent above $40,000 and was prorated. | `formula_type` Census-based; `high_cost_threshold` 40000; `census_pct` 3 values from 14.92 to 15.9; `high_cost_rate_pct` 90; `realized_rate_pct` 7 values from 50.12 to 90.1; `weight_unit` na | NJ-0116, NJ-0134, NJ-0148, NJ-0164, NJ-0187, NJ-0161 | US-R15 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** One figure stood in the base column for 30 years. The record says 18612 was the special education excess cost in the adequacy report for 2020, not a general annual base.
- **How we found it.** A research pass over the stored base amounts traced the figure to that report.
- **What settled it.** Statutory sentences and agency tables gave amounts for some years and the other years were left blank. Later rounds emptied every year, because New Jersey's special education aid does not multiply this base.
- **Rounds and evidence.** R15. Changes NJ-H029, NJ-H030, NJ-H031, NJ-H032, NJ-H033, NJ-H034, NJ-H035, NJ-H036 and 6 more.
- **What the change log holds.** Nothing for 14 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1997, 1999, 2004-2008, 2014-2016, 2018, 2020-2021, 2023-2024 | 18612 | none | R15 blank |
| `base_perpupil_amount` | 1998, 2000-2002, 2009-2013, 2017, 2019, 2022 | 18612 | R15 11 values from 6720 to 12177 | R21 blank |
| `base_perpupil_amount` | 2003, 2025 | 18612 and 3758.97 | R15 8141 and 13946 | R20 blank |

### 2. Wrong column, `base_perpupil_amount`, fiscal 1998, 2000-2003, 2009-2013, 2017, 2019, 2022, 2025

- **What was wrong or missing.** The stored amounts were removed from the base column. For 2003 the change row says the nominal general amount is not a base for special education. For 1998 to 2022 the change rows give only a file name and the rules on the base and on applicability. For 2025 no record settled the value.
- **How we found it.** A review of which programs use the column in each year.
- **What settled it.** The general rule that a dollar amount counts as the base only when special education weights or units multiply it.
- **Rounds and evidence.** R20, R21. Rules US-R08, US-R23. Changes NJ-H043, NJ-H044, NJ-H045, NJ-H046, NJ-H047, NJ-H048, NJ-H049, NJ-H050 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 11 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1998, 2000-2002, 2009-2013, 2017, 2019, 2022 | 18612 | R15 11 values from 6720 to 12177 | R21 blank |
| `base_perpupil_amount` | 2003, 2025 | 18612 and 3758.97 | R15 8141 and 13946 | R20 blank |

### 3. Wrong year, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 1997-2007

- **What was wrong or missing.** The 2002 amounts stood in the earlier years, and also in 1997, which the earlier law governed. Why 5975 was first stored is not recorded.
- **How we found it.** An August 2026 check of the tier history before the database was changed.
- **What settled it.** The annual tier table that the state education department printed.
- **Rounds and evidence.** R02, R13. Passages NJ-0010, NJ-0023, NJ-0024. Rules NJ-R01, NJ-R03. Changes NJ-H094, NJ-H105, NJ-H141, NJ-H142, NJ-H097, NJ-H098, NJ-H099, NJ-H100 and 11 more.
- **What the change log holds.** Nothing for 19 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1997 | blank | R02 13037 | R13 blank |
| `max_weight_value` | 1998-1999 | blank | R02 13037 | R13 8250 and 8470 |
| `max_weight_value` | 2000-2001 | 13037 | none | R13 12620 and 12827 |
| `min_weight_value` | 1997 | blank | R02 3260 | R13 blank |
| `min_weight_value` | 1998-1999 | blank | R02 3260 | R13 2945 and 3024 |
| `min_weight_value` | 2000-2001 | 3260 | none | R13 3155 and 3207 |
| `sped_perpupil_amount` | 1997 | blank | R02 3260 | R13 blank |
| `sped_perpupil_amount` | 1998-1999 | blank | R02 3260 | R13 2945 and 3024 |
| `sped_perpupil_amount` | 2000-2001 | 5975 | R02 3260 | R13 3155 and 3207 |
| `sped_perpupil_amount` | 2002 | 5975 | none | R02 3260 |
| `sped_perpupil_amount` | 2003-2007 | 5975 | R02 3260 | R20 blank |

### 4. Label, `formula_type`, fiscal 1995-1997

- **What was wrong or missing.** The first label described a schedule that the annual budget acts had set aside. The record marks it as a value error.
- **How we found it.** A later reading of the annual appropriation language.
- **What settled it.** Each act fixed district aid at an earlier entitlement. The 1996 act also shared a fixed sum by counts of aid units.
- **Rounds and evidence.** R20. Passages NJ-0001, NJ-0005, NJ-0007. Rules NJ-R04. Changes NJ-H073, NJ-H074, NJ-H075.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1997 | Categorical | none | R20 Stipulated and Hybrid |

### 5. Wrong year, `census_pct`, `formula_type`, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2008

- **What was wrong or missing.** The law of 2009 was entered a year early. 2008 still belonged to the earlier formula, which was frozen.
- **How we found it.** A July 2026 review of what a district collected for one more mildly disabled pupil.
- **What settled it.** The 2007 school funding law first applies in 2009.
- **Rounds and evidence.** R09, R13. Passages NJ-0058, NJ-0078. Changes NJ-H057, NJ-H069, NJ-H095, NJ-H106, NJ-H143.
- **What the change log holds.** Nothing for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2008 | 14.69 | none | R13 blank |
| `formula_type` | 2008 | Census-based | R09 Categorical | R20 Stipulated |
| `max_weight_value` | 2008 | blank | R09 13037 | R20 blank |
| `min_weight_value` | 2008 | blank | R09 3260 | R20 blank |
| `sped_perpupil_amount` | 2008 | 10898 | R09 3260 | R20 blank |

### 6. Definition, `formula_type`, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2003-2008

- **What was wrong or missing.** The frozen 2002 amounts were not a payment for a current pupil. A first correction in August 2026 had kept the label Categorical and the tier amounts. The year 2007 was read for a time as two programs because one added aid used tier counts.
- **How we found it.** A later reading of the yearly cash schedules, which carried the same special education amount for each district, and a rule decision for 2007.
- **What settled it.** The state report of 2007 says the formula was not run after 2002. The 2007 reduction by tier counts is an adjustment to general aid.
- **Rounds and evidence.** R20, R21. Passages NJ-0058, NJ-0184. Rules NJ-R02, US-R34. Changes NJ-H076, NJ-H101, NJ-H102, NJ-H103, NJ-H112, NJ-H113, NJ-H114, NJ-H149 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 10 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2003-2006 | Categorical | none | R20 Stipulated |
| `formula_type` | 2007 | Categorical | R20 Hybrid | R21 Stipulated |
| `formula_type` | 2008 | Census-based | R09 Categorical | R20 Stipulated |
| `max_weight_value` | 2003-2006 | 13037 | none | R20 blank |
| `max_weight_value` | 2007 | 13037 | none | R21 blank |
| `max_weight_value` | 2008 | blank | R09 13037 | R20 blank |
| `min_weight_value` | 2003-2006 | 3260 | none | R20 blank |
| `min_weight_value` | 2007 | 3260 | none | R21 blank |
| `min_weight_value` | 2008 | blank | R09 3260 | R20 blank |
| `sped_perpupil_amount` | 2003-2007 | 5975 | R02 3260 | R20 blank |
| `sped_perpupil_amount` | 2008 | 10898 | R09 3260 | R20 blank |

### 7. Definition, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The count was first removed because the column then meant disability categories. It was filled again for 1998 to 2002, when the column was defined to count printed payment entries. The other years stay blank. Why zeros were first stored is not recorded.
- **How we found it.** A change of the definition of the column.
- **What settled it.** The law prints four tiers and the rule counts printed entries.
- **Rounds and evidence.** R02, R13, R21. Passages NJ-0010, NJ-0026. Rules US-R05, US-R44. Changes NJ-H116, NJ-H117, NJ-H118.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996, 2008-2025 | 0 | none | R02 blank |
| `n_weight_categories` | 1997, 2003-2007 | 4 | none | R13 blank |
| `n_weight_categories` | 1998-2002 | 4 | R13 blank | R21 4 |

### 8. Wrong column, `census_pct`, `enrollment_cap_pct`, fiscal 2021-2024

- **What was wrong or missing.** The 90 percent reimbursement rate had leaked into the census and enrollment limit columns.
- **How we found it.** A check for rates that equaled the reimbursement rate in states with no such base or limit.
- **What settled it.** The 90 was a repayment rate and not a share of enrollment.
- **Rounds and evidence.** R08. Rules US-R15. Changes NJ-H056, NJ-H068.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2021-2024 | 90 | R08 blank | R21 15.4 and 15.9 |
| `enrollment_cap_pct` | 2021-2024 | 90 | none | R08 blank |

### 9. Wrong year, `census_pct`, fiscal 2013-2014

- **What was wrong or missing.** The rate set by law for 2009 to 2011 stood in later years that had their own rates.
- **How we found it.** Two readers found the printed rate of each year.
- **What settled it.** The state reports print 14.7 for 2013 and 14.78 for 2014.
- **Rounds and evidence.** R20. Passages NJ-0094, NJ-0101. Rules US-R15. Changes NJ-H058, NJ-H059.
- **What the change log holds.** A standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2013-2014 | 14.69 | none | R20 14.7 and 14.78 |

### 10. Missing value, `census_pct`, fiscal 2015-2019, 2021-2024

- **What was wrong or missing.** The 15.4 for 2018 and 2019 matches the rate of the report for 2020. It was removed for lack of a record for those years and a search then filled 14.92. The other years were simply empty.
- **How we found it.** A search of the state adequacy reports.
- **What settled it.** Each report sets the rate until the next report.
- **Rounds and evidence.** R20, R21. Passages NJ-0101, NJ-0116, NJ-0134, NJ-0148. Rules US-R15, US-R50. Changes NJ-H060, NJ-H062, NJ-H063, NJ-H064, NJ-H065, NJ-H066, NJ-H067.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2015-2017 | blank | none | R21 14.78 and 14.92 |
| `census_pct` | 2018-2019 | 15.4 | R20 blank | R21 14.92 |
| `census_pct` | 2021-2024 | 90 | R08 blank | R21 15.4 and 15.9 |

### 11. Wrong year, `census_pct`, fiscal 2025

- **What was wrong or missing.** The 16.5 is printed in the adequacy report for 2026. The record files the change as a gap in evidence and does not call the earlier value an error.
- **How we found it.** A second reading of the legislative budget analysis for 2025.
- **What settled it.** The analysis states that the fixed share in 2025 was 15.9 percent.
- **Rounds and evidence.** R20. Passages NJ-0157, NJ-0164. Rules US-R15. Changes NJ-H061.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2025 | 16.5 | none | R20 15.9 |

### 12. Definition, `formula_type`, fiscal 2010-2025

- **What was wrong or missing.** The extraordinary aid layer for costly pupils had been read as a second funding type. The change row that withdrew the Hybrid label records no reason in words.
- **How we found it.** Not recorded
- **What settled it.** Aid limited to costly pupils is a smaller separate program and does not change the type of the main formula.
- **Rounds and evidence.** R19, R20. Passages NJ-0078, NJ-0079. Rules US-R34. Changes NJ-H070, NJ-H071, NJ-H072, NJ-H078.
- **What the change log holds.** A standard note on how the value was checked for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2010-2025 | Census-based and Formula | R19 Hybrid | R20 Census-based |

### 13. Unsupported value removed, `sped_perpupil_amount`, fiscal 2009-2014

- **What was wrong or missing.** The 10898 is the excess cost amount of the 2009 census formula. It stood in the per pupil column for six years. The reason for the removal is not recorded in words.
- **How we found it.** Not recorded
- **What settled it.** Not recorded. Our reading is that the aid is paid on an assumed share of enrollment and not on each identified pupil, so no pupil schedule applies.
- **Rounds and evidence.** R20. Passages NJ-0078. Rules US-R23. Changes NJ-H150.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2009-2014 | 10898 | none | R20 blank |

### 14. Wrong unit, `high_cost_threshold`, fiscal 2021-2025

- **What was wrong or missing.** The threshold was stored in thousands.
- **How we found it.** A comparison with adjacent years and the state notice.
- **What settled it.** The state notice prints a $40,000 threshold.
- **Rounds and evidence.** R02, R08. Passages NJ-0158. Changes NJ-H088, NJ-H089.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2021-2024 | 40 | none | R08 40000 |
| `high_cost_threshold` | 2025 | 40 | none | R02 40000 |

### 15. Missing value, `high_cost_threshold`, `high_cost_rate_pct`, fiscal 1998-2017

- **What was wrong or missing.** The extraordinary aid terms were absent. They were first added for 2003 to 2008 and the threshold later for the other years. The 80 was the top of three brackets.
- **How we found it.** An August 2026 audit of the extraordinary cost layer and two later searches.
- **What settled it.** The 1996 law, the 2001 amendment and the 2007 law each print $40,000.
- **Rounds and evidence.** R13, R20, R21. Passages NJ-0016, NJ-0055, NJ-0056, NJ-0065, NJ-0073. Rules US-R13. Changes NJ-H090, NJ-H091, NJ-H092, NJ-H080, NJ-H081.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2003 | blank | R13 80 → R20 60 | R25 blank |
| `high_cost_rate_pct` | 2004-2005 | blank | R13 80 | R20 60 |
| `high_cost_rate_pct` | 2006 | blank | R13 100 | R25 60 |
| `high_cost_rate_pct` | 2007-2008 | blank | none | R13 100 |
| `high_cost_threshold` | 1998 | blank | R21 40000 | R23 blank |
| `high_cost_threshold` | 1999-2002 | blank | none | R21 40000 |
| `high_cost_threshold` | 2003-2008 | blank | none | R13 40000 |
| `high_cost_threshold` | 2009-2017 | blank | none | R20 40000 |

### 16. Wrong year, `high_cost_threshold`, fiscal 1998

- **What was wrong or missing.** Aid for the costs of 1997-98 was first paid in 1999. The 1998 budget had no line for this program.
- **How we found it.** Two reads of the payment timing.
- **What settled it.** The law pays this aid in the school year after the cost.
- **Rounds and evidence.** R23. Rules NJ-R06. Changes NJ-H093.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 1998 | blank | R21 40000 | R23 blank |

### 17. Definition, `high_cost_rate_pct`, fiscal 2003-2005

- **What was wrong or missing.** The first entry held the highest bracket. The column now holds the share of the bracket that starts at the stored threshold.
- **How we found it.** A rule on matched pairs of threshold and share.
- **What settled it.** The bracket from $40,000 to $60,000 paid 60 percent.
- **Rounds and evidence.** R20. Passages NJ-0055. Rules US-R13. Changes NJ-H082.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2003 | blank | R13 80 → R20 60 | R25 blank |
| `high_cost_rate_pct` | 2004-2005 | blank | R13 80 | R20 60 |

### 18. Wrong column, `reimbursement_rate_pct`, `high_cost_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The 90 percent applies only to costs above $40,000 for a pupil, so it stood in the wrong column from 2009. For 1995 to 2002 no record supported the 90 and it was taken out. For 2003 to 2008 the rate above the threshold already stood in the high cost column.
- **How we found it.** A search for a record of the rate and a rule on programs paid only above a cost threshold.
- **What settled it.** A rate that applies only above a per pupil cost threshold is a high cost rate.
- **Rounds and evidence.** R20. Passages NJ-0073, NJ-0187. Changes NJ-H137, NJ-H138, NJ-H139, NJ-H083, NJ-H084, NJ-H140.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2009, 2011-2017, 2025 | blank | none | R20 90 |
| `high_cost_rate_pct` | 2010 | blank | R20 90 | R25 95 |
| `reimbursement_rate_pct` | 1995-2025 | 90 | none | R20 blank |

### 19. Wrong year, `high_cost_rate_pct`, fiscal 2003, 2006, 2010

- **What was wrong or missing.** The shares had been entered under the school year of the costs. The aid is paid in a later fiscal year.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** Costs of one school year are paid in the next fiscal year. The act cited prints 95 percent for 2008-09 costs paid in 2009-10. No share was printed for the costs paid in 2003.
- **Rounds and evidence.** R25. Passages NJ-0185, NJ-0186. Rules NJ-R06, NJ-R07, US-R11. Changes NJ-H085, NJ-H086, NJ-H087.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2003 | blank | R13 80 → R20 60 | R25 blank |
| `high_cost_rate_pct` | 2006 | blank | R13 100 | R25 60 |
| `high_cost_rate_pct` | 2010 | blank | R20 90 | R25 95 |

### 20. Missing value, `realized_rate_pct`, fiscal 2004-2007, 2012-2025

- **What was wrong or missing.** The share of eligible costs that the appropriation paid was not stored.
- **How we found it.** Several searches of budget analyses and award memos.
- **What settled it.** Printed statements of the share funded or prorated.
- **Rounds and evidence.** R21, R22, R23, R24. Passages NJ-0060, NJ-0062, NJ-0067, NJ-0069, NJ-0092, NJ-0097, NJ-0105, NJ-0153, NJ-0161. Rules NJ-R05, NJ-R06, US-R11. Changes NJ-H119, NJ-H120, NJ-H121, NJ-H122, NJ-H123, NJ-H124, NJ-H125, NJ-H126 and 10 more.
- **What the change log holds.** A reason in words or a quotation for 18 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2004, 2025 | blank | none | R22 99.5 and 61.8 |
| `realized_rate_pct` | 2005 | blank | none | R24 74.1 |
| `realized_rate_pct` | 2006-2007, 2012-2020 | blank | none | R23 11 values from 29.7 to 84 |
| `realized_rate_pct` | 2021-2024 | blank | none | R21 4 values from 62.5 to 90.1 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1998-2002 | 4 | R13 blank | R21 4 |
| `formula_type` | 2010-2014 | Census-based | R19 Hybrid | R20 Census-based |
| `weight_unit` | 1998-2000 | blank | R03 dollar_tier → R19 multiplier | R20 dollar_tier |
| `weight_unit` | 2007 | blank | R03 dollar_tier → R19 na → R20 dollar_tier | R21 na |

## Other changes

44 of the 166 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 28, `weight_unit` 16. `value_history.csv` lists them.

## Still open

- The class of 2012 is open and stays Census-based. The budget act set the aid of most districts at the amount of 2011 plus part of the cut made that year. The former Abbott districts had to be funded under the 2007 school funding law, which pays on total enrollment (Office of Legislative Services, analysis of the fiscal 2013 budget of the Department of Education, pages 16 and 17). In September 2026 two readings of the act coded the year Stipulated. A check replaced this with Hybrid because aid for very costly pupils counted as a second type. In October that aid no longer changed the type and the year returned to Census-based. The stored value rests on the 2007 law carried forward and no ruling covers a year with two methods. This account first said that the class would be Stipulated. That was wrong because it left out the former Abbott districts.
- Two program rows of 2012, special education categorical aid and transportation aid, cite the 2007 law and not the records of 2012.
- No paid share is stored for 1999 to 2003 and 2008 to 2011. One legislative table prints 23.3 percent for the costs that 2008 would have paid.
- The assumed share of 14.69 for 2012 is continued from the law, which leaves later rates to the adequacy reports.
- One table gives a separate public or private placement 75 percent. The release stores only the in-district share of 90 percent.
- A 2007 agency formula document and the law print 10,898 for an excess cost that five later tables print as 10,897.
- Some state grants for 2003 to 2008, among them nonpublic transportation aid and one state school for the deaf, are recorded as a known gap in the program lists.

## Errors and open questions listed after the release

- `formula_type`, special education categorical aid (NJ-C6) and transportation aid (NJ-C8), fiscal 2012. These are open. `reference/KNOWN_LIMITS.md` gives the reason.
