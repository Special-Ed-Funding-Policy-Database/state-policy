# Utah: how the values were settled

Utah paid for special education through weighted pupil units added for growth in special education membership, under a percent ceiling on the count, and from 2020 also through an impact aid pool. Our first reading stored the ceiling of 12.18 percent as the pupil weight and carried the 2025 unit value of 4,494 dollars back to 1995. Later rounds moved the ceiling to its own column, entered the weights 1.53, 1.35, 1.15 and 1.00 and put each year's unit value in place. The reading ended with a weight of 1.00 on a unit value of 4,494 dollars in 2025 and no record of the formula for 1995 and 1996.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `UT-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state funded special education through weighted pupil units, but our reading has no record that states the main formula of these years. | `base_perpupil_amount` 1608 and 1672; `weight_unit` na | UT-0001, UT-0005 | UT-R04 |
| 1997-2019 | The state added weighted pupil units for growth in special education membership to the prior year total. Growth was multiplied by 1.53 and the count was limited to 12.18 percent of all pupils. | `formula_type` Formula; `max_weight_value` 1.53; `min_weight_value` 1.53; `n_weight_categories` 1; `primary_weight_value` 1.53; `base_perpupil_amount` 20 values from 1739 to 3395; `enrollment_cap_pct` 12.18; `weight_unit` multiplier; `weight_basis` additional | UT-0014, UT-0017, UT-0058 | UT-R05 |
| 2020-2022 | The add-on units continued, and an impact aid pool was shared by the count of pupils with disabilities. An intensive services fund helped with very high cost pupils in 2020 and 2022. | `formula_type` Hybrid; `max_weight_value` 1.53; `min_weight_value` 1.53; `n_weight_categories` 1; `primary_weight_value` 1.53; `base_perpupil_amount` 3 values from 3532 to 3809; `enrollment_cap_pct` 12.18; `cost_threshold_multiplier` 1, blank in other years; `weight_unit` multiplier; `weight_basis` additional | UT-0105, UT-0058, UT-0155 | UT-R02, UT-R03 |
| 2023-2025 | A 2022 law changed the factor for growth pupils to 1.35, 1.15 and 1.00 in turn and raised the ceilings on the count. The impact aid pool continued. | `formula_type` Hybrid; `max_weight_value` 3 values from 1 to 1.35; `min_weight_value` 3 values from 1 to 1.35; `n_weight_categories` 1; `primary_weight_value` 3 values from 1 to 1.35; `base_perpupil_amount` 3 values from 4038 to 4494; `cost_threshold_multiplier` 1, blank in other years; `weight_unit` multiplier; `weight_basis` additional | UT-0125, UT-0126, UT-0134, UT-0142 | UT-R02, UT-R06, UT-R07 |

## What changed and why

### 1. Wrong column, `enrollment_cap_pct`, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 1995-2025

