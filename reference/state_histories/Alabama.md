# Alabama: how the values were settled

Alabama funded special education inside its foundation program by assuming that 5 percent of enrollment needed it, and added a teacher stipend that our release counts in 2025. Our first reading held weights, a base and a per pupil amount that belong to a law starting in fiscal year 2026. Later rounds removed them, entered the assumed share of 5 percent and relabelled the years as census based. The reading ended with a census share of 5 percent, no weights and a hybrid label in 2025.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `AL-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state is read as paying through its foundation program or the flat grant before it, but no saved record prints the kind of funding for this year. | `weight_unit` na |  | US-R26 |
| 1996-2024 | The foundation program assumed that 5 percent of enrollment was in special education with a weight of 2.5 and built that share into the teacher unit divisors. In 2024 the state also paid a stipend for special education teachers, which the release does not store. | `formula_type` Census-based; `census_pct` 5; `weight_unit` na | AL-0005, AL-0009, AL-0014, AL-0018, AL-0020 |  |
| 2025 | The assumed share continued and the state paid a 1,200 dollar stipend for each classroom special education teacher. | `formula_type` Hybrid; `census_pct` 5; `weight_unit` na | AL-0043, AL-0046 | AL-R01 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `sped_perpupil_amount`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The figures had been stored for 1995 to 2025. For 2025 the project log says that they are the terms of a law that applies from fiscal year 2026. For the other years the change rows give no cause. The older foundation program built a weight of 2.5 on 5 percent of enrollment into teacher units.
- **How we found it.** The record shows the removal in steps. A reading of the law's starting date settled 2025, and a later check matched the weights and the base to the new law.
- **What settled it.** The new law says it is carried out from the 2025-26 school year. The program before it built a fixed share of enrollment into teacher units.
- **Rounds and evidence.** R02, R04, R20. Passages AL-0005, AL-0018. Changes AL-H014, AL-H015, AL-H045, AL-H046, AL-H047, AL-H048, AL-H049, AL-H050 and 10 more.
- **What the change log holds.** A reference to a working file for 6 changes and nothing for 12 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 7547 | none | R20 blank |
| `base_perpupil_amount` | 2025 | 7547 | none | R04 blank |
| `max_weight_value` | 1995-2014 | 0.75 | none | R20 blank |
| `max_weight_value` | 2015-2024 | 0.75 | none | R02 blank |
| `max_weight_value` | 2025 | 0.75 | none | R04 blank |
| `min_weight_value` | 1995-2014 | 0.02 | none | R20 blank |
| `min_weight_value` | 2015-2024 | 0.02 | none | R02 blank |
| `min_weight_value` | 2025 | 0.02 | none | R04 blank |
| `n_weight_categories` | 1995-2014 | 3 | none | R20 blank |
| `n_weight_categories` | 2015-2024 | 3 | none | R02 blank |
| `n_weight_categories` | 2025 | 3 | none | R04 blank |
| `primary_weight_value` | 1995-2014 | 0.02 | none | R20 blank |
| `primary_weight_value` | 2015-2024 | 0.02 | none | R02 blank |
| `primary_weight_value` | 2025 | 0.02 | none | R04 blank |
| `sped_perpupil_amount` | 2025 | 15094 | R02 5660 | R04 blank |
| `weight_unit` | 2025 | blank | R03 multiplier → R04 na → R19 divisor | R20 na |

### 2. Missing value, `census_pct`, fiscal 1996-2020

- **What was wrong or missing.** The share of enrollment that the formula assumes to be in special education was absent.
- **How we found it.** A search of saved records, in two steps.
- **What settled it.** The 1995 act and the state rule give 5 percent of enrollment, weighted 2.5, in the teacher unit divisors.
- **Rounds and evidence.** R20, R21. Passages AL-0005, AL-0009, AL-0014, AL-0018, AL-0020. Rules US-R15, US-R50, US-R53. Changes AL-H016, AL-H017, AL-H018, AL-H019, AL-H020, AL-H021, AL-H022, AL-H023 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 13 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 1996, 2014-2016, 2018-2020 | blank | none | R20 5 |
| `census_pct` | 1997-2013, 2017 | blank | none | R21 5 |

### 3. Wrong column, `enrollment_cap_pct`, `high_cost_rate_pct`, fiscal 2021-2024

- **What was wrong or missing.** Our reading is that the 5 is the assumed share of enrollment and not a cap or a share of cost. The change rows do not state the cause.
- **How we found it.** A later reading of the stored values.
- **What settled it.** The assumed share belongs in the census share column.
- **Rounds and evidence.** R20. Passages AL-0020. Changes AL-H031, AL-H039.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2021-2024 | 5 | none | R20 blank |
| `high_cost_rate_pct` | 2021 | 5 | none | R20 blank |

### 4. Unsupported value removed, `high_cost_rate_pct`, fiscal 2022-2024

- **What was wrong or missing.** Our reading is that the 5 was the census share. The 100 was later removed because the column does not apply. The record files that last step as a value error.
- **How we found it.** A sweep of which columns apply in each year.
- **What settled it.** No high cost program sets the values of these years.
- **Rounds and evidence.** R20, R21. Rules US-R23, US-R13. Changes AL-H040, AL-H041, AL-H042.
- **What the change log holds.** A reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2022-2024 | 5 | R20 100 | R21 blank |

### 5. Wrong program, `high_cost_threshold`, fiscal 2025

- **What was wrong or missing.** The first step replaced the figure with the one printed for the year. A later rule removed it. The record files the removal as a change of definition.
- **How we found it.** Two readings of the saved records and then a decision on which program the column covers.
- **What settled it.** The program that prints the amount does not set the high cost columns.
- **Rounds and evidence.** R20, R21. Rules US-R31. Changes AL-H043, AL-H044.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2025 | 42003 | R20 39252 | R21 blank |

### 6. Unsupported value removed, `formula_type`, fiscal 1995

- **What was wrong or missing.** No saved record prints the kind of the main funding for 1995. The record files the change as a change of definition.
- **How we found it.** A search of the saved records.
- **What settled it.** A label needs a record that prints the class of the funded programs.
- **Rounds and evidence.** R19, R21. Rules US-R26. Changes AL-H032, AL-H037.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Formula | R19 Categorical | R21 blank |

### 7. Definition, `formula_type`, fiscal 1996-2017, 2019-2025

- **What was wrong or missing.** The general label did not say that aid rested on an assumed share of enrollment. The change record does not call it an error.
- **How we found it.** A check of each cell against the sources.
- **What settled it.** Teacher units assume 5 percent of enrollment in special education.
- **Rounds and evidence.** R19. Passages AL-0005. Rules US-R02. Changes AL-H033, AL-H034.
- **What the change log holds.** A standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996-2017, 2019-2024 | Formula | none | R19 Census-based |
| `formula_type` | 2025 | Formula | R19 Census-based | R21 Hybrid |

### 8. Not recorded, `formula_type`, fiscal 2018

- **What was wrong or missing.** One step read the year as having no special education term. The next step restored the label of the assumed share. The change record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Our reading. The foundation program carried the same assumed share in 2018.
- **Rounds and evidence.** R19, R20. Passages AL-0020. Rules US-R02. Changes AL-H035, AL-H036.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2018 | Formula | R19 No separate SPED allocation | R20 Census-based |

### 9. Definition, `formula_type`, fiscal 2025

- **What was wrong or missing.** The stipend for each special education teacher had not counted as main funding.
- **How we found it.** A decision on which programs are main funding.
- **What settled it.** A stipend paid for every teacher is an entitlement by count and a second main program.
- **Rounds and evidence.** R21. Passages AL-0046. Rules AL-R01, US-R35. Changes AL-H038.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2025 | Formula | R19 Census-based | R21 Hybrid |

### 10. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The state has no stored weight, so a multiplier unit described nothing. For some years the unit read as a divisor in between.
- **How we found it.** A check of each cell and then a correction from the stored weights.
- **What settled it.** The unit describes the stored minimum and maximum weights, which are blank.
- **Rounds and evidence.** R03, R19, R20. Changes AL-H060, AL-H062, AL-H063, AL-H064, AL-H065, AL-H066.
- **What the change log holds.** A standard note on how the value was checked for 3 changes, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995, 2010-2013, 2022-2024 | blank | R03 multiplier → R19 divisor | R20 na |
| `weight_unit` | 1996-2009, 2014-2021 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2025 | blank | R03 multiplier → R04 na → R19 divisor | R20 na |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 2025 | blank | R03 multiplier → R04 na → R19 divisor | R20 na |

## Other changes

13 of the 66 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 13. `value_history.csv` lists them.

## Still open

- Known error. The 2024 label is Census-based without the teacher stipend that an act of 2023 pays. With it the year would be Hybrid as in 2025.
- Known error. A teacher unit divisor for grades 9 to 12 in 2009 reads 38 in the release and 18 in the law.
- No formula value has a record for 1995.
- The 5 percent share for many years is continued between records, and the 1995 act sets it for fiscal year 1996 and calls for later recommendations.
- Some smaller programs for deaf and blind pupils, preschool and staff training are missing for some years, as release 1.2.10 lists.

## Errors and open questions listed after the release

- `schedule_entries`, AL-S1, pupils per teacher unit in grades 9 to 12, fiscal 2009. In the release: 38. In the law: 18.
- `formula_type`, formula_type, fiscal 2024. In the release: Census-based, without the stipend for special-education teachers. In the law: Act 2023-379 pays the stipend. With it the class would be Hybrid, as in fiscal 2025.
