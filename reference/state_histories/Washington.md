# Washington: how the values were settled

Washington allocated staff units by category of disability in 1995. From 1996 it paid an extra multiple of the basic education amount for each special education pupil, up to a funded share of enrollment, with a safety net fund for high costs. Our first reading put the funded share in the reimbursement rate column and carried the 2025 multiplier figures back over earlier years. Early passes and a September 2026 review corrected both, and later rounds set one rule for which multiplier is stored and filled the safety net thresholds.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `WA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state distributed money by a schedule of staff units for each 1,000 identified pupils in 14 categories of disability. | `formula_type` Formula; `n_weight_categories` 13; `weight_unit` na | WA-0004, WA-0159 | WA-R01, US-R05, US-R45 |
| 1996-2017 | Each district got its basic education amount per pupil times 0.9309 for its special education pupils, up to 12.7 percent of enrollment. The youngest children had a separate multiplier of 1.15, first for ages birth through two and later through preschool age. A safety net fund helped with high costs, from 2006 above a stated multiple of average spending. | `formula_type` Formula; `max_weight_value` 0.9309; `min_weight_value` 0.9309; `n_weight_categories` 1; `primary_weight_value` 0.9309; `high_cost_threshold` 10 values from 14902 to 28436, blank in other years; `enrollment_cap_pct` 12.7; `cost_threshold_multiplier` 2.1 and 2.7, blank in other years; `weight_unit` multiplier; `weight_basis` additional | WA-0009, WA-0011, WA-0021, WA-0033, WA-0044, WA-0047, WA-0057, WA-0063, WA-0096, WA-0099 | US-R07, US-R45 |
| 2018-2020 | The multiplier rose by year and the funded share was 13.5 percent. The safety net threshold multiple fell from 2.7 to 2.3 in 2020. | `formula_type` Formula; `max_weight_value` 3 values from 0.9309 to 0.995; `min_weight_value` 3 values from 0.9309 to 0.995; `n_weight_categories` 1; `primary_weight_value` 3 values from 0.9309 to 0.995; `high_cost_threshold` 3 values from 29707 to 31761; `enrollment_cap_pct` 13.5; `cost_threshold_multiplier` 2.7 and 2.3; `weight_unit` multiplier; `weight_basis` additional | WA-0113, WA-0096, WA-0119, WA-0126, WA-0122 | US-R33, US-R45 |
| 2021-2025 | The law set two multipliers for school-age pupils by time spent in general education. The funded share was 13.5 percent through 2023, then 15 and 16 percent. | `formula_type` Formula; `max_weight_value` 1.0075 and 1.12; `min_weight_value` 0.995 and 1.06; `n_weight_categories` 2; `primary_weight_value` 1.0075 and 1.12; `high_cost_threshold` 3 values from 34457 to 37599, blank in other years; `enrollment_cap_pct` 3 values from 13.5 to 16; `cost_threshold_multiplier` 2.3 and 2.2; `weight_unit` multiplier; `weight_basis` additional | WA-0132, WA-0133, WA-0148, WA-0154, WA-0153, WA-0156 | WA-R02, US-R13 |

## What changed and why

### 1. Wrong column, `reimbursement_rate_pct`, `high_cost_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The figure was a limit on funded enrollment. Washington did not repay a percentage of cost.
- **How we found it.** An audit of stored values.
- **What settled it.** The law limits the share of enrollment that is funded. That figure belongs in the enrollment cap column.
- **Rounds and evidence.** R14. Passages WA-0113. Rules US-R16, US-R15. Changes WA-H087, WA-H029.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2021-2024 | 13.5 | none | R14 blank |
| `reimbursement_rate_pct` | 1995-2025 | 13.5 | none | R14 blank |

### 2. Missing value, `enrollment_cap_pct`, fiscal 1996-2020

- **What was wrong or missing.** The limit on funded enrollment was not in its own column.
- **How we found it.** An audit of stored values and two later passes through the budget acts.
- **What settled it.** The budget acts print the limit in their definition of the enrollment percent.
- **Rounds and evidence.** R14, R15, R20. Passages WA-0007, WA-0011, WA-0057, WA-0113. Rules US-R15. Changes WA-H021, WA-H022, WA-H025, WA-H026.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 1996-1998 | blank | none | R20 12.7 |
| `enrollment_cap_pct` | 1999-2012 | blank | none | R15 12.7 |
| `enrollment_cap_pct` | 2013-2020 | blank | none | R14 12.7 and 13.5 |

