# North Dakota: how the values were settled

North Dakota reimbursed special education costs in 1995 and from 1996 paid on total student membership. It also paid for very expensive students above a multiple of the average cost. Our first reading held a later enrollment factor as a pupil weight and a high cost share in the general reimbursement column. Later rounds moved the threshold and shares to the high cost columns and removed all pupil weights. The reading ended with a census type from 1996 and no special education weight or amount.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `ND-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state reimbursed approved special education costs above the district average. It paid all costs of a very expensive student above the district limit. | `formula_type` Cost reimbursement; `cost_threshold_multiplier` 2.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | ND-0001, ND-0009 | ND-R01 |
| 1996-1999 | A special education payment went out on each student in average daily membership. The state paid all costs of a very expensive student above the district's limit of 2.5 times the average. | `formula_type` Census-based; `cost_threshold_multiplier` 2.5; `high_cost_rate_pct` 100; `weight_unit` na | ND-0001, ND-0017, ND-0021 | ND-R01 |
| 2000-2007 | The payment by total enrollment continued. For a very expensive student the district now paid 20 percent of the cost above the limit and the state 80 percent. | `formula_type` Census-based; `cost_threshold_multiplier` 2.5; `high_cost_rate_pct` 80; `weight_unit` na | ND-0027, ND-0033, ND-0035 | ND-R02 |
| 2008-2011 | The school funding formula added a factor on average daily membership for special education. The state paid all excess costs of the most expensive 1 percent of students above a multiple of the average cost. A district also received the excess when one student took more than 2 percent of its budget. | `formula_type` Census-based; `cost_threshold_multiplier` 4.5 and 4; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | ND-0053, ND-0054, ND-0060, ND-0063, ND-0067, ND-0069 | ND-R01, ND-R03 |
| 2012-2025 | The same two channels continued. The factor rose from 0.073 to 0.088. | `formula_type` Census-based; `cost_threshold_multiplier` 4; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | ND-0076, ND-0077, ND-0080, ND-0084, ND-0092, ND-0112, ND-0113, ND-0114 | ND-R01, ND-R03 |

## What changed and why

### 1. Wrong column, `primary_weight_value`, `min_weight_value`, `max_weight_value`, `n_weight_categories`, `weight_unit`, `cost_threshold_multiplier`, fiscal 2025

- **What was wrong or missing.** The multiple of average cost that starts the high cost payment stood in the weight columns.
- **How we found it.** An audit compared the row with its own quoted law.
- **What settled it.** The law pays costs that exceed four times the state average cost of education.
- **Rounds and evidence.** R14. Passages ND-0076. Changes ND-H019, ND-H039, ND-H045, ND-H053, ND-H057, ND-H074.
- **What the change log holds.** Nothing for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2025 | blank | none | R14 4 |
| `max_weight_value` | 2025 | 4 | R14 blank → R20 1 | R21 blank |
| `min_weight_value` | 2025 | 4 | R14 blank → R20 0.17 | R21 blank |
| `n_weight_categories` | 2025 | 1 | R14 blank → R20 2 | R21 blank |
| `primary_weight_value` | 2025 | 4 | none | R14 blank |
| `weight_unit` | 2025 | blank | R03 multiplier → R14 na → R19 multiplier | R21 na |

### 2. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes ND-H016.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 27 | none | R07 blank |

### 3. Definition, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure is the general payment for each student. The working note records the removal as an error.
- **How we found it.** A review of the years in which each parameter applies.
- **What settled it.** The state pays special education by a factor and not by a special education base.
- **Rounds and evidence.** R20, R21. Rules US-R23, US-R08. Changes ND-H017, ND-H018.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 10500 | R20 11072 | R21 blank |

### 4. Unsupported value removed, `sped_perpupil_amount`, fiscal 1995-1998, 2025

- **What was wrong or missing.** The figures 109 and 134 were not plausible as amounts for each pupil. No saved record printed 42000.
- **How we found it.** A follow-up to a full audit and a rule that a missing record never settles a value.
- **What settled it.** No special education amount for each pupil was found.
- **Rounds and evidence.** R08, R20. Changes ND-H067, ND-H068, ND-H069.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 1995-1998 | 109 and 134 | none | R08 blank |
| `sped_perpupil_amount` | 2025 | 42000 | none | R20 blank |

### 5. Missing value, `cost_threshold_multiplier`, fiscal 1995-2024

- **What was wrong or missing.** The high cost threshold had not been stored. The 2009 law text kept struck words, which the reading of the printed page resolved.
- **How we found it.** Readers checked the session laws.
- **What settled it.** The acts print the multiple of average cost.
- **Rounds and evidence.** R20. Passages ND-0001, ND-0054, ND-0076. Changes ND-H020, ND-H021, ND-H022, ND-H023, ND-H024, ND-H025.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995-2009, 2012-2024 | blank | none | R20 3 values from 2.5 to 4.5 |
| `cost_threshold_multiplier` | 2010-2011 | blank | R20 4.5 | R21 4 |

### 6. Wrong number, `cost_threshold_multiplier`, fiscal 2010-2011

- **What was wrong or missing.** The 2009 act had lowered the multiple for these years.
- **How we found it.** A review of single values against the law.
- **What settled it.** The act changes the multiple from 4.5 to 4.0.
- **Rounds and evidence.** R21. Passages ND-0067. Rules US-R13. Changes ND-H026.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2010-2011 | blank | R20 4.5 | R21 4 |

### 7. Wrong column, `reimbursement_rate_pct`, `high_cost_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The general reimbursement column held shares although no main program percentage applied. Shares above the threshold now stand in the high cost column. The 80 stored for 1995-1998 does not match the 100 percent high cost share of those years. The working notes give no further reason.
- **How we found it.** Not recorded
- **What settled it.** The acts set the state's share above the threshold for each period.
- **Rounds and evidence.** R20. Passages ND-0001, ND-0027, ND-0035, ND-0112. Rules ND-R02, US-R12. Changes ND-H035, ND-H036, ND-H037, ND-H038, ND-H061, ND-H062.
- **What the change log holds.** A reference to a working file for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 1995-2017, 2021-2025 | blank | none | R20 100 and 80 |
| `reimbursement_rate_pct` | 1995-2025 | 80 and 100 | none | R20 blank |

