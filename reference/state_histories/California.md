# California: how the values were settled

California paid through funded instructional units until fiscal 1998 and from fiscal 1999 through a formula based on average daily attendance of all pupils. Our first reading called most years a formula and held a few base and high cost figures. Work from late September and October 2026 relabelled the attendance years, moved fiscal 1998 back to the unit system and entered the pupils per unit for 1995 to 1998. Several base and high cost figures were removed. The reading ended with unit divisors for four years and a census label with no per pupil payment from 1999 to 2025.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `CA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | The state funded instructional units from counts of identified pupils. Growth units assumed 10 pupils for special day classes and 24 for resource specialist programs and other instructional services. | `formula_type` Formula; `max_weight_value` 24; `min_weight_value` 10; `n_weight_categories` 3; `primary_weight_value` 24; `support_unit_divisor` 24; `weight_unit` divisor | CA-0001, CA-0002, CA-0003, CA-0012, CA-0018, CA-0256 | CA-R01, CA-R02, US-R43 |
| 1999 | AB 602 of 1997, amended in 1998, replaced the units with an amount for each pupil in average daily attendance for each planning area. | `formula_type` Census-based; `weight_unit` na | CA-0034, CA-0035 | US-R02 |
| 2000-2019 | The attendance based formula continued with changes from the 1999 law and later budget acts, beside smaller programs. | `formula_type` Census-based; `weight_unit` na | CA-0037, CA-0041, CA-0049, CA-0109, CA-0153, CA-0169 | US-R02 |
| 2020-2025 | The attendance based formula continued with new minimum rates per pupil in attendance. | `formula_type` Census-based; `weight_unit` na | CA-0192, CA-0199, CA-0216, CA-0232 | US-R02 |

## What changed and why

### 1. Label, `formula_type`, fiscal 1999-2025

- **What was wrong or missing.** The labels did not show that the payment followed average daily attendance and not identified pupils.
- **How we found it.** A check of each year's label against the sources.
- **What settled it.** The 1998 law and its successors compute the amount per pupil in average daily attendance.
- **Rounds and evidence.** R19. Passages CA-0034, CA-0035, CA-0037, CA-0153. Rules US-R02. Changes CA-H024, CA-H025, CA-H026, CA-H027.
- **What the change log holds.** A standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999-2025 | Formula and Stipulated | none | R19 Census-based |

### 2. Wrong year, `formula_type`, fiscal 1998

- **What was wrong or missing.** The attendance based law had been applied to the last year of the unit system.
- **How we found it.** A check of September 27, 2026 noted that 1997-98 was still on the unit system and that AB 602 began in 1998-99. The change row itself states no reason.
- **What settled it.** Fiscal 1998 was still paid through units. The new formula began in 1998-99.
- **Rounds and evidence.** R20. Passages CA-0018. Rules US-R10, US-R18. Changes CA-H028.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1998 | Census-based | none | R20 Formula |

### 3. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `support_unit_divisor`, fiscal 1995-1998

- **What was wrong or missing.** The pupils per unit were absent. These years had unit funding.
- **How we found it.** Searches of the budget acts and a reading of page images of the 1994 act, which had no text layer.
- **What settled it.** The budget acts print the pupils per unit for growth units.
- **Rounds and evidence.** R21, R23. Passages CA-0001, CA-0002, CA-0003, CA-0256. Rules CA-R01, CA-R02, US-R43. Changes CA-H032, CA-H033, CA-H034, CA-H035, CA-H037, CA-H038, CA-H039, CA-H040 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995, 1997-1998 | blank | none | R23 24 |
| `max_weight_value` | 1996 | blank | none | R21 24 |
| `min_weight_value` | 1995, 1997-1998 | blank | none | R23 10 |
| `min_weight_value` | 1996 | blank | none | R21 10 |
| `n_weight_categories` | 1995, 1997-1998 | 0 | R02 blank | R23 3 |
| `n_weight_categories` | 1996 | 0 | R02 blank | R21 3 |
| `primary_weight_value` | 1995, 1997-1998 | blank | none | R23 24 |
| `primary_weight_value` | 1996 | blank | none | R21 24 |
| `support_unit_divisor` | 1995, 1997-1998 | blank | none | R23 24 |
| `support_unit_divisor` | 1996 | blank | none | R21 24 |

### 4. Not recorded, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes CA-H036.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995, 1997-1998 | 0 | R02 blank | R23 3 |
| `n_weight_categories` | 1996 | 0 | R02 blank | R21 3 |
| `n_weight_categories` | 1999-2025 | 0 | none | R02 blank |

### 5. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The state stored no multiplier weights. The unit was also set to none for 1995 to 1998 while the amount columns were empty and set to divisor when they were filled.
- **How we found it.** A check of each year's unit, then a rebuild from the stored amounts.
- **What settled it.** The unit describes the stored lowest and highest values.
- **Rounds and evidence.** R03, R19, R20, R21, R23. Passages CA-0001. Rules US-R04. Changes CA-H043, CA-H044, CA-H045, CA-H046, CA-H047, CA-H048, CA-H049.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 4 changes, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995, 1997-1998 | blank | R03 multiplier → R20 na | R23 divisor |
| `weight_unit` | 1996 | blank | R03 multiplier → R20 na | R21 divisor |
| `weight_unit` | 1999-2025 | blank | R03 multiplier | R19 na |

### 6. Wrong column, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The amount is a rate per pupil in attendance and no weight multiplies it. An earlier step had raised 710 to the published 896.9.
- **How we found it.** The figure was flagged as a rate in a base column and a later check of the column removed it.
- **What settled it.** The base column holds only an amount that weights or units multiply.
- **Rounds and evidence.** R04, R21. Passages CA-0232. Rules US-R08, US-R23. Changes CA-H020, CA-H023.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 710 | R04 896.9 | R21 blank |

### 7. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes CA-H021, CA-H022.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 3.2 and 715 | none | R07 blank |

### 8. Unsupported value removed, `high_cost_rate_pct`, fiscal 2025

- **What was wrong or missing.** The 50 came from an estimate of about 40 to 50 percent that no primary source verified.
- **How we found it.** A check of the 2025 high cost program in May 2026.
- **What settled it.** The state paid no fixed share and prorated claims that exceeded the appropriation.
- **Rounds and evidence.** R05. Rules US-R11. Changes CA-H029.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2025 | 50 | none | R05 blank |

### 9. Definition, `high_cost_threshold`, fiscal 2025

- **What was wrong or missing.** The working note files the entry as a value error under the rule for choosing among several thresholds. The figure was a threshold for one kind of placement.
- **How we found it.** A later review of single values.
- **What settled it.** The public rule stores a general threshold.
- **Rounds and evidence.** R05, R21. Rules US-R13. Changes CA-H030, CA-H031.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2025 | blank | R05 98992.16 | R21 blank |

## Other changes

19 of the 49 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 19. `value_history.csv` lists them.

## Still open

- No high cost threshold or share is stored for any year although the state ran a high cost pool in later years.
- A release note lists state special schools for 2014 to 2020 as a defect not repaired.
- The values for 1995 rest partly on page images of the 1994 budget act.
