# Missouri: how the values were settled

Missouri paid for special education by approved classes and staff until 1998. From 1999 it paid for staff and also paid on the count of all pupils. From 2007 a weighted attendance formula added 0.75 for each special education pupil above a threshold, and a state fund repaid high costs. Our first reading began the weighted formula in 2006 and carried one base amount of $6,375 across the years. Later rounds moved the start to 2007, entered the yearly targets, changed the label of 1999 to 2006 and filled the high-cost terms.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MO-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state paid a fixed rate for each approved class of children and for professional staff and teacher aides. It also repaid approved cost of some programs. | `formula_type` Categorical; `weight_unit` na | MO-0001, MO-0002, MO-0003, MO-0004, MO-0005 | US-R02 |
| 1998 | The state still used the old staff method. It shared about 95 percent of the funds by a weighting of the staff hired. A 1997 law had passed but its new pupil part did not yet pay. | `formula_type` Categorical; `weight_unit` na | MO-0006, MO-0007, MO-0008 | MO-R03 |
| 1999-2006 | The state paid for approved staff and also paid an amount on the count of all pupils of a district. A district received at least as much as the year before. A small fund for extraordinary costs shows payment in 2000, 2003 and 2006, and a High Need Fund began in 2006. | `formula_type` Hybrid; `cost_threshold_multiplier` 5 and 3, blank in other years; `secondary_rate_pct` 100, blank in other years; `high_cost_rate_pct` 100, blank in other years; `weight_unit` na | MO-0011, MO-0013, MO-0015, MO-0016, MO-0018, MO-0019, MO-0020, MO-0021, MO-0023 | MO-R02, MO-R04, MO-R05, US-R02 |
| 2007-2025 | The weighted attendance formula added 0.75 for each special education pupil above the special education threshold, multiplied into a state adequacy target. The High Need Fund repaid costs above three times district spending per pupil. | `formula_type` Formula; `max_weight_value` 0.75; `min_weight_value` 0.75; `n_weight_categories` 1; `primary_weight_value` 0.75; `base_perpupil_amount` 9 values from 6117 to 6760; `cost_threshold_multiplier` 3; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `realized_rate_pct` 100, blank in other years; `weight_unit` multiplier; `weight_basis` additional | MO-0039, MO-0023, MO-0027, MO-0042, MO-0064, MO-0074, MO-0120, MO-0162, MO-0153, MO-0041 | MO-R01, MO-R06, US-R07 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 2006-2019, 2025

- **What was wrong or missing.** One base of 6375 stood in every year from 2006. The department prints a different state target for 2007 to 2012, 2014 to 2019 and 2025. For 2006 and 2013 the old value was removed because no source was found, and a target of 6716 was stored for 2013 later. The release prints 6375 for 2020 to 2024.
- **How we found it.** A research pass on the Missouri items left open by an earlier audit.
- **What settled it.** The department's table of the adequacy target by fiscal year.
- **Rounds and evidence.** R16. Passages MO-0027, MO-0042, MO-0049, MO-0055, MO-0064, MO-0068, MO-0074, MO-0082, MO-0090, MO-0095, MO-0106, MO-0112, MO-0120, MO-0162. Rules MO-R01. Changes MO-H025, MO-H026, MO-H027, MO-H028, MO-H029, MO-H030, MO-H031, MO-H032 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2006 | 6375 | none | R16 blank |
| `base_perpupil_amount` | 2007-2012, 2014-2019, 2025 | 6375 | none | R16 8 values from 6117 to 6760 |
| `base_perpupil_amount` | 2013 | 6375 | R16 blank → R18 6423 | R20 6716 |

### 2. Definition, `base_perpupil_amount`, fiscal 2013

- **What was wrong or missing.** The department prints two figures for 2013. One is 6423, a phased target, and one is 6716 in its history table. We first left the cell blank, then stored 6423 and then stored 6716. The later choice rests on a rule about which official table governs.
- **How we found it.** A second audit filled the blank. Two readers then read the printed history table.
- **What settled it.** The history table of the state adequacy target, keyed to each fiscal year, governs.
- **Rounds and evidence.** R18, R20. Passages MO-0074. Rules MO-R01. Changes MO-H034, MO-H035.
- **What the change log holds.** A standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2013 | 6375 | R16 blank → R18 6423 | R20 6716 |

### 3. Wrong year, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_unit`, fiscal 2006

- **What was wrong or missing.** The law that began the weighted formula applies first in fiscal 2007. We had carried it back to 2006.
- **How we found it.** A research pass on the Missouri items left open by an earlier audit.
- **What settled it.** Senate Bill 287 of 2005 starts the weighted formula in fiscal 2007. The year 2006 stays under the earlier system.
- **Rounds and evidence.** R16. Passages MO-0039. Rules US-R18. Changes MO-H044, MO-H055, MO-H056, MO-H057, MO-H058, MO-H065.
- **What the change log holds.** A standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2006 | Formula | R16 Categorical | R23 Hybrid |
| `max_weight_value` | 2006 | 0.75 | none | R16 blank |
| `min_weight_value` | 2006 | 0.75 | none | R16 blank |
| `n_weight_categories` | 2006 | 1 | none | R16 blank |
| `primary_weight_value` | 2006 | 0.75 | none | R16 blank |
| `weight_unit` | 2006 | blank | R03 multiplier → R16 na_categorical | R20 na |