### 8. Missing value, `secondary_rate_pct`, fiscal 1995, 2008-2025

- **What was wrong or missing.** The share of the second reimbursement branch had not been stored.
- **How we found it.** A reading of the session laws and code editions.
- **What settled it.** For 1995 the law made the state liable for all of the remaining cost. From 2008 the state reimburses the whole difference above the budget trigger.
- **Rounds and evidence.** R21. Passages ND-0063, ND-0113. Rules ND-R03. Changes ND-H063, ND-H064, ND-H065, ND-H066.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995, 2008-2025 | blank | none | R21 100 |

### 9. Unsupported value removed, `min_weight_value`, `max_weight_value`, `primary_weight_value`, fiscal 1999-2007

- **What was wrong or missing.** The working notes give no reason. The stored figure equals the enrollment factor of 2024 and 2025, which applies to all students.
- **How we found it.** Not recorded
- **What settled it.** No special education pupil weight existed in these years.
- **Rounds and evidence.** R20. Passages ND-0114. Changes ND-H040, ND-H046, ND-H058.
- **What the change log holds.** A reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2007 | 0.088 | none | R20 blank |
| `min_weight_value` | 1999-2007 | 0.088 | none | R20 blank |
| `primary_weight_value` | 1999-2007 | 0.088 | none | R20 blank |

### 10. Definition, `allocation_mechanism`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, fiscal 2008-2025

- **What was wrong or missing.** The single weight did not match the two printed pupil factors. The primary weight was emptied.
- **How we found it.** Not recorded
- **What settled it.** For 2015-2017 the stored single weight contradicted two printed pupil factors, 1.00 for an extended educational program and 0.17 for early childhood special education. For the other years the change rows give only a ledger reference.
- **Rounds and evidence.** R20. Changes ND-H002, ND-H041, ND-H042, ND-H043, ND-H047, ND-H048, ND-H049, ND-H054 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2015-2017 | Single weight | R20 Census-based ADM allocation with extended-program and early-childhood pupil factors (2 SPED entries) | R21 Special-education amount per total enrolled pupil; overlays: high-cost overlay, pupil weights on identified special-education pupils, other special-education programs, Fixed district amounts (listing, appropriation or prior-year amount) |
| `max_weight_value` | 2008-2024 | 0.088 | R20 1 | R21 blank |
| `max_weight_value` | 2025 | 4 | R14 blank → R20 1 | R21 blank |
| `min_weight_value` | 2008-2024 | 0.088 | R20 0.17 | R21 blank |
| `min_weight_value` | 2025 | 4 | R14 blank → R20 0.17 | R21 blank |
| `n_weight_categories` | 2008-2014, 2018-2020 | 0 | R02 blank → R20 2 | R21 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R20 2 | R21 blank |
| `n_weight_categories` | 2021-2024 | 1 | R20 2 | R21 blank |
| `n_weight_categories` | 2025 | 1 | R14 blank → R20 2 | R21 blank |
| `primary_weight_value` | 2008-2024 | 0.088 | none | R20 blank |
| `weight_basis` | 2008-2025 | blank | R20 additional | R21 blank |

