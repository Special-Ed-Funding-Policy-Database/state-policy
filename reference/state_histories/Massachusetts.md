# Massachusetts: how the values were settled

Massachusetts funded special education through its foundation budget, which assumes a fixed share of pupils receive it. From 2004 a second program repaid 75 percent of costs above about four times the per-pupil foundation budget. Our first reading put the reimbursement threshold multiple 4 into several weight and percentage columns and carried one early base figure across all years. Later rounds rebuilt the reimbursement series from the department's table and settled which share belongs in which column.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2001 | The foundation budget counted an assumed special education enrollment of 3.5 percent outside vocational programs. It also assumed a share for pupils placed out of district. Smaller programs repaid some costs. | `formula_type` Census-based; `census_pct` 3.5; `weight_unit` na | MA-0001, MA-0002, MA-0003 | US-R15 |
| 2002-2003 | The foundation budget used an assumed share of 3.75 percent. | `formula_type` Census-based; `census_pct` 3.75; `weight_unit` na | MA-0034, MA-0035 | MA-R04, US-R15 |
| 2004-2019 | The assumed share stayed at 3.75 percent. A reimbursement program paid 75 percent of a pupil's cost above 4 times the state average foundation budget per pupil. It paid less than 75 percent in several years. | `formula_type` Census-based; `high_cost_threshold` 16 values from 29320 to 45793; `census_pct` 3.75; `cost_threshold_multiplier` 4; `high_cost_rate_pct` 75; `realized_rate_pct` 11 values from 40.16 to 75; `weight_unit` na | MA-0035, MA-0040, MA-0043, MA-0048, MA-0071 | MA-R02, US-R11, US-R34 |
| 2020-2025 | A 2019 law raised the assumed share step by step toward 4 percent and added transportation costs to the reimbursement. From 2022 the threshold was an indexed dollar amount. | `formula_type` Census-based; `high_cost_threshold` 6 values from 46704 to 52419; `census_pct` 5 values from 3.79 to 3.93; `cost_threshold_multiplier` 4, blank in other years; `high_cost_rate_pct` 75; `realized_rate_pct` 75; `weight_unit` na | MA-0101, MA-0103, MA-0109, MA-0111, MA-0121, MA-0142 | MA-R01, MA-R02, MA-R03, US-R13 |

## What changed and why

### 1. Wrong number, `base_perpupil_amount`, fiscal 2004-2025

- **What was wrong or missing.** One early foundation figure stood in every year. A threshold amount had also been placed in the 2025 base column.
- **How we found it.** A second round of our own checks against the department's annual series.
- **What settled it.** The department's table of reimbursement thresholds by year.
- **Rounds and evidence.** R02, R04. Passages MA-0043. Changes MA-H009, MA-H010, MA-H011, MA-H012, MA-H013, MA-H014, MA-H015, MA-H016 and 15 more.
- **What the change log holds.** Nothing for 23 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2004-2024 | 25632 and 28149 | R04 21 values from 7330 to 12930.25 | R21 blank |
| `base_perpupil_amount` | 2025 | 51721 | R02 52419 → R04 13104.75 | R21 blank |

### 2. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2003

- **What was wrong or missing.** The figure could not be a per-pupil base for these years.
- **How we found it.** A cleanup of the base column across states.
- **What settled it.** The value could not be a per-pupil base amount and a census state has none.
- **Rounds and evidence.** R07. Rules US-R08. Changes MA-H032.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2003 | 25632 | none | R07 blank |

### 3. Wrong column, `base_perpupil_amount`, fiscal 2004-2025

- **What was wrong or missing.** The benchmark sets the reimbursement threshold. No weight multiplies it.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** A base amount is one that special education weights multiply.
- **Rounds and evidence.** R21. Rules US-R08, US-R23. Changes MA-H033, MA-H034, MA-H035, MA-H036, MA-H037, MA-H038, MA-H039, MA-H040 and 14 more.
- **What the change log holds.** A reference to a working file for 22 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2004-2024 | 25632 and 28149 | R04 21 values from 7330 to 12930.25 | R21 blank |
| `base_perpupil_amount` | 2025 | 51721 | R02 52419 → R04 13104.75 | R21 blank |

### 4. Wrong column, `cost_threshold_multiplier`, `enrollment_cap_pct`, `high_cost_rate_pct`, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `reimbursement_rate_pct`, fiscal 2004-2025