### 4. Wrong column, `enrollment_cap_pct`, fiscal 2006-2014, 2018-2020

- **What was wrong or missing.** The figure 13.2 is the share of special education pupils above which the weight applies. It does not cap funded enrollment.
- **How we found it.** An audit of stored values.
- **What settled it.** The statute adds the weight only for the pupil count that exceeds the threshold.
- **Rounds and evidence.** R14. Passages MO-0039. Rules US-R15, US-R16. Changes MO-H043.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2006-2014, 2018-2020 | 13.2 | none | R14 blank |

### 5. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The record marks the figure as having no source. It equals 0.75 times the old base of 6375.
- **How we found it.** Not recorded
- **What settled it.** No document prints it as a special education amount.
- **Rounds and evidence.** R16. Changes MO-H061.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 4781.25 | none | R16 blank |

### 6. Wrong program, `formula_type`, fiscal 1999-2006

- **What was wrong or missing.** The label treated the whole aid as staff aid. A part of it paid on the count of all pupils of a district.
- **How we found it.** A later pass over the funding programs of the state.
- **What settled it.** The department's 1999 funding page says the new part rests on total student population. The statute's eligible pupils are the average daily attendance of all pupils. Staff aid and pupil aid together make the year Hybrid.
- **Rounds and evidence.** R23. Passages MO-0013, MO-0016, MO-0018, MO-0020. Rules MO-R05, US-R02. Changes MO-H045, MO-H046, MO-H047.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999-2005 | Categorical | none | R23 Hybrid |
| `formula_type` | 2006 | Formula | R16 Categorical | R23 Hybrid |

### 7. Missing value, `cost_threshold_multiplier`, `high_cost_rate_pct`, fiscal 2007-2025

- **What was wrong or missing.** The terms of the High Need Fund were not stored.
- **How we found it.** A search of the saved records for high-cost terms.
- **What settled it.** The statute repays the cost of high-need pupils that exceeds three times current spending per pupil.
- **Rounds and evidence.** R21. Passages MO-0023, MO-0153. Rules US-R13, US-R55, US-R12. Changes MO-H036, MO-H037, MO-H038, MO-H039, MO-H040, MO-H048, MO-H049, MO-H050 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 10 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2007-2025 | blank | none | R21 3 |
| `high_cost_rate_pct` | 2007-2025 | blank | none | R21 100 |

### 8. Missing value, `cost_threshold_multiplier`, `high_cost_rate_pct`, fiscal 2003, 2006

- **What was wrong or missing.** The data had shown no state high-cost program before 2007. The Extraordinary Cost Fund paid in 2003 and the High Need Fund began in 2006.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** The department's 2003 payment list for costs above five times spending per pupil, and the 2005 statute for 2006.
- **Rounds and evidence.** R24. Passages MO-0019, MO-0021, MO-0023. Rules MO-R02, MO-R04. Changes MO-H041, MO-H042, MO-H053, MO-H054.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2003, 2006 | blank | none | R24 5 and 3 |
| `high_cost_rate_pct` | 2003, 2006 | blank | none | R24 100 |

### 9. Missing value, `secondary_rate_pct`, fiscal 2006-2025

- **What was wrong or missing.** The share of the High Need Fund was not stored in the second rate column.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** A coding rule names the High Need Fund as the program this column holds. The statute repays the cost above the threshold.
- **Rounds and evidence.** R24. Passages MO-0023, MO-0153. Rules MO-R06, US-R62. Changes MO-H060.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 2006-2025 | blank | none | R24 100 |

### 10. Missing value, `realized_rate_pct`, fiscal 2008

- **What was wrong or missing.** The paid share of the High Need Fund for this year was not stored.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** The department's payment list for fiscal 2008. It shows the total paid equal to the state and federal parts of the claim together.
- **Rounds and evidence.** R23. Passages MO-0041. Rules US-R60, US-R67, US-R71. Changes MO-H059.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2008 | blank | none | R23 100 |

## Other changes

28 of the 66 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 24, `weight_unit` 3, `weight_basis` 1. `value_history.csv` lists them.

## Still open

- The department's budget request and a fiscal note give higher targets for 2015 and 2016 than the 6580 stored. We follow the history table and have not reconciled them.
- The high-cost columns for 2000 hold no value, although the Extraordinary Cost Fund shows payment that year. The saved records do not say where aided costs started.
- The paid share of the high-cost program is blank for 2000, 2003, 2006, 2007 and 2009 to 2025. The 2003 and 2006 prints cover only part of the payments.
- The paid share of 100 for 2008 comes from a list that splits the money into about 90 percent state and 10 percent federal.
- Whether the Extraordinary Cost Fund was funded in 1999, 2001, 2002, 2004 and 2005 is not shown by the saved records.
- The labels for 1995 to 1998 rest on text that does not name those years.