### 11. Definition, `min_weight_value`, `max_weight_value`, `n_weight_categories`, `weight_basis`, `weight_unit`, fiscal 2008-2025

- **What was wrong or missing.** The two factors belong to a preschool program and to a program without a special education trigger. The main payment counts all students.
- **How we found it.** We applied a rule on which program is the main one.
- **What settled it.** A payment on every student is not a pupil schedule.
- **Rounds and evidence.** R21. Passages ND-0114. Rules ND-R01, US-R44, US-R05. Changes ND-H044, ND-H050, ND-H056, ND-H072, ND-H078, ND-H079, ND-H080.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2008-2024 | 0.088 | R20 1 | R21 blank |
| `max_weight_value` | 2025 | 4 | R14 blank → R20 1 | R21 blank |
| `min_weight_value` | 2008-2024 | 0.088 | R20 0.17 | R21 blank |
| `min_weight_value` | 2025 | 4 | R14 blank → R20 0.17 | R21 blank |
| `n_weight_categories` | 2008-2014, 2018-2020 | 0 | R02 blank → R20 2 | R21 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R20 2 | R21 blank |
| `n_weight_categories` | 2021-2024 | 1 | R20 2 | R21 blank |
| `n_weight_categories` | 2025 | 1 | R14 blank → R20 2 | R21 blank |
| `weight_basis` | 2008-2025 | blank | R20 additional | R21 blank |
| `weight_unit` | 2008-2024 | blank | R03 multiplier | R21 na |
| `weight_unit` | 2025 | blank | R03 multiplier → R14 na → R19 multiplier | R21 na |

### 12. Label, `n_weight_categories`, fiscal 1999-2020

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes ND-H051, ND-H052.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1999-2007 | 0 | none | R02 blank |
| `n_weight_categories` | 2008-2014, 2018-2020 | 0 | R02 blank → R20 2 | R21 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 → R20 2 | R21 blank |

### 13. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** Hybrid counted the high cost payment as a second main channel. In 1995 the law in force reimbursed costs and the per student payment had not begun.
- **How we found it.** We reviewed the type and then read the 1993 law.
- **What settled it.** The type follows the main program of each year.
- **Rounds and evidence.** R19, R20, R21. Passages ND-0009, ND-0017, ND-0021. Rules ND-R01, US-R02. Changes ND-H027, ND-H028, ND-H029, ND-H030, ND-H031, ND-H032, ND-H033, ND-H034.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Census-based | R19 Hybrid → R20 Census-based | R21 Cost reimbursement |
| `formula_type` | 1996-2025 | Census-based or Formula or Cost reimbursement | R19 Hybrid | R20 Census-based |

### 14. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** A unit of weight was shown in years with no pupil weight.
- **How we found it.** Readers verified the cells.
- **What settled it.** No pupil weight set the payment.
- **Rounds and evidence.** R03, R19. Changes ND-H073, ND-H075, ND-H076, ND-H077.
- **What the change log holds.** A standard note on how the value was checked for 3 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2007 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2008-2024 | blank | R03 multiplier | R21 na |
| `weight_unit` | 2025 | blank | R03 multiplier → R14 na → R19 multiplier | R21 na |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Census-based | R19 Hybrid → R20 Census-based | R21 Cost reimbursement |
| `formula_type` | 1996-1998 | Census-based | R19 Hybrid | R20 Census-based |
| `weight_unit` | 2025 | blank | R03 multiplier → R14 na → R19 multiplier | R21 na |

## Other changes

14 of the 80 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 14. `value_history.csv` lists them.

## Still open

- It does not treat 1995 as a year of cost reimbursement.
- No paid share of the high cost payments is in the release.
- Several threshold, share and type entries follow a convention for the year.
- The release lists no known errors for this state.
- A known fault remains in the funded programs for family transportation in 2015-2017 and 2021.
