# Arizona: how the values were settled

Arizona paid through weights on pupil counts times a statutory base level, with a block weight on all pupils for mild disabilities and add-on weights for identified pupils. Our first reading held a base of 4400 and carried one largest weight across most years. It also missed the increases in the mild weight. Later rounds entered the base level and weights of each year, counted ten entries and labelled the system Hybrid. The 1995 values remain unfound.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `AZ-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state paid Basic State Aid through an appropriation to the education department. Our records for the year hold no weights and no base level. | `weight_unit` na | AZ-0001, AZ-0002, AZ-0003 |  |
| 1996 | Basic State Aid added weights to pupil counts. A block weight on all pupils held the mild disability categories. Add-on weights applied to identified pupils, including a very small weight for the mild categories. The weighted count was multiplied by a base level. | `formula_type` Hybrid; `max_weight_value` 4.079; `min_weight_value` 0.003; `n_weight_categories` 10; `primary_weight_value` 0.003; `base_perpupil_amount` 2462.94; `weight_unit` multiplier; `weight_basis` additional | AZ-0009, AZ-0010, AZ-0011 | AZ-R04 |
| 1997-2009 | The statute set a base level and two groups of weights. Group A was a weight on all pupils that covered the mild categories. Group B weights applied to identified pupils. The act raised the base level in most years. | `formula_type` Hybrid; `max_weight_value` 5 values from 4.476 to 7.947; `min_weight_value` 0.003; `n_weight_categories` 10; `primary_weight_value` 0.003; `base_perpupil_amount` 13 values from 2459.64 to 3226.88; `weight_unit` multiplier; `weight_basis` additional | AZ-0024, AZ-0028, AZ-0029, AZ-0030, AZ-0044, AZ-0056, AZ-0063, AZ-0085 | AZ-R01, AZ-R02, AZ-R03 |
| 2010-2021 | The same two groups of weights applied. The largest weight stayed at 7.947 and the smallest at 0.003. | `formula_type` Hybrid; `max_weight_value` 7.947; `min_weight_value` 0.003; `n_weight_categories` 10; `primary_weight_value` 0.003; `base_perpupil_amount` 9 values from 3267.72 to 4305.73; `weight_unit` multiplier; `weight_basis` additional | AZ-0095, AZ-0096, AZ-0106, AZ-0097, AZ-0130 | AZ-R01, AZ-R02 |
| 2022-2025 | The weight for the mild categories rose to 0.093 in 2022 and 0.292 from 2023. A fund for extraordinary special education needs was established for eligible claims. | `formula_type` Hybrid; `max_weight_value` 7.947; `min_weight_value` 0.093 and 0.292; `n_weight_categories` 10; `primary_weight_value` 0.093 and 0.292; `base_perpupil_amount` 4 values from 4390.65 to 5013; `weight_unit` multiplier; `weight_basis` additional | AZ-0133, AZ-0135, AZ-0140, AZ-0134, AZ-0147 | AZ-R05, AZ-R01 |

## What changed and why

### 1. Wrong number, `base_perpupil_amount`, fiscal 1998-2025

- **What was wrong or missing.** A placeholder figure stood in place of the base level.
- **How we found it.** The 2025 figure was fixed first, in May 2026, when an open item was resolved. An August 2026 memo raised the other years, and a check before the change confirmed the values.
- **What settled it.** The appropriations reports, the session laws and the education department updates print each year's base level.
- **Rounds and evidence.** R04, R10, R11. Passages AZ-0024, AZ-0041, AZ-0130, AZ-0139, AZ-0147. Changes AZ-H018, AZ-H019, AZ-H020, AZ-H021, AZ-H023, AZ-H024, AZ-H025, AZ-H026 and 17 more.
- **What the change log holds.** Nothing for 25 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1998-1999, 2002-2008, 2010-2021 | 4400 | none | R11 18 values from 2499.53 to 4305.73 |
| `base_perpupil_amount` | 2000-2001, 2009 | 4400 | R11 3 values from 2559.93 to 3291.42 | R21 3 values from 2578.41 to 3201.89 |
| `base_perpupil_amount` | 2022-2024 | 4400 | none | R10 3 values from 4390.65 to 4914.71 |
| `base_perpupil_amount` | 2025 | 4400 | none | R04 5013 |

### 2. Missing value, `base_perpupil_amount`, fiscal 1995-1997

- **What was wrong or missing.** The placeholder had no source. We blanked it rather than carry a later base backward. The figures for 1996 and 1997 came later.
- **How we found it.** Later searches found the 1996 budget work sheet and the struck words of an amending act.
- **What settled it.** The 1996 work sheet prints $2,462.94. The act prints the 1997 amount in words.
- **Rounds and evidence.** R11, R20, R22. Passages AZ-0011, AZ-0024. Rules AZ-R03. Changes AZ-H022, AZ-H044, AZ-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995 | 4400 | none | R11 blank |
| `base_perpupil_amount` | 1996 | 4400 | R11 blank | R22 2462.94 |
| `base_perpupil_amount` | 1997 | 4400 | R11 blank | R20 2459.64 |

### 3. Wrong number, `base_perpupil_amount`, fiscal 2000-2001, 2009

- **What was wrong or missing.** The record files these three figures as not matching the law.
- **How we found it.** A later review of the scalar values.
- **What settled it.** The 2000 figure comes from a 1999 session law and a department memo. The 2001 and 2009 figures come from legislative budget committee reports. The 2001 figure includes triggered increases and the 2009 figure reflects a mid-year funding reduction.
- **Rounds and evidence.** R21. Passages AZ-0048, AZ-0051, AZ-0055, AZ-0093, AZ-0094. Rules US-R08, US-R10. Changes AZ-H045, AZ-H046, AZ-H047.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2000-2001, 2009 | 4400 | R11 3 values from 2559.93 to 3291.42 | R21 3 values from 2578.41 to 3201.89 |

### 4. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 2015-2018

- **What was wrong or missing.** No source supported 0.040 for the mild categories.
- **How we found it.** An August 2026 review found the 2015 to 2017 figures. How the 2018 figure was found is not recorded.
- **What settled it.** A budget committee report prints 0.003 for 2015 and the later schedule prints it for 2018. 2016 and 2017 rest on continuity.
- **Rounds and evidence.** R02, R10. Passages AZ-0106. Changes AZ-H074, AZ-H076, AZ-H094, AZ-H096.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2015-2017 | 0.04 | none | R10 0.003 |
| `min_weight_value` | 2018 | 0.04 | none | R02 0.003 |
| `primary_weight_value` | 2015-2017 | 0.04 | none | R10 0.003 |
| `primary_weight_value` | 2018 | 0.04 | none | R02 0.003 |

### 5. Wrong year, `min_weight_value`, `primary_weight_value`, fiscal 2022-2025

- **What was wrong or missing.** The stored weights missed the increases of 2022 and 2023. The earlier weight had been carried forward. The record gives no reason for the 0.022.
- **How we found it.** An August 2026 memo identified the missed reforms of 2022 and 2023. How the 2025 figure was found is not recorded.
- **What settled it.** The acts of 2021 and 2022 and the statute print the new weights.
- **Rounds and evidence.** R02, R10. Passages AZ-0135, AZ-0140. Changes AZ-H075, AZ-H077, AZ-H078, AZ-H095, AZ-H097, AZ-H098.
- **What the change log holds.** Nothing for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2022-2024 | 0.003 | none | R10 0.093 and 0.292 |
| `min_weight_value` | 2025 | 0.022 | none | R02 0.292 |
| `primary_weight_value` | 2022-2024 | 0.003 | none | R10 0.093 and 0.292 |
| `primary_weight_value` | 2025 | 0.022 | none | R02 0.292 |

### 6. Wrong year, `max_weight_value`, fiscal 1997-2006

- **What was wrong or missing.** The largest weight of 2007 had been carried back to earlier years.
- **How we found it.** Two model readers read the schedule for each year.
- **What settled it.** The statute of each period prints its own largest weight.
- **Rounds and evidence.** R20. Passages AZ-0030, AZ-0044, AZ-0056, AZ-0063. Rules AZ-R01. Changes AZ-H064, AZ-H065, AZ-H066, AZ-H067, AZ-H068, AZ-H069, AZ-H070, AZ-H071 and 1 more.
- **What the change log holds.** A standard note on how the value was checked for 9 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1997-2006 | 7.947 | none | R20 4 values from 4.476 to 6.531 |

### 7. Unsupported value removed, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_unit`, `formula_type`, fiscal 1995-1996

