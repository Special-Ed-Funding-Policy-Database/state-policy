# Maine: how the values were settled

Maine reimbursed approved special education costs through 2005 and then paid through Essential Programs and Services, with a pupil weight, a lower weight above a 15 percent share, a minimum state share and high cost funds. Our first reading held the low weight of 0.38 as the weight and a state share of 100 percent. Reviews of the statute raised the 2025 weight first, then moved the other years to the main weight and to yearly department values. They also entered the transition percentages of the state share and corrected the high cost terms.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `ME-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2005 | The state paid approved special education costs through its school finance formula. Costs above a required local share of the whole program were funded in full. It also paid the approved costs of state wards and state agency clients in full. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `secondary_rate_pct` 100; `weight_unit` na | ME-0001, ME-0002, ME-0015 | ME-R03, ME-R07 |
| 2006-2008 | Essential Programs and Services began. Each identified pupil up to 15 percent of enrollment carried an added weight. Pupils above that share carried 0.38. A minimum state share of 84 percent of the special education allocation was guaranteed. High cost placements in district earned added funds. | `formula_type` Formula; `max_weight_value` 3 values from 1.259 to 1.375; `min_weight_value` 3 values from 1.259 to 1.375; `n_weight_categories` 1; `primary_weight_value` 3 values from 1.259 to 1.375; `reimbursement_rate_pct` 84; `enrollment_cap_pct` 15; `cost_threshold_multiplier` 3; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` multiplier; `weight_basis` additional | ME-0025, ME-0028, ME-0033, ME-0038, ME-0041, ME-0034 | ME-R01, ME-R02, ME-R06 |
| 2009-2018 | The same formula continued. The weight was set for each year by the department within a statutory range of 1.20 to 1.40. The minimum state share fell to 45 percent in 2009 and lay between 30 and 40 percent afterward. | `formula_type` Formula; `max_weight_value` 7 values from 1.25 to 1.315; `min_weight_value` 7 values from 1.25 to 1.315; `n_weight_categories` 1; `primary_weight_value` 7 values from 1.25 to 1.315; `high_cost_threshold` 3 values from 20691 to 22656, blank in other years; `reimbursement_rate_pct` 5 values from 30 to 45; `enrollment_cap_pct` 15; `cost_threshold_multiplier` 3; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` multiplier; `weight_basis` additional | ME-0025, ME-0048, ME-0052, ME-0060, ME-0061, ME-0046 | ME-R01, ME-R04 |
| 2019-2025 | The law fixed the weight at 1.50 up to the 15 percent share and 0.38 above it. The minimum state share rose from 40 percent to 50 percent. High cost in district amounts were carried forward from earlier allocations. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `high_cost_threshold` 34481.03, blank in other years; `reimbursement_rate_pct` 3 values from 40 to 50; `enrollment_cap_pct` 15; `cost_threshold_multiplier` 3; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` multiplier; `weight_basis` additional | ME-0085, ME-0089, ME-0090, ME-0096, ME-0109 | ME-R01, ME-R05, ME-R06 |

## What changed and why

### 1. Wrong number, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** The stored weight was the floor of an old range that the 2017 law had replaced.
- **How we found it.** A review of the statute text for 2025.
- **What settled it.** The 2017 law fixes the weight at 1.50 up to 15 percent of enrollment and adds 0.38 above it.
- **Rounds and evidence.** R02, R04. Passages ME-0085, ME-0111. Rules ME-R01. Changes ME-H052, ME-H053, ME-H067, ME-H083, ME-H087.
- **What the change log holds.** Nothing for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 1.2 | R02 1.4 | R04 1.5 |
| `min_weight_value` | 2025 | 1.2 | R04 0.38 | R21 1.5 |
| `n_weight_categories` | 2025 | 1 | R04 2 | R20 1 |
| `primary_weight_value` | 2025 | 1.2 | none | R04 1.5 |

### 2. Wrong column, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 2005-2024

