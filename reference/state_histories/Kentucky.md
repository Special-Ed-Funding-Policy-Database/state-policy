# Kentucky: how the values were settled

Kentucky paid through its basic guarantee formula for the whole period, with extra weights of 2.35, 1.17 and 0.24 times the base per pupil for three groups of disabilities. Our first reading stored the 2025 base in every year and held the speech weight or the highest weight as the reference. October 2026 work entered each year's guaranteed base and made the 1.17 group, which includes specific learning disabilities, the reference.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `KY-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The basic guarantee formula added weighted exceptional child counts from the prior December to each district's base funding. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.24; `n_weight_categories` 3; `primary_weight_value` 1.17; `base_perpupil_amount` 2517 and 2593; `weight_unit` multiplier; `weight_basis` additional | KY-0001, KY-0002, KY-0003, KY-0004, KY-0005, KY-0006, KY-0007, KY-0008 | KY-R01 |
| 1997 | The same formula applied. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.24; `n_weight_categories` 3; `primary_weight_value` 1.17; `base_perpupil_amount` 2673; `weight_unit` multiplier; `weight_basis` additional | KY-0001, KY-0003, KY-0010 | KY-R01 |
| 1998-2005 | The same formula applied with a base set in each budget. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.24; `n_weight_categories` 3; `primary_weight_value` 1.17; `base_perpupil_amount` 8 values from 2756 to 3240; `weight_unit` multiplier; `weight_basis` additional | KY-0001, KY-0003, KY-0010, KY-0015, KY-0017, KY-0022, KY-0029 | KY-R01, US-R53 |
| 2006-2018 | The same formula applied and department calculation sheets print the weights for each district. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.24; `n_weight_categories` 3; `primary_weight_value` 1.17; `base_perpupil_amount` 10 values from 3445 to 3981; `weight_unit` multiplier; `weight_basis` additional | KY-0030, KY-0031, KY-0032, KY-0048, KY-0049, KY-0050, KY-0066 | KY-R01 |
| 2019-2025 | The same formula applied. Smaller programs and fixed amounts ran beside it. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.24; `n_weight_categories` 3; `primary_weight_value` 1.17; `base_perpupil_amount` 4 values from 4000 to 4326; `weight_unit` multiplier; `weight_basis` additional | KY-0079, KY-0087, KY-0089, KY-0090, KY-0097, KY-0098 | KY-R01 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** The 2025 base stood in all earlier years.
- **How we found it.** Readers checked the years against the records in October 2026. The values for 1995 to 1997 came from one reader.
- **What settled it.** A legislative research table of the guaranteed base, the budget acts and the department's final calculations. For 2001 the two sources differ. The table prints 3,046 and the 2000 budget act prints 2,994. We stored 3,046 when the act's figure had not yet been quoted, and this year is open.
- **Rounds and evidence.** R20. Passages KY-0004, KY-0008, KY-0010, KY-0015, KY-0017, KY-0029, KY-0037, KY-0040, KY-0065, KY-0066, KY-0079, KY-0089, KY-0090. Rules US-R10. Changes KY-H008, KY-H009, KY-H010, KY-H011, KY-H012, KY-H013, KY-H014, KY-H015 and 19 more.
- **What the change log holds.** A reason in words or a quotation for 21 changes and a standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 4326 | none | R20 24 values from 2517 to 4200 |

### 2. Wrong number, `min_weight_value`, fiscal 2021-2024

- **What was wrong or missing.** The highest weight had been stored as the lowest.
- **How we found it.** Not recorded
- **What settled it.** The department schedule prints weights of 2.35, 1.17 and 0.24.
- **Rounds and evidence.** R02. Passages KY-0048, KY-0049, KY-0050. Rules US-R06. Changes KY-H040.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2021-2024 | 2.35 | none | R02 0.24 |

### 3. Wrong number, `n_weight_categories`, fiscal 2021-2024

- **What was wrong or missing.** The schedule lists three groups and one was stored.
- **How we found it.** Not recorded
- **What settled it.** The department schedule prints three weights.
- **Rounds and evidence.** R02. Passages KY-0048, KY-0049, KY-0050. Rules US-R05. Changes KY-H041.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2021-2024 | 1 | none | R02 3 |

### 4. Wrong number, `primary_weight_value`, fiscal 2021-2024

- **What was wrong or missing.** The highest weight, for severe disabilities, had been taken as the reference.
- **How we found it.** A check of the reference weight against the coding rule in October 2026.
- **What settled it.** The rule first took the speech entry where no group was mapped to learning disabilities. For 2023 a mapping to the moderate group was applied.
- **Rounds and evidence.** R20. Passages KY-0050, KY-0087. Rules US-R06. Changes KY-H042, KY-H043.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 2021-2022, 2024 | 2.35 | R20 0.24 | R21 1.17 |
| `primary_weight_value` | 2023 | 2.35 | none | R20 1.17 |

### 5. Wrong number, `primary_weight_value`, fiscal 1995-2022, 2024-2025

- **What was wrong or missing.** The 0.24 group covers speech or language disorders only. The reference pupil has a specific learning disability, which the state places in the moderate group. The record files the change as a value error.
- **How we found it.** A known issue and a check of the 1995 value pointed to the same defect.
- **What settled it.** Two legislative research reports place specific learning disabilities in the 1.17 group. The mapping is carried across years.
- **Rounds and evidence.** R21. Passages KY-0001, KY-0003. Rules KY-R01, US-R06. Changes KY-H044, KY-H045, KY-H046.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 1995-2020, 2025 | 0.24 | none | R21 1.17 |
| `primary_weight_value` | 2021-2022, 2024 | 2.35 | R20 0.24 | R21 1.17 |

### 6. Label, `formula_type`, fiscal 1996-2025

- **What was wrong or missing.** Weighted and Formula were later merged into one class.
- **How we found it.** A check of each year's label, then a rule applied to all states.
- **What settled it.** The public rule reads weighted state aid as the Formula class.
- **Rounds and evidence.** R19, R20. Passages KY-0001. Rules US-R01. Changes KY-H035, KY-H036, KY-H037, KY-H038, KY-H039.
- **What the change log holds.** A standard note on how the value was checked for 4 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996-2025 | Formula | R19 Weighted | R20 Formula |

### 7. New column, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The two columns were new or empty. No stored number was wrong.
- **How we found it.** Not recorded
- **What settled it.** The regulation multiplies the base by each weight and adds the result.
- **Rounds and evidence.** R03, R20. Passages KY-0001. Rules US-R07, US-R04. Changes KY-H047, KY-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1995-2025 | blank | none | R20 additional |
| `weight_unit` | 1995-2025 | blank | none | R03 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996-2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

7 of the 48 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 7. `value_history.csv` lists them.

## Still open

- The 2001 base of 3,046 is a paid figure beside budgeted figures in the other years. No written rule chooses between it and 2,994.
- Only one reader confirmed the bases for 1995 to 1997 when they were entered.
- The mapping of learning disabilities to the moderate group is carried from the years that document it.
- The release lists no known errors for this state.
- For fiscal 2001 the 2000 budget act prints a base of $2,994 and a later legislative table prints $3,046, which the release holds. Our rule stores the enacted amount, so this value needs a new ruling.

## Errors and open questions listed after the release

- `base_perpupil_amount`, guaranteed base per pupil, fiscal 2001. In the release: 3046. The 2000 budget act prints 2,994. A later legislative table, built from final calculations, prints 3,046. Rule US-R10 stores the enacted amount.