- **What was wrong or missing.** No saved record for these years printed the values. The 7.947 was the figure of 2007.
- **How we found it.** A search of the saved records for each year.
- **What settled it.** A value that no record prints for the year does not stand.
- **Rounds and evidence.** R20, R21. Passages AZ-0001. Rules US-R26. Changes AZ-H056, AZ-H062, AZ-H063, AZ-H079, AZ-H083, AZ-H099, AZ-H105.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Formula | none | R21 blank |
| `max_weight_value` | 1995 | 7.947 | none | R20 blank |
| `max_weight_value` | 1996 | 7.947 | R20 blank | R23 4.079 |
| `min_weight_value` | 1995 | 0.003 | none | R20 blank |
| `min_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `n_weight_categories` | 1995 | 13 | none | R20 blank |
| `n_weight_categories` | 1996 | 13 | R20 blank | R23 10 |
| `primary_weight_value` | 1995 | 0.003 | none | R20 blank |
| `primary_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `weight_unit` | 1995 | blank | R03 multiplier | R20 na |
| `weight_unit` | 1996 | blank | R03 multiplier → R20 na | R23 multiplier |

### 8. Missing value, `formula_type`, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, `weight_unit`, fiscal 1996

- **What was wrong or missing.** The 1996 schedule was absent after the removal. The label counted only the weights on identified pupils.
- **How we found it.** A handbook for charter schools with the 1996 budget work sheets was saved and read.
- **What settled it.** The work sheets print the block weights on all pupils and the add-on weights for identified pupils.
- **Rounds and evidence.** R23. Passages AZ-0009, AZ-0010. Rules AZ-R04, AZ-R02, AZ-R01. Changes AZ-H061, AZ-H073, AZ-H080, AZ-H093, AZ-H100, AZ-H103, AZ-H106.
- **What the change log holds.** A standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996 | Formula | none | R23 Hybrid |
| `max_weight_value` | 1996 | 7.947 | R20 blank | R23 4.079 |
| `min_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `n_weight_categories` | 1996 | 13 | R20 blank | R23 10 |
| `primary_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `weight_basis` | 1996 | blank | none | R23 additional |
| `weight_unit` | 1996 | blank | R03 multiplier → R20 na | R23 multiplier |