- **What was wrong or missing.** The weight for pupils above the 15 percent share stood as the only weight. The year 2005 held it although the formula began in 2006.
- **How we found it.** A later check of the values against dated captures of the statute.
- **What settled it.** The statute gives a range of 1.20 to 1.40 for pupils up to the share and 0.38 above it, beginning in fiscal 2006. From fiscal 2019 the law gives 1.50 for pupils up to the share.
- **Rounds and evidence.** R02, R14. Passages ME-0025. Changes ME-H054, ME-H055, ME-H056, ME-H068, ME-H081, ME-H082, ME-H084, ME-H085 and 3 more.
- **What the change log holds.** Nothing for 11 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2005 | 0.38 | none | R14 blank |
| `max_weight_value` | 2006-2011, 2013-2018 | 0.38 | R14 1.4 | R20 9 values from 1.25 to 1.375 |
| `max_weight_value` | 2012 | 0.38 | R14 1.4 → R20 1.278 | R21 1.28 |
| `max_weight_value` | 2019-2024 | 0.38 | none | R14 1.5 |
| `min_weight_value` | 2005 | 0.38 | none | R14 blank |
| `n_weight_categories` | 2005 | 0 | none | R02 blank |
| `n_weight_categories` | 2006-2014, 2018-2020 | 0 | R02 blank → R14 2 | R20 1 |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R14 2 | R20 1 |
| `n_weight_categories` | 2021-2024 | 1 | R14 2 | R20 1 |
| `primary_weight_value` | 2005 | 0.38 | none | R14 blank |
| `primary_weight_value` | 2006-2007, 2009-2010, 2013-2017 | 0.38 | R14 1.2 | R20 8 values from 1.25 to 1.375 |
| `primary_weight_value` | 2008, 2011 | 0.38 | R14 1.2 | R15 1.259 and 1.27 |
| `primary_weight_value` | 2012 | 0.38 | R14 1.2 → R20 1.278 | R21 1.28 |
| `primary_weight_value` | 2018 | 0.38 | R14 1.2 → R15 1.27 | R20 1.277 |
| `primary_weight_value` | 2019-2024 | 0.38 | none | R14 1.5 |

### 3. Wrong number, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 2006-2018

- **What was wrong or missing.** A range and a second tier stood in place of the single weight that applied each year.
- **How we found it.** Later rounds read the department's yearly allocation sheets and presentations.
- **What settled it.** The department prints the weight used in each year.
- **Rounds and evidence.** R15, R20. Passages ME-0033, ME-0038, ME-0041, ME-0047, ME-0051, ME-0061, ME-0065, ME-0070, ME-0073. Changes ME-H057, ME-H058, ME-H059, ME-H060, ME-H061, ME-H062, ME-H063, ME-H064 and 22 more.
- **What the change log holds.** A reference to a working file for 28 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2006-2011, 2013-2018 | 0.38 | R14 1.4 | R20 9 values from 1.25 to 1.375 |
| `max_weight_value` | 2012 | 0.38 | R14 1.4 → R20 1.278 | R21 1.28 |
| `min_weight_value` | 2006-2011, 2013-2018 | 0.38 | none | R20 9 values from 1.25 to 1.375 |
| `min_weight_value` | 2012 | 0.38 | R20 1.278 | R21 1.28 |
| `primary_weight_value` | 2006-2007, 2009-2010, 2013-2017 | 0.38 | R14 1.2 | R20 8 values from 1.25 to 1.375 |
| `primary_weight_value` | 2008, 2011 | 0.38 | R14 1.2 | R15 1.259 and 1.27 |
| `primary_weight_value` | 2012 | 0.38 | R14 1.2 → R20 1.278 | R21 1.28 |
| `primary_weight_value` | 2018 | 0.38 | R14 1.2 → R15 1.27 | R20 1.277 |

### 4. Definition, `min_weight_value`, `n_weight_categories`, fiscal 2006-2025

- **What was wrong or missing.** The extra amount for pupils above the share was counted as a second category of pupil. The years before and after 2019 also treated it differently.
- **How we found it.** A later review of the counting rule.
- **What settled it.** The 0.38 weight is a district adjustment for high prevalence and not a category of pupil.
- **Rounds and evidence.** R20, R21. Passages ME-0085. Rules ME-R01, US-R05. Changes ME-H079, ME-H080, ME-H086.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2019-2024 | 0.38 | none | R21 1.5 |
| `min_weight_value` | 2025 | 1.2 | R04 0.38 | R21 1.5 |
| `n_weight_categories` | 2006-2014, 2018-2020 | 0 | R02 blank → R14 2 | R20 1 |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R14 2 | R20 1 |
| `n_weight_categories` | 2021-2024 | 1 | R14 2 | R20 1 |
| `n_weight_categories` | 2025 | 1 | R04 2 | R20 1 |

### 5. Definition, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 2012

- **What was wrong or missing.** The sheet that prints 1.278 names no year. This was a choice between two printed values that differ by rounding.
- **How we found it.** A later review of the year evidence.
- **What settled it.** The department's description of steps for 2011-12 states 1.28.
- **Rounds and evidence.** R21. Passages ME-0060. Rules ME-R04. Changes ME-H066, ME-H078, ME-H103.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2012 | 0.38 | R14 1.4 → R20 1.278 | R21 1.28 |
| `min_weight_value` | 2012 | 0.38 | R20 1.278 | R21 1.28 |
| `primary_weight_value` | 2012 | 0.38 | R14 1.2 → R20 1.278 | R21 1.28 |

