# Maryland: how the values were settled

Maryland shared fixed special education sums among counties through 2003 and then paid a weight on the per pupil foundation amount. Our first reading held the 2025 foundation amount of 8789 and a weight of 0.74 back to 2002. Later rounds emptied the years before the formula, entered the foundation amount of each year and set the higher weights of 2023 and 2024.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MD-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2003 | The state paid its share in two tiers. A first tier of $70 million was frozen at each county's share of 1981. A second tier of $11.25 million in 1990 to 2003 was shared by special education enrollment and adjusted for county wealth. Transportation and nonpublic placements were paid separately. | `formula_type` Categorical; `weight_unit` na | MD-0002, MD-0003 | MD-R01, US-R38 |
| 2004-2007 | The Bridge to Excellence law began a special education formula of 0.74 times the per pupil foundation amount for each special education pupil, with a state share adjusted for county wealth. The formula was phased in over these years and the old first tier was phased out. | `formula_type` Formula; `max_weight_value` 0.74; `min_weight_value` 0.74; `n_weight_categories` 1; `primary_weight_value` 0.74; `base_perpupil_amount` 4 values from 4766 to 5959; `weight_unit` multiplier; `weight_basis` additional | MD-0012, MD-0018, MD-0021, MD-0027 | MD-R01, US-R02 |
| 2008-2009 | The formula reached full phase in. The foundation amount was $6,694. | `formula_type` Formula; `max_weight_value` 0.74; `min_weight_value` 0.74; `n_weight_categories` 1; `primary_weight_value` 0.74; `base_perpupil_amount` 6694; `weight_unit` multiplier; `weight_basis` additional | MD-0012, MD-0018, MD-0036, MD-0038 | MD-R01 |
| 2010-2022 | The same weight of 0.74 applied. The foundation amount stayed at $6,694 through 2012 and then rose slowly to $7,390 in 2022. Counties received the larger of an adjusted grant and a minimum grant. | `formula_type` Formula; `max_weight_value` 0.74; `min_weight_value` 0.74; `n_weight_categories` 1; `primary_weight_value` 0.74; `base_perpupil_amount` 11 values from 6694 to 7390; `weight_unit` multiplier; `weight_basis` additional | MD-0040, MD-0051, MD-0076, MD-0094, MD-0104 | MD-R01 |
| 2023-2025 | The Blueprint law raised the foundation amount and the special education weight to 0.86 in 2023, 0.92 in 2024 and 0.99 in 2025. | `formula_type` Formula; `max_weight_value` 3 values from 0.86 to 0.99; `min_weight_value` 3 values from 0.86 to 0.99; `n_weight_categories` 1; `primary_weight_value` 3 values from 0.86 to 0.99; `base_perpupil_amount` 3 values from 8310 to 8789; `weight_unit` multiplier; `weight_basis` additional | MD-0106, MD-0107, MD-0115, MD-0123, MD-0124 | MD-R01 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 2004-2024

- **What was wrong or missing.** The foundation amount of 2025 had been carried back over earlier years.
- **How we found it.** A final audit and model readers checked each year against state tables.
- **What settled it.** State analyses and per pupil amount sheets print the amount for each fiscal year.
- **Rounds and evidence.** R20. Passages MD-0021, MD-0027, MD-0036, MD-0040, MD-0043, MD-0051, MD-0104, MD-0106, MD-0115. Changes MD-H023, MD-H024, MD-H025, MD-H026, MD-H027, MD-H028, MD-H029, MD-H030 and 13 more.
- **What the change log holds.** A reason in words or a quotation for 12 changes and a standard note on how the value was checked for 9 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2004-2024 | 8789 | none | R20 17 values from 4766 to 8642 |

### 2. Wrong year, `base_perpupil_amount`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, fiscal 2002-2003

