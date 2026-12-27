# Rhode Island: how the values were settled

Rhode Island reimbursed excess special education cost in 1995, then froze that aid and folded it into a guaranteed school aid total, and from fiscal 2012 had no special education term in its general formula. From 2013 it repaid part of very high pupil costs from a fixed appropriation. Our first reading said the state had no special education formula before 2011 and held one base figure for all earlier years. September and October 2026 work relabelled the years, removed that base and entered the high cost threshold for each year.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `RI-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state paid special education excess cost aid. Each district's entitlement multiplied full time equivalent pupils by the lesser of its cost per pupil or 110 percent of the state median, and was reduced when underfunded. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `weight_unit` na | RI-0001, RI-0003, RI-0004 | RI-R03, US-R12 |
| 1996-1998 | The state froze the excess aid at the 1995 level and then guaranteed each district at least its earlier total school aid. | `formula_type` Stipulated; `weight_unit` na | RI-0006, RI-0009 | US-R38, US-R02 |
| 1999-2006 | The school aid base carried the earlier aid and allocated no special education share. Smaller programs such as group home aid ran beside it. | `formula_type` No separate SPED allocation; `weight_unit` na | RI-0013, RI-0028 | RI-R02 |
| 2007 | The same carried base continued and the state also paid a 1,750 dollar salary supplement for each certified speech language pathologist. | `formula_type` Categorical; `weight_unit` na | RI-0034 | RI-R02, US-R02 |
| 2008-2012 | The carried base continued until it was suspended from fiscal 2012. The new formula had no special education term. | `formula_type` No separate SPED allocation; `weight_unit` na | RI-0028 | RI-R01, RI-R02 |
| 2013-2023 | The state repaid cost above five times the per pupil core amount from a fixed appropriation and prorated claims. | `formula_type` High-cost reimbursement; `high_cost_threshold` 11 values from 60755 to 77350; `cost_threshold_multiplier` 5; `high_cost_rate_pct` 100; `realized_rate_pct` 20, blank in other years; `weight_unit` na | RI-0046, RI-0047, RI-0048, RI-0050, RI-0057, RI-0059, RI-0063, RI-0064 | RI-R04, RI-R05, RI-R06, RI-R07 |
| 2024-2025 | The threshold fell to four times the per pupil core amount and the appropriation rose. | `formula_type` High-cost reimbursement; `high_cost_threshold` 66506 and 70655; `cost_threshold_multiplier` 4; `high_cost_rate_pct` 100; `weight_unit` na | RI-0074, RI-0076, RI-0078 | RI-R04, RI-R08 |

## What changed and why

### 1. Definition, `formula_type`, fiscal 1995-1998

- **What was wrong or missing.** The first label was No formula. The law and legislative staff reports show state aid in these years. The 1998 label moved again when the aid was read as a frozen total.
- **How we found it.** A check of each year's label against the sources.
- **What settled it.** The excess aid formula applied in 1995 and was then frozen.
- **Rounds and evidence.** R19, R20. Passages RI-0004, RI-0006, RI-0009. Rules US-R02, US-R38. Changes RI-H037, RI-H038, RI-H046.
- **What the change log holds.** A standard note on how the value was checked for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1997 | No formula | none | R19 Cost reimbursement and Stipulated |
| `formula_type` | 1998 | No formula | R19 Cost reimbursement | R20 Stipulated |

### 2. Label, `formula_type`, fiscal 1999-2010

- **What was wrong or missing.** The wording of the class changed. The reading that the base allocated no special education share stayed.
- **How we found it.** A check of each year's label against the sources.
- **What settled it.** A guarantee of total school aid is not a program for special education.
- **Rounds and evidence.** R19. Passages RI-0009. Rules RI-R02. Changes RI-H039, RI-H040.
- **What the change log holds.** A standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999-2006, 2008-2010 | No formula | none | R19 No separate SPED allocation |
| `formula_type` | 2007 | No formula | R19 No separate SPED allocation | R21 Categorical |

### 3. Definition, `formula_type`, fiscal 2011-2025

- **What was wrong or missing.** The labels implied a general special education formula. The formula had no special education term and the high cost money began in 2013.
- **How we found it.** A check of each year's label against the sources. The 2012 label was set by a later review.
- **What settled it.** The 2010 act suspended the old aid from fiscal 2012 and the high cost appropriation began in fiscal 2013.
- **Rounds and evidence.** R19, R20. Passages RI-0046, RI-0047. Rules RI-R01, US-R26. Changes RI-H041, RI-H042, RI-H043, RI-H044, RI-H045, RI-H047.
- **What the change log holds.** A standard note on how the value was checked for 5 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2011, 2013-2025 | Categorical and Formula | none | R19 No separate SPED allocation and High-cost reimbursement |
| `formula_type` | 2012 | Categorical | R19 High-cost reimbursement | R20 No separate SPED allocation |

### 4. Wrong program, `formula_type`, fiscal 2007

- **What was wrong or missing.** The salary supplement for speech language pathologists was a funded special education program and the label missed it.
- **How we found it.** A later review of the programs funded in each year.
- **What settled it.** The legislative staff report describes the supplement paid in 2007.
- **Rounds and evidence.** R21. Passages RI-0034. Rules RI-R02, US-R02. Changes RI-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2007 | No formula | R19 No separate SPED allocation | R21 Categorical |

### 5. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** The 2025 base then held, 12335, stood in all earlier years with no record for them. No special education weight multiplies the core amount in any case. Our reading is that 12335 was a Governor's proposal figure.
- **How we found it.** Two readers checked the column in October 2026.
- **What settled it.** The base column holds only an amount that special education weights multiply.
- **Rounds and evidence.** R20. Rules US-R08, RI-R08. Changes RI-H030, RI-H031, RI-H032.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 12335 | none | R20 blank |

### 6. Wrong number, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The stored figure did not match the enacted core instruction amount.
- **How we found it.** A check of quoted sources in September 2026.
- **What settled it.** The enacted 2025 budget gives 12,617.
- **Rounds and evidence.** R18. Rules US-R10. Changes RI-H029.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 12335 | R18 12617 | R21 blank |

### 7. Definition, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was right but no weight multiplies it. The record files the change as a value error.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The base column holds only an amount that weights multiply.
- **Rounds and evidence.** R21. Rules US-R23, US-R08. Changes RI-H033.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 12335 | R18 12617 | R21 blank |

### 8. Missing value, `cost_threshold_multiplier`, `high_cost_rate_pct`, fiscal 2013-2025

- **What was wrong or missing.** The high cost test and share were absent.
- **How we found it.** A search of the saved records in October 2026.
- **What settled it.** The 2012 and 2023 acts and staff reports. The share is the statutory one before proration and for most years it is carried from the act.
- **Rounds and evidence.** R21. Passages RI-0046, RI-0048, RI-0074. Rules US-R11, US-R12, US-R55. Changes RI-H034, RI-H035, RI-H036, RI-H049, RI-H050, RI-H051.
- **What the change log holds.** A reason in words or a quotation for 6 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2013-2025 | blank | none | R21 5 and 4 |
| `high_cost_rate_pct` | 2013-2025 | blank | none | R21 100 |

### 9. Wrong year, `high_cost_threshold`, fiscal 2019-2020

- **What was wrong or missing.** The 2018 threshold had been carried into 2019 and 2020. For 2019 the working note computes the figure from the printed core amount and share.
- **How we found it.** A check of each inherited value against a record.
- **What settled it.** The 2019 budget report prints the inputs of the five times rule. A value with no saved record was left blank.
- **Rounds and evidence.** R20. Passages RI-0063, RI-0064. Rules US-R53. Changes RI-H052, RI-H053.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2019 | 64141 | none | R20 65954 |
| `high_cost_threshold` | 2020 | 64141 | R20 blank | R25 69100 |

### 10. Missing value, `high_cost_threshold`, fiscal 2013-2017, 2020-2025

- **What was wrong or missing.** The yearly dollar thresholds were absent.
- **How we found it.** A state by state reading of the saved records on 2026-10-11.
- **What settled it.** The thresholds printed in budget reports and the department brief. Where two printed figures differ, a stated choice was made.
- **Rounds and evidence.** R23, R25. Passages RI-0050, RI-0053, RI-0055, RI-0057, RI-0060, RI-0067, RI-0069, RI-0071, RI-0073, RI-0077, RI-0080. Rules RI-R04, RI-R05, RI-R06, RI-R07, RI-R08. Changes RI-H054, RI-H055, RI-H056, RI-H057, RI-H058, RI-H059, RI-H060, RI-H061 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 11 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2013-2015, 2017, 2021-2025 | blank | none | R25 9 values from 60755 to 77350 |
| `high_cost_threshold` | 2016 | blank | none | R23 62496 |
| `high_cost_threshold` | 2020 | 64141 | R20 blank | R25 69100 |

### 11. Missing value, `realized_rate_pct`, `reimbursement_rate_pct`, fiscal 1995, 2016

- **What was wrong or missing.** Both shares were absent.
- **How we found it.** A state by state reading of the saved records on 2026-10-11.
- **What settled it.** The department brief gives about 20 percent for 2016. The 1995 share is our reading of the law's full entitlement before proration.
- **Rounds and evidence.** R23. Passages RI-0057, RI-0003. Rules RI-R03, US-R67. Changes RI-H068, RI-H069.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2016 | blank | none | R23 20 |
| `reimbursement_rate_pct` | 1995 | blank | none | R23 100 |

### 12. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason. The state has no special education weight.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02, R20. Changes RI-H065, RI-H066, RI-H067.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2014, 2018-2025 | 0 | none | R02 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 | R20 blank |

### 13. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit described a weight that the state did not store.
- **How we found it.** A check of each year's unit and a later correction.
- **What settled it.** With no stored weights the unit is none.
- **Rounds and evidence.** R03, R19, R20. Rules US-R04. Changes RI-H070, RI-H071, RI-H072, RI-H073, RI-H074, RI-H075, RI-H076, RI-H077.
- **What the change log holds.** A standard note on how the value was checked for 4 changes, a reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2010 | blank | none | R03 na |
| `weight_unit` | 2011-2013, 2017-2019, 2023-2025 | blank | R03 na_categorical and multiplier | R19 na |
| `weight_unit` | 2014 | blank | R03 na_categorical | R20 na |
| `weight_unit` | 2015-2016, 2020-2022 | blank | R03 multiplier → R19 na_categorical | R20 na |

## Other changes

28 of the 77 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 28. `value_history.csv` lists them.

## Still open

- The thresholds of 2014, 2016 and 2025 are choices between two printed figures and the rules say a person has not yet reviewed some of them.
- Paid shares are blank for 1995, 2013 to 2015 and 2017 to 2025.
- The share of 100 for the high cost program is carried forward and claims were prorated.