### 6. Wrong column, `enrollment_cap_pct`, fiscal 2006-2025

- **What was wrong or missing.** The figure of 0.5 was a limit on yearly growth and not the cap on funded pupils.
- **How we found it.** A review of the statute subsection.
- **What settled it.** The statute limits the higher weight to 15 percent of resident pupils.
- **Rounds and evidence.** R04, R14. Passages ME-0025, ME-0085. Changes ME-H031, ME-H032, ME-H033.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2006-2020 | blank | none | R14 15 |
| `enrollment_cap_pct` | 2021-2024 | 0.5 | none | R14 15 |
| `enrollment_cap_pct` | 2025 | blank | none | R04 15 |

### 7. Wrong number, `reimbursement_rate_pct`, fiscal 2018-2025

- **What was wrong or missing.** The 100 percent values of 2018 to 2020 and 2025 ignored the transition percentages of the law. For 2021 to 2024 the value 0.5 was 50 percent written as a fraction, so only the unit changed. Fiscal 2020 then held the share of the following year.
- **How we found it.** A review of the statute. A possible one year shift in 2020 was noted and settled later.
- **What settled it.** The statute prints a percentage for each fiscal year.
- **Rounds and evidence.** R04, R05, R20. Passages ME-0078, ME-0089, ME-0090, ME-0096. Changes ME-H114, ME-H115, ME-H116, ME-H117, ME-H124.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2018-2019 | 100 | none | R05 33 and 40 |
| `reimbursement_rate_pct` | 2020 | 100 | R04 50 | R20 45 |
| `reimbursement_rate_pct` | 2021-2025 | 0.5 and 100 | none | R04 50 |

### 8. Wrong number, `reimbursement_rate_pct`, fiscal 2006-2017

- **What was wrong or missing.** The stored share did not follow the transition percentages printed in the law for these years.
- **How we found it.** A later review. The note of the change does not state the reason in words.
- **What settled it.** The statute prints a transition percentage for each fiscal year.
- **Rounds and evidence.** R20. Passages ME-0034, ME-0048, ME-0052, ME-0057, ME-0059. Changes ME-H119, ME-H120, ME-H121, ME-H122, ME-H123.
- **What the change log holds.** A reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2006-2017 | 100 | none | R20 5 values from 30 to 84 |

### 9. Missing value, `reimbursement_rate_pct`, fiscal 2005

- **What was wrong or missing.** The value was removed because no record printed it for that year and was then restored. It was not shown to be wrong.
- **How we found it.** A later search of the saved statute.
- **What settled it.** The old finance law funded approved costs in full above the local share, and we carry that to its last year.
- **Rounds and evidence.** R20, R21. Passages ME-0001. Rules ME-R03. Changes ME-H118, ME-H125.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2005 | 100 | R20 blank | R21 100 |

### 10. Wrong column, `high_cost_rate_pct`, fiscal 2006-2025

- **What was wrong or missing.** The transition percentage of the minimum state share was also placed in the high cost share.
- **How we found it.** A later review. The note of the change does not state the reason in words.
- **What settled it.** The statute pays the whole cost above the threshold.
- **Rounds and evidence.** R04, R20, R21. Passages ME-0028. Rules ME-R05. Changes ME-H039, ME-H040, ME-H041, ME-H042, ME-H043, ME-H044, ME-H045.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2006-2019 | blank | none | R21 100 |
| `high_cost_rate_pct` | 2020 | blank | R04 50 | R20 100 |
| `high_cost_rate_pct` | 2021-2025 | 0.5 and 100 | R04 50 | R20 100 |

### 11. Wrong program, `cost_threshold_multiplier`, `high_cost_threshold`, fiscal 2025

- **What was wrong or missing.** The first entry used the multiple of the branch for private placements outside the district. A later entry rounded the rate before multiplying.
- **How we found it.** Later reviews of the statute and the department's sheet.
- **What settled it.** The general in district branch of the law uses 3 times the statewide special education rate.
- **Rounds and evidence.** R04, R20, R21. Passages ME-0028, ME-0109, ME-0110. Rules ME-R05. Changes ME-H025, ME-H027, ME-H046, ME-H047, ME-H051.
- **What the change log holds.** A reason in words or a quotation for 3 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2025 | blank | R04 4 | R20 3 |
| `high_cost_threshold` | 2025 | blank | R04 45974.7 → R20 34481.04 | R21 34481.03 |