### 3. Wrong year, `enrollment_cap_pct`, fiscal 2024-2025

- **What was wrong or missing.** The limit of earlier years still stood in these two years.
- **How we found it.** A repair list drawn up in September 2026.
- **What settled it.** The 2023 and 2024 acts raised the limit. For 2024 we hold the 15 named in the budget act although a later general statute prints 16.
- **Rounds and evidence.** R14. Passages WA-0153. Rules WA-R02. Changes WA-H023, WA-H024.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2024-2025 | 13.5 | none | R14 15 and 16 |

### 4. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** 1.0975 was a budget phase-in figure and not the figure in the statute. The second multiplier was missing.
- **How we found it.** A check of the 2025 quotations against primary sources.
- **What settled it.** The statute sets 1.12 and 1.06 from the 2023-24 school year.
- **Rounds and evidence.** R04. Passages WA-0148, WA-0154. Changes WA-H061, WA-H081.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2025 | 1.0975 | none | R04 1.06 |
| `primary_weight_value` | 2025 | 1.0975 | none | R04 1.12 |

### 5. Wrong year, `min_weight_value`, `primary_weight_value`, fiscal 2018-2024

- **What was wrong or missing.** One later figure stood across seven years. The law sets a different multiplier in different years.
- **How we found it.** An early cleaning pass and a September 2026 repair list. The reason for the early pass is not recorded.
- **What settled it.** The session laws of 2010, 2018, 2019, 2020 and 2023 print the multiplier for each year.
- **Rounds and evidence.** R02, R14. Passages WA-0096, WA-0119, WA-0126, WA-0132, WA-0133, WA-0148. Changes WA-H060, WA-H062, WA-H063, WA-H064, WA-H065, WA-H080, WA-H082, WA-H083 and 2 more.
- **What the change log holds.** Nothing for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2018-2020, 2024 | 1.0975 | none | R14 4 values from 0.9309 to 1.06 |
| `min_weight_value` | 2021-2023 | 1.0975 | none | R02 0.995 |
| `primary_weight_value` | 2018-2020, 2024 | 1.0975 | none | R14 4 values from 0.9309 to 1.12 |
| `primary_weight_value` | 2021-2023 | 1.0975 | none | R02 1.0075 |

### 6. Wrong year, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_unit`, fiscal 1995

- **What was wrong or missing.** The year held a multiplier of 0.9309. In 1995 the state used a schedule of staff units by category. The records do not say when the law first set the multiplier.
- **How we found it.** A later audit of the whole data set.
- **What settled it.** The budget act names the worksheet of staff units as the allocation model. Staff units per 1,000 pupils are not a weight. The preschool row is a separate program, so 13 categories count.
- **Rounds and evidence.** R20, R21. Passages WA-0004, WA-0159. Rules WA-R01, US-R06, US-R45. Changes WA-H048, WA-H066, WA-H069, WA-H073, WA-H086, WA-H090.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995 | 0.9309 | none | R20 blank |
| `min_weight_value` | 1995 | 0.9309 | none | R20 blank |
| `n_weight_categories` | 1995 | 1 | R20 14 | R21 13 |
| `primary_weight_value` | 1995 | 0.9309 | none | R20 blank |
| `weight_unit` | 1995 | blank | R03 multiplier | R20 na |

### 7. Definition, `max_weight_value`, fiscal 2008-2025

- **What was wrong or missing.** The 1.15 and 1.2 multipliers apply to children below school age. Some of our readings counted them as the highest weight. A later rule treats them as a separate program.
- **How we found it.** A repair list, a later audit and then a fixed definition of the schedule.
- **What settled it.** Entries for pupils below school age are a separate program. They do not count and set no highest weight.
- **Rounds and evidence.** R14, R20, R21. Passages WA-0009, WA-0096, WA-0119, WA-0126, WA-0132, WA-0148. Rules US-R45, US-R44, US-R05, US-R06. Changes WA-H046, WA-H047, WA-H049, WA-H050, WA-H051, WA-H052, WA-H053, WA-H054 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 9 changes, a reference to a working file for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2008-2013 | 0.9309 | R20 1.15 | R21 0.9309 |
| `max_weight_value` | 2014-2023 | 0.9309 and 1.2 | R14 1.15 | R21 4 values from 0.9309 to 1.0075 |
| `max_weight_value` | 2024-2025 | 1.2 | none | R21 1.12 |

