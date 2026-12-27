# Wisconsin: how the values were settled

Wisconsin reimbursed a share of eligible special education costs from a fixed appropriation in every year and added high cost aid from 2007. Our first reading placed prorated paid rates in the statutory rate column, held one rate over many years and put it in the enrollment cap column for three years. Later rounds moved the yearly rates to the paid rate column, entered the missing years and filled the high cost terms.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `WI-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1999 | The state reimbursed eligible special education costs from a fixed appropriation. The money was prorated across claims. | `formula_type` Cost reimbursement; `realized_rate_pct` 5 values from 34.5 to 44.1; `weight_unit` na | WI-0001, WI-0006, WI-0005 |  |
| 2000-2006 | Cost reimbursement from a fixed appropriation continued. | `formula_type` Cost reimbursement; `realized_rate_pct` 7 values from 28.84 to 35.8; `weight_unit` na | WI-0014, WI-0019, WI-0029 |  |
| 2007-2015 | Cost reimbursement continued. A separate high cost aid had a statutory share of 90 percent of a child's cost above 30000 dollars, paid from a fixed appropriation. | `formula_type` Cost reimbursement; `high_cost_threshold` 30000; `high_cost_rate_pct` 90; `realized_rate_pct` 9 values from 26.59 to 28.82; `weight_unit` na | WI-0033, WI-0035, WI-0034 |  |
| 2016-2017 | The high cost share was 70 percent. | `formula_type` Cost reimbursement; `high_cost_threshold` 30000; `high_cost_rate_pct` 70; `realized_rate_pct` 26.49 and 26.24; `weight_unit` na | WI-0060, WI-0061 |  |
| 2018-2025 | The high cost share returned to 90 percent. The main aid stayed a prorated reimbursement. | `formula_type` Cost reimbursement; `high_cost_threshold` 30000; `high_cost_rate_pct` 90; `realized_rate_pct` 8 values from 24.85 to 32.4; `weight_unit` na | WI-0035, WI-0090, WI-0093, WI-0091 |  |

## What changed and why

### 1. Wrong column, `enrollment_cap_pct`, fiscal 2018-2020

- **What was wrong or missing.** The figure was the reimbursement rate. The state has no enrollment cap.
- **How we found it.** A later check of the values. It relied on the project file of enrollment caps and on the statute. No copy of the statute was saved.
- **What settled it.** The enrollment cap records state that there is no cap.
- **Rounds and evidence.** R14. Changes WI-H007.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2018-2020 | 26.79 | none | R14 blank |

### 2. Missing value, `reimbursement_rate_pct`, fiscal 2007-2014

- **What was wrong or missing.** The values were empty.
- **How we found it.** Not recorded
- **What settled it.** The state's proration table.
- **Rounds and evidence.** R02. Passages WI-0034. Changes WI-H048, WI-H049, WI-H050, WI-H051, WI-H052, WI-H053, WI-H054, WI-H055.
- **What the change log holds.** Nothing for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2007-2014 | blank | R02 8 values from 26.59 to 28.82 | R20 blank |

### 3. Wrong year, `reimbursement_rate_pct`, fiscal 2016

- **What was wrong or missing.** The rate of 2015 was carried into 2016.
- **How we found it.** A later check of the quoted passages against the state's archive.
- **What settled it.** The department prints 26.49 percent for 2015-16.
- **Rounds and evidence.** R18. Passages WI-0059. Changes WI-H057.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2016 | 26.79 | R18 26.49 | R20 blank |

### 4. Wrong number, `reimbursement_rate_pct`, fiscal 2025

- **What was wrong or missing.** The figure 31 matched neither the long standing statutory rate then recorded nor the paid rate.
- **How we found it.** A second audit of the values for 2025.
- **What settled it.** The record then held 32 percent to be the statutory rate. A later round removed it.
- **Rounds and evidence.** R05. Changes WI-H056.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2025 | 31 | R05 32 | R20 blank |

### 5. Wrong column, `realized_rate_pct`, `reimbursement_rate_pct`, fiscal 2007-2025

- **What was wrong or missing.** The law certifies the whole amount spent as eligible cost and prints no percentage. The paid share is set by the appropriation. One rate had also been carried across 2017-2024.
- **How we found it.** A later review of the statute editions and the department's proration table.
- **What settled it.** The statute prints no percentage, so the prorated rate belongs in the paid rate column.
- **Rounds and evidence.** R20. Passages WI-0034, WI-0089, WI-0091. Rules US-R11, US-R12. Changes WI-H017, WI-H018, WI-H019, WI-H020, WI-H021, WI-H022, WI-H023, WI-H024 and 23 more.
- **What the change log holds.** A reason in words or a quotation for 28 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2007-2025 | blank | none | R20 19 values from 24.85 to 32.4 |
| `reimbursement_rate_pct` | 2007-2014 | blank | R02 8 values from 26.59 to 28.82 | R20 blank |
| `reimbursement_rate_pct` | 2015, 2017-2024 | 26.79 | none | R20 blank |
| `reimbursement_rate_pct` | 2016 | 26.79 | R18 26.49 | R20 blank |
| `reimbursement_rate_pct` | 2025 | 31 | R05 32 | R20 blank |

### 6. Missing value, `realized_rate_pct`, fiscal 1995-2006

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of fiscal bureau papers and department tables.
- **What settled it.** The printed proration rates.
- **Rounds and evidence.** R21. Passages WI-0005, WI-0017, WI-0032. Rules US-R60. Changes WI-H036, WI-H037, WI-H038, WI-H039, WI-H040, WI-H041, WI-H042, WI-H043 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 12 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1995-2006 | blank | none | R21 12 values from 28.84 to 44.1 |

### 7. Missing value, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 2007-2024

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of the statute editions.
- **What settled it.** The statute pays 0.90 or 0.70 of cost above 30000 dollars in the edition of each year.
- **Rounds and evidence.** R21. Passages WI-0033, WI-0035, WI-0060. Rules US-R13. Changes WI-H009, WI-H010, WI-H011, WI-H012, WI-H013, WI-H014, WI-H015.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2007-2024 | blank | none | R21 90 and 70 |
| `high_cost_threshold` | 2007-2024 | blank | none | R21 30000 |

### 8. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** Not recorded. Our reading is that the state has no pupil weights, so no count applies.
- **How we found it.** Not recorded
- **What settled it.** The main aid is cost reimbursement.
- **Rounds and evidence.** R02. Rules US-R23. Changes WI-H016.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

### 9. Label, `formula_type`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The labels showed a second main channel and a weight unit that the state does not have.
- **How we found it.** Readers checked the year cells and a later review settled the rule.
- **What settled it.** The main program reimburses cost. Other aids are smaller additions.
- **Rounds and evidence.** R19, R20. Passages WI-0079. Rules US-R34. Changes WI-H008, WI-H071, WI-H072, WI-H073, WI-H074.
- **What the change log holds.** A standard note on how the value was checked for 4 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2021-2024 | Hybrid | none | R19 Cost reimbursement |
| `weight_unit` | 1995-2000, 2007-2025 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2001-2006 | blank | R03 multiplier → R19 na_categorical | R20 na |

## Other changes

7 of the 74 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 6, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The high cost aid is also prorated, and its paid share is not stored.