### 9. Definition, `n_weight_categories`, fiscal 1997-2025

- **What was wrong or missing.** A middle reading counted each named category and got 19 or 20. The last rule counts printed school age entries. This was a change of counting rule.
- **How we found it.** The schedules were recounted and a counting rule then replaced that count.
- **What settled it.** A printed entry counts once however many categories it names. Entries for pupils below school age do not count.
- **Rounds and evidence.** R02, R10, R20, R21. Passages AZ-0028, AZ-0095. Rules AZ-R01, US-R28, US-R45. Changes AZ-H081, AZ-H082, AZ-H084, AZ-H085, AZ-H086, AZ-H087, AZ-H088, AZ-H089 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a reference to a working file for 3 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1997-2018, 2021, 2025 | 13 and 11 | R20 19 and 20 | R21 10 |
| `n_weight_categories` | 2019-2020 | 11 | R02 13 → R20 20 | R21 10 |
| `n_weight_categories` | 2022-2024 | 11 | R10 13 → R20 20 | R21 10 |

### 10. Definition, `formula_type`, fiscal 1997-2025

- **What was wrong or missing.** The label counted the weights on identified pupils and left out the block weight for mild programs. Interim rounds relabelled many years Weighted, some only to make labels uniform, and then folded Weighted back into Formula.
- **How we found it.** The statute was read under the rule on main programs.
- **What settled it.** The block weight on all pupils is part of the main program, so the state had two main classes.
- **Rounds and evidence.** R19, R20, R21. Passages AZ-0028, AZ-0029. Rules AZ-R02, US-R34, US-R02. Changes AZ-H051, AZ-H052, AZ-H053, AZ-H054, AZ-H055, AZ-H057, AZ-H058, AZ-H059 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 4 changes, a standard note on how the value was checked for 4 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997-2001, 2007-2009, 2019-2021, 2024 | Formula | none | R21 Hybrid |
| `formula_type` | 2002-2006, 2010-2018, 2022-2023, 2025 | Formula | R19 Weighted → R20 Formula | R21 Hybrid |

### 11. Not recorded, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes AZ-H101.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 96.8 | none | R02 blank |

### 12. Definition, `cost_threshold_multiplier`, fiscal 2022

- **What was wrong or missing.** The multiple of three decided who could claim from the fund. No record shows that it also marked the cost above which the state paid in 2022.
- **How we found it.** A later rule separated the eligibility test from the start of aided costs.
- **What settled it.** The column holds only a multiple that starts aided cost. The record marks this as an inference.
- **Rounds and evidence.** R21, R25. Passages AZ-0133. Rules AZ-R05, US-R55. Changes AZ-H049, AZ-H050.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2022 | blank | R21 3 | R25 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `primary_weight_value` | 1996 | 0.003 | R20 blank | R23 0.003 |
| `formula_type` | 2002-2006, 2010-2018, 2022-2023, 2025 | Formula | R19 Weighted → R20 Formula | R21 Hybrid |
| `weight_unit` | 1996 | blank | R03 multiplier → R20 na | R23 multiplier |

## Other changes

19 of the 106 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 17, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- No saved record prints the 1995 weights, base level or formula label.
- The high cost rate, threshold and paid share of 2022 have no record.
- A side program of 2002 and 2003 that paid on application is stored as a main program.
- Some rate entries for institutions and residential care show damaged digits, and a 2011 kindergarten weight struck out in the act is shown as in force.

## Errors and open questions listed after the release

- `schedule_entries`, AZ-RESIDENTIAL-RATES, fiscal 1995. In the release: damaged digits. In the law: 5,215.69, 6,929.24 and 7,199.67.
- `schedule_entries`, AZ-INSTITUTION-RATES, fiscal 1996. In the release: damaged digits. In the law: 9,924.71, 8,493.84, 8,832.27 and 12,788.94.
- `schedule_entries`, AZ-INSTITUTION-RATES, fiscal 1997. In the release: damaged digits. In the law: 9,979.46, 9,374.76, 11,425.26 and 13,776.86.
- `schedule_entries`, AZ-INSTITUTION-RATES, fiscal 1998. In the release: damaged digits. In the law: 13,222.99, 10,404.24, 11,341.36 and 14,718.45.
- `schedule_entries`, AZ-S1, kindergarten weight 1.352, fiscal 2011. In the release: in force. In the law: struck out in the act.