### 8. Definition, `n_weight_categories`, fiscal 2008-2025

- **What was wrong or missing.** In most years the count first stood at 0 or 1. It was raised to include the preschool entry and then lowered when that entry became a separate program.
- **How we found it.** An early cleaning pass, a later audit and then a fixed definition of the schedule. The reason for the early pass is not recorded.
- **What settled it.** Only school-age entries of the main program count.
- **Rounds and evidence.** R02, R20, R21. Passages WA-0096, WA-0132, WA-0133. Rules US-R05, US-R45. Changes WA-H067, WA-H068, WA-H070, WA-H071, WA-H072, WA-H074, WA-H075, WA-H076 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a reference to a working file for 3 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2008-2017 | 1 | R20 2 | R21 1 |
| `n_weight_categories` | 2018-2020 | 0 | R02 blank → R20 2 | R21 1 |
| `n_weight_categories` | 2021-2024 | 0 | R02 1 → R20 3 | R21 2 |
| `n_weight_categories` | 2025 | 3 | none | R21 2 |

### 9. Definition, `formula_type`, fiscal 1995-2017

- **What was wrong or missing.** No error. Two class names were merged for all states.
- **How we found it.** A coding convention applied to every state.
- **What settled it.** State aid computed from weights and pupil counts is coded Formula.
- **Rounds and evidence.** R20. Rules US-R01. Changes WA-H027, WA-H028.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2017 | Weighted | none | R20 Formula |

### 10. Missing value, `cost_threshold_multiplier`, fiscal 2006-2010, 2013-2025

- **What was wrong or missing.** The multiple of average spending that opens the safety net was not stored.
- **How we found it.** Several searches of agency bulletins, reports and statutes.
- **What settled it.** The application bulletins print 2.1, the state safety net study prints 2.7, and the statutes of 2019 and 2023 print 2.3 and 2.2.
- **Rounds and evidence.** R20, R21, R22, R23. Passages WA-0063, WA-0099, WA-0122, WA-0156. Rules US-R13, US-R55. Changes WA-H015, WA-H016, WA-H017, WA-H018, WA-H019, WA-H020.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2006-2010, 2013 | blank | none | R22 2.1 and 2.7 |
| `cost_threshold_multiplier` | 2014-2016 | blank | none | R23 2.7 |
| `cost_threshold_multiplier` | 2017-2019 | blank | none | R21 2.7 |
| `cost_threshold_multiplier` | 2020-2025 | blank | none | R20 2.3 and 2.2 |

### 11. Missing value, `high_cost_threshold`, fiscal 2006-2007, 2010-2023

- **What was wrong or missing.** The dollar threshold of the safety net was not stored.
- **How we found it.** Two later searches of agency bulletins and a legislative performance audit.
- **What settled it.** The application bulletins and the audit table print the amount for each school year.
- **Rounds and evidence.** R21, R22. Passages WA-0063, WA-0064, WA-0081, WA-0082, WA-0112, WA-0114. Rules US-R13, US-R33. Changes WA-H030, WA-H031, WA-H032, WA-H033, WA-H034, WA-H035, WA-H036, WA-H037 and 8 more.
- **What the change log holds.** A reason in words or a quotation for 9 changes and a standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2006-2007, 2010-2016 | blank | none | R22 9 values from 14902 to 27613 |
| `high_cost_threshold` | 2017-2023 | blank | none | R21 7 values from 28436 to 37599 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2008-2013 | 0.9309 | R20 1.15 | R21 0.9309 |
| `max_weight_value` | 2014-2017 | 0.9309 | R14 1.15 | R21 0.9309 |
| `n_weight_categories` | 2008-2017 | 1 | R20 2 | R21 1 |

## Other changes

16 of the 90 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 14, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The threshold multiple for 2011 and 2012 is blank because no document for it was found.
- The safety net share and the paid rate are blank. The approval and funding totals in the records do not show a final payment rate.
- For 2024 the budget act names a limit of 15 percent and a general statute prints 16 percent. We hold 15 and mark it as inferred.
- For 2024 and 2025 the law prints a multiple of 2 for districts under 1,000 pupils and 2.2 for larger ones. The release holds 2.2.
- No statewide base amount is stored, and whether a given district was above the enrollment limit decides its payment.
