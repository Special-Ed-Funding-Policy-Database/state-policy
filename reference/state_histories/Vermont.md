# Vermont: how the values were settled

Vermont paid through block grants and reimbursement of special education costs, with a higher share for very costly pupils, and moved to a census grant from 2023. Our first reading held one reimbursement rate of 60 percent for all years, a base figure of 191 and labels that named one part of the system. Later rounds removed those figures, entered the extraordinary cost thresholds and shares and relabelled the formula. The reading ended with a census grant and 95 percent reimbursement above 66,446 dollars in 2025.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `VT-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | A mainstream block grant and an intensive reimbursement were the main programs. The second reimbursed costs not covered elsewhere at a rate that depended on town wealth and the money left. A separate extraordinary reimbursement paid 90 percent of a pupil's cost above a multiple of the foundation cost. | `formula_type` Hybrid; `high_cost_threshold` 4 values from 12390 to 16258; `cost_threshold_multiplier` 3 and 3.5; `secondary_rate_pct` 90; `high_cost_rate_pct` 90; `weight_unit` na | VT-0004, VT-0006, VT-0010, VT-0016, VT-0017 | VT-R06 |
| 1999-2019 | A 1997 law paid a block grant tied to special education staffing standards and reimbursed a share of the other expenditures. Extraordinary costs above 50,000 dollars were reimbursed at 90 percent. | `formula_type` Hybrid; `high_cost_threshold` 50000; `secondary_rate_pct` 90; `high_cost_rate_pct` 90; `weight_unit` na | VT-0023, VT-0025, VT-0032, VT-0068, VT-0080 | VT-R02, VT-R03, VT-R05 |
| 2020-2022 | The block grant and expenditure reimbursement continued. A 2018 law raised extraordinary reimbursement to 95 percent above 60,000 dollars. | `formula_type` Hybrid; `high_cost_threshold` 60000; `secondary_rate_pct` 95; `high_cost_rate_pct` 95; `weight_unit` na | VT-0083, VT-0086, VT-0093 | VT-R04 |
| 2023 | A census grant replaced the block grant and reimbursement. For this first year each supervisory union received an average of its earlier special education aid. Extraordinary reimbursement continued. | `formula_type` Stipulated; `high_cost_threshold` 60000; `high_cost_rate_pct` 95; `weight_unit` na | VT-0095 | VT-R07 |
| 2024-2025 | The census grant multiplied long-term membership by a base amount for each supervisory union. Extraordinary reimbursement paid 95 percent above an indexed threshold. | `formula_type` Census-based; `high_cost_threshold` 66206 and 66446; `high_cost_rate_pct` 95; `weight_unit` na | VT-0102, VT-0103, VT-0110 | VT-R01, VT-R07 |

## What changed and why

### 1. Not recorded, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes VT-H020.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 191 | none | R07 blank |

### 2. Wrong column, `enrollment_cap_pct`, fiscal 2018-2020

- **What was wrong or missing.** The figure equalled the stored reimbursement rate and the formula had no enrollment cap. It had leaked into a second column.
- **How we found it.** A screen for cap values equal to the reimbursement rate.
- **What settled it.** The year has no enrollment cap for that figure to describe.
- **Rounds and evidence.** R08. Changes VT-H024.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2018-2020 | 60 | none | R08 blank |

### 3. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes VT-H053.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

### 4. Unsupported value removed, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** Since 1998 the law prints no rate. It sets the rate so that the state reaches a 60 percent share, which is a target and not a statutory rate. Before that each town had its own rate. An earlier step set 1995 to 1998 to 50 on two agreeing readings, and a later step removed it. The record files the last removal as a value error and gives no reason for the first removal.
- **How we found it.** A review of the single-number columns and then a search for a printed final rate.
- **What settled it.** A statewide target and a printed estimate are not the rate of a program. No record prints the final rate for 1999 to 2022.
- **Rounds and evidence.** R03, R20, R21. Passages VT-0025, VT-0004. Rules VT-R05, US-R11, US-R12. Changes VT-H056, VT-H057, VT-H058, VT-H059, VT-H060, VT-H061.
- **What the change log holds.** A standard note on how the value was checked for 3 changes, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-1998 | 60 | R20 50 | R21 blank |
| `reimbursement_rate_pct` | 1999-2022 | 60 | none | R21 blank |
| `reimbursement_rate_pct` | 2023-2025 | 60 | none | R03 blank |

### 5. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The state used no pupil weights, so a unit that says multiplier described nothing.
- **How we found it.** A check of each cell.
- **What settled it.** No year has a stored weight.
- **Rounds and evidence.** R03, R19, R20. Changes VT-H073, VT-H074, VT-H075.
- **What the change log holds.** A standard note on how the value was checked for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2022 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2023-2025 | blank | R03 multiplier | R19 na |

### 6. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** The earlier labels named one part of a system that had a block grant and expenditure reimbursement side by side. A later step changed the census grant years 2023 to 2025 again. The change record does not say the earlier labels were errors.
- **How we found it.** A check of each cell against the sources.
- **What settled it.** Two main programs of different kinds give the label Hybrid.
- **Rounds and evidence.** R19, R20. Passages VT-0004, VT-0023, VT-0068. Rules US-R02. Changes VT-H025, VT-H026, VT-H027, VT-H028.
- **What the change log holds.** A standard note on how the value was checked for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2022 | Cost reimbursement and Guaranteed Tax Base | none | R20 Hybrid |
| `formula_type` | 2023 | Guaranteed Tax Base | R19 Hybrid → R20 Census-based | R21 Stipulated |
| `formula_type` | 2024 | Guaranteed Tax Base | R19 Hybrid | R20 Census-based |
| `formula_type` | 2025 | Formula | R19 Hybrid | R21 Census-based |

### 7. Definition, `formula_type`, fiscal 2023-2025

- **What was wrong or missing.** The 2023 grant repeated an average of past payments, so no current count or formula moved it. From 2024 a base amount times long-term membership paid it. The last step for 2025 is filed as a value error.
- **How we found it.** A reading of the census grant law and budget records.
- **What settled it.** The law fixes 2023 at averages of earlier receipts and pays later years by membership.
- **Rounds and evidence.** R20, R21. Passages VT-0095, VT-0102. Rules US-R38, US-R14, US-R02, US-R27. Changes VT-H029, VT-H030, VT-H031.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2023 | Guaranteed Tax Base | R19 Hybrid → R20 Census-based | R21 Stipulated |
| `formula_type` | 2024 | Guaranteed Tax Base | R19 Hybrid | R20 Census-based |
| `formula_type` | 2025 | Formula | R19 Hybrid | R21 Census-based |

### 8. Missing value, `high_cost_threshold`, fiscal 1995-2025

- **What was wrong or missing.** The dollar threshold of extraordinary reimbursement was absent.
- **How we found it.** A search of saved records.
- **What settled it.** Department annual reports, budget books and the acts. The terms for 2000 to 2006 rest on records on both sides, after a finding that two scheduled repeals did not take effect.
- **Rounds and evidence.** R21. Passages VT-0003, VT-0019, VT-0032, VT-0080, VT-0103. Rules VT-R01, VT-R03, VT-R04, US-R13. Changes VT-H040, VT-H041, VT-H042, VT-H043, VT-H044, VT-H045, VT-H046, VT-H047 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 12 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 1995-2025 | blank | none | R21 8 values from 12390 to 66446 |

### 9. Missing value, `high_cost_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The share paid above the threshold was absent.
- **How we found it.** A search of saved records.
- **What settled it.** The law and agency reports print 90 percent, and a 2018 law raised it to 95 percent from July 2019.
- **Rounds and evidence.** R21. Passages VT-0006, VT-0016, VT-0080, VT-0083. Rules VT-R03, VT-R04, US-R11. Changes VT-H032, VT-H033, VT-H034, VT-H035, VT-H036, VT-H037, VT-H038, VT-H039.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 1995-2025 | blank | none | R21 90 and 95 |