- **What was wrong or missing.** The figure 12.18 is the percent ceiling on the special education count and not a weight.
- **How we found it.** Not recorded
- **What settled it.** The law multiplies growth in special education membership by a number of add-on units and states the ceiling in percent in a separate clause.
- **Rounds and evidence.** R03, R20. Passages UT-0014, UT-0017, UT-0126, UT-0134, UT-0142. Rules UT-R05. Changes UT-H063, UT-H073, UT-H074, UT-H075, UT-H076, UT-H077, UT-H079, UT-H080 and 9 more.
- **What the change log holds.** A reference to a working file for 16 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 1995-1996, 2023-2024 | blank | R03 12.18 | R20 blank |
| `enrollment_cap_pct` | 1997 | blank | R03 12.18 → R20 blank | R23 12.18 |
| `enrollment_cap_pct` | 1998-2022 | blank | none | R03 12.18 |
| `max_weight_value` | 1995-1996 | 12.18 | none | R20 blank |
| `max_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `max_weight_value` | 1998-2025 | 12.18 | none | R20 4 values from 1 to 1.53 |
| `min_weight_value` | 1995-1996 | 12.18 | none | R20 blank |
| `min_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `min_weight_value` | 1998-2025 | 12.18 | none | R20 4 values from 1 to 1.53 |
| `primary_weight_value` | 1995-1996 | 12.18 | none | R20 blank |
| `primary_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `primary_weight_value` | 1998-2025 | 12.18 | none | R20 4 values from 1 to 1.53 |

### 2. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit described the stored 12.18 as a cap and not as a weight. A first pass renamed it for 1998 to 2022. A later pass set 1995 to 1997 to none and renamed 2023 to 2025.
- **How we found it.** A check of each cell against the sources.
- **What settled it.** The stored weights are multipliers of a unit value.
- **Rounds and evidence.** R03, R19, R20. Passages UT-0017. Changes UT-H100, UT-H101, UT-H102, UT-H103, UT-H104, UT-H105.
- **What the change log holds.** A standard note on how the value was checked for 3 changes, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1996, 2023-2025 | blank | R03 prevalence_cap | R20 na and multiplier |
| `weight_unit` | 1997 | blank | R03 prevalence_cap → R20 na | R23 multiplier |
| `weight_unit` | 1998-2022 | blank | R03 prevalence_cap | R19 multiplier |

### 3. Wrong year, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** The unit value of 2025 had been carried back over all earlier years. For 1996 the record says plainly that the state value was 1,672 and not the 2025 value.
- **How we found it.** A reading of the state table of unit values and of annual acts and worksheets, followed by a final audit for several years.
- **What settled it.** The state table of weighted pupil unit values, annual acts and state board worksheets. For 2012 to 2016 the separate special education add-on unit value governs.
- **Rounds and evidence.** R20. Passages UT-0001, UT-0005, UT-0094, UT-0144. Changes UT-H029, UT-H030, UT-H031, UT-H032, UT-H033, UT-H034, UT-H035, UT-H036 and 22 more.
- **What the change log holds.** A reason in words or a quotation for 26 changes, a standard note on how the value was checked for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 4494 | none | R20 27 values from 1608 to 4280 |

### 4. Unsupported value removed, `enrollment_cap_pct`, fiscal 1995-1997, 2023-2025

- **What was wrong or missing.** For 1997 the value was not wrong. It waited for a record of the year. For the other years the change record gives no reason.
- **How we found it.** A later reading of saved records for 1997.
- **What settled it.** The code as posted in November 1996 limits the count to 12.18 percent.
- **Rounds and evidence.** R20, R23. Passages UT-0014. Rules UT-R04. Changes UT-H064, UT-H065.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 1995-1996, 2023-2024 | blank | R03 12.18 | R20 blank |
| `enrollment_cap_pct` | 1997 | blank | R03 12.18 → R20 blank | R23 12.18 |
| `enrollment_cap_pct` | 2025 | 12.18 | none | R20 blank |

### 5. Missing value, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_basis`, `weight_unit`, fiscal 1997

- **What was wrong or missing.** The values of 1997 were absent after earlier rounds took them out for lack of a record.
- **How we found it.** A further reading of records saved later.
- **What settled it.** The code as the legislature posted it in November 1996, joined to the fiscal analyst table of that year.
- **Rounds and evidence.** R23. Passages UT-0014, UT-0017. Rules UT-R04, UT-R05. Changes UT-H072, UT-H078, UT-H084, UT-H089, UT-H096, UT-H099, UT-H106.
- **What the change log holds.** A standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997 | Formula | R21 blank | R23 Formula |
| `max_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `min_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `n_weight_categories` | 1997 | 0 | R02 blank | R23 1 |
| `primary_weight_value` | 1997 | 12.18 | R20 blank | R23 1.53 |
| `weight_basis` | 1997 | blank | none | R23 additional |
| `weight_unit` | 1997 | blank | R03 prevalence_cap → R20 na | R23 multiplier |