- **What was wrong or missing.** The number 4 is the multiple of average cost that starts reimbursement. It is not a weight, a share or a cap.
- **How we found it.** A cleaning round in May 2026.
- **What settled it.** The statute reimburses costs above four times the average foundation budget.
- **Rounds and evidence.** R03, R04. Passages MA-0048. Rules US-R16, US-R55. Changes MA-H069, MA-H071, MA-H084, MA-H106, MA-H107, MA-H110, MA-H122, MA-H123 and 2 more.
- **What the change log holds.** Nothing for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2004-2021 | blank | none | R03 4 |
| `cost_threshold_multiplier` | 2022-2025 | blank | R03 4 | R21 blank |
| `enrollment_cap_pct` | 2021-2024 | 4 | none | R04 blank |
| `high_cost_rate_pct` | 2021-2024 | 4 | none | R04 75 |
| `max_weight_value` | 2004-2025 | 4 | none | R04 blank |
| `min_weight_value` | 2004-2025 | 4 | none | R04 blank |
| `primary_weight_value` | 2004-2025 | 4 | none | R04 blank |
| `reimbursement_rate_pct` | 2015-2024 | 4 | R04 4 values from 72.09 to 75 | R20 blank |

### 5. Wrong number, `high_cost_threshold`, fiscal 2025

- **What was wrong or missing.** The stored number was a cut-off form of the dollar threshold.
- **How we found it.** Not recorded
- **What settled it.** The department's threshold table.
- **Rounds and evidence.** R02. Passages MA-0138. Changes MA-H095.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2025 | 52 | none | R02 52419 |

### 6. Missing value, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 2015-2024

- **What was wrong or missing.** The yearly thresholds were not stored. The rates of 2015 to 2017 were not stored either, and the 2018 rate of 75 was replaced by 74.48. The department table keys these values to the year of services.
- **How we found it.** The rebuild of the annual series.
- **What settled it.** The department's table of thresholds and reimbursement percentages.
- **Rounds and evidence.** R04. Passages MA-0080, MA-0083, MA-0085, MA-0089, MA-0092, MA-0096, MA-0106, MA-0111, MA-0121, MA-0129. Rules MA-R02. Changes MA-H080, MA-H081, MA-H082, MA-H083, MA-H096, MA-H097, MA-H098, MA-H099 and 6 more.
- **What the change log holds.** Nothing for 14 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2015 | blank | none | R04 75 |
| `high_cost_rate_pct` | 2016-2017 | blank | R04 73.16 and 72.09 | R20 75 |
| `high_cost_rate_pct` | 2018 | 75 | R04 74.48 | R20 75 |
| `high_cost_threshold` | 2015-2024 | blank | none | R04 10 values from 41944 to 51721 |

### 7. Definition, `high_cost_rate_pct`, `realized_rate_pct`, `reimbursement_rate_pct`, fiscal 2004-2025

- **What was wrong or missing.** The columns held the share actually paid. The later definition holds the statute's share and puts the paid share in its own column.
- **How we found it.** A later audit of the whole data set.
- **What settled it.** Rate columns hold the share the law prints before proration.
- **Rounds and evidence.** R20. Passages MA-0043, MA-0060, MA-0064, MA-0101. Rules US-R11, US-R12. Changes MA-H085, MA-H086, MA-H087, MA-H088, MA-H089, MA-H090, MA-H091, MA-H092 and 24 more.
- **What the change log holds.** A reference to a working file for 32 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2004, 2008-2012, 2014 | 7 values from 40.16 to 74.5 | none | R20 75 |
| `high_cost_rate_pct` | 2016-2017 | blank | R04 73.16 and 72.09 | R20 75 |
| `high_cost_rate_pct` | 2018 | 75 | R04 74.48 | R20 75 |
| `realized_rate_pct` | 2004-2025 | blank | none | R20 11 values from 40.16 to 75 |
| `reimbursement_rate_pct` | 2004-2014, 2025 | 8 values from 40.16 to 75 | none | R20 blank |
| `reimbursement_rate_pct` | 2015-2024 | 4 | R04 4 values from 72.09 to 75 | R20 blank |

### 8. Definition, `formula_type`, fiscal 2004-2025

- **What was wrong or missing.** Under the later definition the label follows the foundation budget. The reimbursement program is a smaller one beside it, so earlier labels that followed it were relabelled.
- **How we found it.** Several verification passes. One reading took the reimbursement program as the main one and the next counted both programs as main.
- **What settled it.** The assumed enrollment share in the foundation budget is the main program, so it sets the type.
- **Rounds and evidence.** R04, R19, R20. Passages MA-0035, MA-0048, MA-0102, MA-0143. Rules US-R02, US-R27, US-R34. Changes MA-H072, MA-H073, MA-H074, MA-H075, MA-H076, MA-H077, MA-H078, MA-H079.
- **What the change log holds.** A standard note on how the value was checked for 4 changes, a reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2004-2014 | High-cost reimbursement | R19 Hybrid | R20 Census-based |
| `formula_type` | 2015-2025 | Formula or Hybrid or Cost reimbursement | R04 High-cost reimbursement → R19 Hybrid | R20 Census-based |

### 9. Wrong number, `census_pct`, fiscal 1995-2003