### 10. Missing value, `secondary_rate_pct`, fiscal 1995-2022

- **What was wrong or missing.** The second share column was empty.
- **How we found it.** A search of saved records.
- **What settled it.** The same reports and acts that print the high-cost share.
- **Rounds and evidence.** R21. Passages VT-0006, VT-0016, VT-0083. Rules VT-R02, VT-R04, US-R62. Changes VT-H062, VT-H063, VT-H064, VT-H065, VT-H066, VT-H067, VT-H068, VT-H069 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 9 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-2022 | blank | none | R21 90 and 95 |

### 11. Missing value, `cost_threshold_multiplier`, fiscal 1995-1998

- **What was wrong or missing.** The multiple of the foundation cost that starts extraordinary reimbursement was absent.
- **How we found it.** A search of saved records.
- **What settled it.** The 1996 report states three times the foundation level and the 1996 act states three and one-half times.
- **Rounds and evidence.** R21. Passages VT-0010, VT-0017. Rules US-R13, US-R55. Changes VT-H021, VT-H022, VT-H023.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995-1998 | blank | none | R21 3 and 3.5 |

### 12. Unsupported value removed, `realized_rate_pct`, fiscal 1998

- **What was wrong or missing.** A paid share of 90 was entered from the smaller high-cost program. The column belongs to the main program, which paid each town at its own rate. The record files the removal as a value error.
- **How we found it.** A further reading of the 1998 record.
- **What settled it.** A year with rates by town has no single paid rate.
- **Rounds and evidence.** R21, R23. Passages VT-0004, VT-0018. Rules VT-R06, US-R60, US-R66. Changes VT-H054, VT-H055.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1998 | blank | R21 90 | R23 blank |

## Other changes

19 of the 75 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 19. `value_history.csv` lists them.

## Still open

- No record prints a final reimbursement rate or paid share for 1999 to 2022.
- The share and threshold for 2000 to 2006 are continued between the records of 1999 and 2007.
- The 2024 threshold rests on the 2024 budget book, while one sentence of the 2025 book gives a different figure for 2024.
- No single paid rate exists for extraordinary reimbursement in 2023 to 2025, and that ruling is an inference.
- The release lists no known errors for this state.