### 6. Missing value, `n_weight_categories`, fiscal 1995-2024

- **What was wrong or missing.** The one weight of the schedule was not counted. An early cleaning blanked the 0 for 1995 to 2020 and set 1 for 2021 to 2024, and no reason is recorded for that step.
- **How we found it.** A search for the schedule of each year.
- **What settled it.** One printed factor applies to growth in special education membership. The self-contained line is the base unit and not a second weight.
- **Rounds and evidence.** R02, R21. Passages UT-0017, UT-0058. Rules UT-R05, US-R05. Changes UT-H085, UT-H086, UT-H087, UT-H088.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996 | 0 | none | R02 blank |
| `n_weight_categories` | 1997 | 0 | R02 blank | R23 1 |
| `n_weight_categories` | 1998-2020 | 0 | R02 blank | R21 1 |
| `n_weight_categories` | 2021-2024 | 0 | none | R02 1 |

### 7. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was implausible as an amount for one pupil.
- **How we found it.** A screen that blanked amounts below 1,000 or above 50,000 dollars.
- **What settled it.** The screen. No replacement amount was entered.
- **Rounds and evidence.** R08. Changes UT-H097.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 54736.92 | none | R08 blank |

### 8. Definition, `cost_threshold_multiplier`, fiscal 2020, 2022-2024

- **What was wrong or missing.** The value 3 was the multiple at which a pupil becomes eligible. The column holds the multiple at which aided cost starts. The record files the change from 3 as a value error.
- **How we found it.** A later reading of the intensive services rule.
- **What settled it.** The rule pays cost less one state average, so aided cost starts at one times the average.
- **Rounds and evidence.** R21, R24. Passages UT-0155, UT-0156. Rules UT-R03, US-R55. Changes UT-H059, UT-H060, UT-H061, UT-H062.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2020, 2022, 2024 | blank | none | R24 1 |
| `cost_threshold_multiplier` | 2023 | blank | R21 3 | R24 1 |

### 9. Unsupported value removed, `formula_type`, fiscal 1995-1997

- **What was wrong or missing.** No record in hand at that time printed the kind of the main funding for these years. A record saved later gave the label for 1997. The record does not show the label to be wrong.
- **How we found it.** A search of the saved records.
- **What settled it.** A label needs a record tied to the year. None was found for 1995 and 1996.
- **Rounds and evidence.** R21. Rules US-R26, UT-R04. Changes UT-H067, UT-H068.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | none | R21 blank |
| `formula_type` | 1997 | Formula | R21 blank | R23 Formula |

### 10. Definition, `formula_type`, fiscal 2020-2025

- **What was wrong or missing.** The label left out a second main program. For 2024 an earlier step gave teacher stipends as the reason. The final ruling rests on the impact aid pool that is shared by the count of pupils with disabilities.
- **How we found it.** A reading of the annual payment tables and the program manual.
- **What settled it.** A fixed pool shared by identified counts is a second main program beside the add-on units.
- **Rounds and evidence.** R20, R21. Passages UT-0105, UT-0140, UT-0147. Rules UT-R02, US-R01, US-R02. Changes UT-H066, UT-H069, UT-H070, UT-H071.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2020-2023, 2025 | Formula | none | R21 Hybrid |
| `formula_type` | 2024 | Formula | none | R20 Hybrid |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997 | Formula | R21 blank | R23 Formula |
| `enrollment_cap_pct` | 1997 | blank | R03 12.18 → R20 blank | R23 12.18 |

## Other changes

29 of the 106 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 28, `weight_basis` 1. `value_history.csv` lists them.

## Still open

- No formula value has a record for 1995 and 1996 apart from the unit value.
- The growth factor of 1.53 for 2020 to 2022 is noted as unconfirmed in the law table and is continued from the earlier law.
- No rate is established for the intensive services fund in 2020 and 2022 to 2024.
- The release lists no known errors for this state.