### 12. Missing value, `cost_threshold_multiplier`, fiscal 2006-2024

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of the saved law.
- **What settled it.** The statute names 3 times the statewide special education per pupil rate.
- **Rounds and evidence.** R20, R21. Passages ME-0028. Rules ME-R05. Changes ME-H026, ME-H028, ME-H029, ME-H030.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2006-2019 | blank | none | R21 3 |
| `cost_threshold_multiplier` | 2020-2024 | blank | none | R20 3 |

### 13. Missing value, `high_cost_threshold`, fiscal 2009-2011

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of the department's sheets.
- **What settled it.** Each year's high cost sheet prints the threshold.
- **Rounds and evidence.** R21. Passages ME-0046, ME-0050, ME-0055. Changes ME-H048, ME-H049, ME-H050.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2009-2011 | blank | none | R21 3 values from 20691 to 22656 |

### 14. Unsupported value removed, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The first figure was the special education rate and not the input rate. The second was an average of district rates and not a figure the formula uses.
- **How we found it.** Later reviews of the department's workbook.
- **What settled it.** Each district has its own rate and the law states no statewide amount.
- **Rounds and evidence.** R04, R20, R21. Rules ME-R06, US-R08. Changes ME-H022, ME-H023, ME-H024.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | blank | R04 11493.67 → R20 7662.45 | R21 blank |

### 15. Missing value, `secondary_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The values were empty.
- **How we found it.** Later searches of the statute and department reports.
- **What settled it.** The law pays approved costs for state agency clients in full.
- **Rounds and evidence.** R21, R25. Passages ME-0002, ME-0029, ME-0015. Rules ME-R07. Changes ME-H126, ME-H127, ME-H128, ME-H129, ME-H130.
- **What the change log holds.** A reason in words or a quotation for 5 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-1998, 2000-2003 | blank | none | R25 100 |
| `secondary_rate_pct` | 1999, 2004-2025 | blank | none | R21 100 |

### 16. Wrong program, `realized_rate_pct`, fiscal 1998-2002

- **What was wrong or missing.** The percentages are proration rates of an adjustment for placements outside the district. They do not describe the program the column is meant for.
- **How we found it.** A later reading of the saved records.
- **What settled it.** Our rule that the paid rate column holds only the main program or the high cost program.
- **Rounds and evidence.** R21, R24. Passages ME-0009. Rules US-R60. Changes ME-H104, ME-H105, ME-H106, ME-H107, ME-H108, ME-H109, ME-H110, ME-H111 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1998-2002 | blank | R21 5 values from 26 to 43 | R24 blank |

### 17. Label, `formula_type`, `weight_unit`, fiscal 1995-2005, 2018-2025

- **What was wrong or missing.** The year 2005 and earlier carried the label and unit of a weighted formula. Later years changed label as rules changed.
- **How we found it.** A check of the start date of the new formula and later reviews of the labelling rules.
- **What settled it.** The weighted formula began in fiscal 2006. The weight and the minimum state share are both main parts and added programs are smaller.
- **Rounds and evidence.** R04, R14, R19, R20. Passages ME-0001, ME-0033. Rules ME-R02. Changes ME-H034, ME-H035, ME-H036, ME-H037, ME-H038, ME-H134, ME-H135.
- **What the change log holds.** A standard note on how the value was checked for 1 change, a reference to a working file for 3 changes and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2004 | Reimbursement | none | R19 Cost reimbursement |
| `formula_type` | 2005 | Formula | R14 Reimbursement | R19 Cost reimbursement |
| `formula_type` | 2018-2024 | Cost reimbursement and Hybrid | none | R20 Formula |
| `formula_type` | 2025 | Formula | R04 Hybrid | R20 Formula |
| `weight_unit` | 1995-2004 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2005 | blank | R03 multiplier | R14 na |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R14 2 | R20 1 |
| `n_weight_categories` | 2021-2024 | 1 | R14 2 | R20 1 |
| `n_weight_categories` | 2025 | 1 | R04 2 | R20 1 |
| `reimbursement_rate_pct` | 2005 | 100 | R20 blank | R21 100 |
| `formula_type` | 2025 | Formula | R04 Hybrid | R20 Formula |
| `high_cost_rate_pct` | 2025 | 100 | R04 50 | R20 100 |

## Other changes

24 of the 135 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 21, `weight_basis` 2, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The saved records do not settle which threshold the state used in 2025.
- The full payment of state agency client costs is not verified for 2020-2025.
- The paid rate is not found in any year.
- The high cost sheets for 2021 and 2022 are not saved.