- **What was wrong or missing.** The 1993 act prints 3.5 and a 2002 act prints 3.75. The stored figure of 5 matched neither. For 2002 we replaced it with 3.5 and later with 3.75.
- **How we found it.** A later audit of the whole data set and then a last check of the 2002 year.
- **What settled it.** The text made for 2002 is the agency budget sheet with 3.75. It governs over the older act.
- **Rounds and evidence.** R20, R28. Passages MA-0001, MA-0034, MA-0035. Rules MA-R04, US-R15. Changes MA-H057, MA-H058, MA-H059, MA-H068.
- **What the change log holds.** A reference to a working file for 3 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 1995-2001, 2003 | 5 | none | R20 3.5 and 3.75 |
| `census_pct` | 2002 | 5 | R20 3.5 | R28 3.75 |

### 10. Wrong number, `census_pct`, fiscal 2004-2025

- **What was wrong or missing.** A review in September 2026 took the figures out as the threshold multiple. That was right for 4. The share of 3.75 was later entered again from the law. The 3.75 for 2020 did not match the 3.79 of that year.
- **How we found it.** Later searches of the records and a last check of the 2020 year.
- **What settled it.** The 2002 act, the department's foundation budget sheets and the yearly budget acts print the assumed share.
- **Rounds and evidence.** R14, R21, R22, R25. Passages MA-0035, MA-0071, MA-0102, MA-0107, MA-0117, MA-0126, MA-0135, MA-0142. Rules US-R15. Changes MA-H055, MA-H056, MA-H060, MA-H061, MA-H062, MA-H063, MA-H064, MA-H065 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 8 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2004-2017, 2025 | blank | none | R21 3.75 and 3.93 |
| `census_pct` | 2018-2019, 2022-2024 | 3.75 and 4 | R14 blank | R21 4 values from 3.75 to 3.9 |
| `census_pct` | 2020 | 3.75 | R14 blank → R21 3.75 | R25 3.79 |
| `census_pct` | 2021 | 4 | R14 blank | R22 3.79 |

### 11. Unsupported value removed, `cost_threshold_multiplier`, fiscal 2022-2025

- **What was wrong or missing.** From 2022 the law indexes a dollar threshold and prints no multiple.
- **How we found it.** A review of each cell.
- **What settled it.** The indexed dollar amount is the threshold from 2022. The 2021 budget act still names 4 times the average.
- **Rounds and evidence.** R21. Passages MA-0101, MA-0109. Rules US-R13, MA-R01. Changes MA-H070.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2022-2025 | blank | R03 4 | R21 blank |

### 12. Unsupported value removed, `n_weight_categories`, `sped_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The dollar figure of 206884 was too large to be an amount per pupil. The reason for the blank counts of weight categories is not recorded. Our reading is that the state pays on assumed shares of enrollment and has no pupil schedule to count.
- **How we found it.** Cleaning rounds.
- **What settled it.** The dollar figure failed a range test for a per pupil amount (below 1,000 or above 50,000). The reason for the blank counts is not recorded.
- **Rounds and evidence.** R02, R04, R08. Rules US-R16. Changes MA-H108, MA-H109, MA-H137.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2024 | 0 | none | R02 blank |
| `n_weight_categories` | 2025 | 1 | none | R04 blank |
| `sped_perpupil_amount` | 2025 | 206884 | none | R08 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2019 | 3.75 | R14 blank | R21 3.75 |
| `census_pct` | 2020 | 3.75 | R14 blank → R21 3.75 | R25 3.79 |
| `formula_type` | 2021-2024 | Hybrid | R04 High-cost reimbursement → R19 Hybrid | R20 Census-based |
| `high_cost_rate_pct` | 2018 | 75 | R04 74.48 | R20 75 |

## Other changes

16 of the 145 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 8, `weight_unit` 8. `value_history.csv` lists them.

## Still open

- The department's rate table and its claims file give thresholds for 2019 that differ by one dollar.
- The paid rate for 2001 and the second reimbursement share for 1995 to 2003 have no document.
- The second reimbursement share from 2022 is blank because the program chosen for it pays a fixed sum. That choice is an inference.
- Threshold and rate years follow the year of the services and not the year of payment. This is an exception to the general rule.

## First correction after v1.0.0

The earlier rows followed the 1993 law. That law capped the preschool count at twice the number of pupils with approved plans. The fiscal 2015 and 2016 acts count pupils enrolled in preschool programs. The next three acts carry the fiscal 2016 definition. We changed the count for these five years. Chapter 132 of the Acts of 2019 and the fiscal 2021 department guide support the same count for fiscal 2021.

The seven models disagreed about fiscal 2020. The evidence for fiscal 2022 to 2025 points to total enrollment. The vote for these years does not count, because two of the models missed a check question with a known answer. The preschool count stays open for all five years. The differences from fiscal 2021 do not show a change of law.