- **What was wrong or missing.** Values of the formula that began in 2004 had been entered for years paid from a fixed pool. An interim step stored the 2003 foundation amount of 4291 and a later rule blanked it.
- **How we found it.** The 2002 legislative handbook and the enacted 2002 act were read.
- **What settled it.** The formula began in 2004. In 2002 and 2003 the special education aid was a pool shared by enrollment, so the weight and base columns do not apply.
- **Rounds and evidence.** R18, R20, R21. Passages MD-0002, MD-0003. Rules MD-R01, US-R23, US-R08. Changes MD-H021, MD-H022, MD-H044, MD-H049, MD-H050, MD-H053, MD-H054, MD-H057 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a reference to a working file for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2002 | 8789 | none | R20 blank |
| `base_perpupil_amount` | 2003 | 8789 | R18 4291 | R21 blank |
| `max_weight_value` | 2002 | 0.74 | none | R20 blank |
| `max_weight_value` | 2003 | 0.74 | none | R18 blank |
| `min_weight_value` | 2002 | 0.74 | none | R20 blank |
| `min_weight_value` | 2003 | 0.74 | none | R18 blank |
| `n_weight_categories` | 2002 | 1 | none | R20 blank |
| `n_weight_categories` | 2003 | 1 | none | R18 blank |
| `primary_weight_value` | 2002 | 0.74 | none | R20 blank |
| `primary_weight_value` | 2003 | 0.74 | none | R18 blank |

### 3. Wrong year, `min_weight_value`, `max_weight_value`, `primary_weight_value`, fiscal 2023-2024

- **What was wrong or missing.** The weight of the years through 2022 had been carried into the Blueprint years.
- **How we found it.** Two model readers read the proportions in the Education Article.
- **What settled it.** The table prints 0.86 for 2023 and 0.92 for 2024.
- **Rounds and evidence.** R20. Passages MD-0107. Changes MD-H051, MD-H052, MD-H055, MD-H056, MD-H061, MD-H062.
- **What the change log holds.** A standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2023-2024 | 0.74 | none | R20 0.86 and 0.92 |
| `min_weight_value` | 2023-2024 | 0.74 | none | R20 0.86 and 0.92 |
| `primary_weight_value` | 2023-2024 | 0.74 | none | R20 0.86 and 0.92 |

### 4. Wrong column, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The stored figure was first 0.99 times 8789 and was changed to the printed 8701. That amount is shared by the State and the county. The column holds a dollar only where the main program is a dollar schedule.
- **How we found it.** A check of which columns apply in each year.
- **What settled it.** Maryland's main program is a weight on the foundation amount, which the weight and base columns already hold.
- **Rounds and evidence.** R20, R21. Passages MD-0124. Rules US-R23. Changes MD-H063, MD-H064.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 8701.11 | R20 8701 | R21 blank |

### 5. Label, `formula_type`, fiscal 2002-2003

- **What was wrong or missing.** The label described a pupil weight that did not yet exist.
- **How we found it.** A model checked the label of each year.
- **What settled it.** Aid in these years came from a pool shared by enrollment.
- **Rounds and evidence.** R19. Passages MD-0002. Rules MD-R01. Changes MD-H045.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2002-2003 | Weighted | none | R19 Categorical |

### 6. Definition, `formula_type`, fiscal 2004-2014

- **What was wrong or missing.** The class name Weighted was merged into Formula. An interim label of Hybrid was set for 2004. Our reading is that it counted the phase out of the old first tier as a second main program.
- **How we found it.** The labels were checked and the rule on main programs was then applied.
- **What settled it.** The Bridge to Excellence weights are the only main program. The phase out of the old tier is a side program.
- **Rounds and evidence.** R19, R21. Passages MD-0012, MD-0018. Rules MD-R01, US-R01, US-R38. Changes MD-H046, MD-H047, MD-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2004 | Weighted | R19 Hybrid | R21 Formula |
| `formula_type` | 2005-2014 | Weighted | none | R19 Formula |

## Other changes

28 of the 72 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 20, `weight_unit` 6, `weight_basis` 2. `value_history.csv` lists them.

## Still open

- The minimum grant finding for some years rests on neighbouring years and not on district data of the year.
- The 2022 foundation amount comes from a budget report and a draft sheet, with no final sheet saved.
- A known defect concerns nonpublic placements in 1995 and 1996.
