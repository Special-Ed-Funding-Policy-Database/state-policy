# Montana: how the values were settled

Montana paid block grants on all enrolled pupils and reimbursed part of the high costs of districts. Our first reading carried a reimbursement rate of 40 percent over every year and left the paid rate blank. Later rounds entered 65 percent for 1995 to 2001, stored the paid rate from 2011 and relabeled the design as a hybrid.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MT-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2001 | The state paid two block grants on the count of all enrolled pupils, one for instruction and one for related services. It also reimbursed 65 percent of a district allowable costs that exceeded the grants plus a required district match by more than 10 percent. | `formula_type` Hybrid; `reimbursement_rate_pct` 65; `weight_unit` na | MT-0001, MT-0002, MT-0003, MT-0004 |  |
| 2002-2010 | The block grants continued and part of the allocation went to cooperatives and joint boards. The state reimbursed at least 40 percent of costs above a threshold the state agency calculated each year, and capped total reimbursement at 25 percent of the allocation. | `formula_type` Hybrid; `reimbursement_rate_pct` 40; `weight_unit` na | MT-0008, MT-0009, MT-0010, MT-0011, MT-0012 | MT-R01 |
| 2011-2025 | The same design continued. The state agency summaries print the reimbursement rate used in the payment and the block grant amounts per pupil, such as 150.60 dollars for instruction and 50.20 dollars for related services in 2011. | `formula_type` Hybrid; `reimbursement_rate_pct` 40; `realized_rate_pct` 40, blank in other years; `weight_unit` na | MT-0016, MT-0020, MT-0021, MT-0022, MT-0023, MT-0025 |  |

## What changed and why

### 1. Wrong year, `reimbursement_rate_pct`, fiscal 1995-2001

- **What was wrong or missing.** The release first stored the rate of the later law for years when the law paid 65 percent.
- **How we found it.** Two readers found the printed share for each year.
- **What settled it.** The 1995, 1997 and 1999 editions of the law and a 1993 act print 65 percent.
- **Rounds and evidence.** R20. Passages MT-0001, MT-0004. Changes MT-H022, MT-H023, MT-H024.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-2001 | 40 | none | R20 65 |

### 2. Label, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** The labels did not show that the state combined block grants with reimbursement of cost.
- **How we found it.** A review of each year against the saved documents.
- **What settled it.** For 2002 to 2024 the law pays block grants on enrollment and reimburses part of high district costs. For 1995 to 2001 and 2025 the rows cite only a review file.
- **Rounds and evidence.** R19. Passages MT-0008, MT-0009, MT-0010. Changes MT-H013, MT-H014, MT-H015, MT-H016.
- **What the change log holds.** A standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2025 | Stipulated and Formula | none | R19 Hybrid |

### 3. Missing value, `realized_rate_pct`, fiscal 2011-2017, 2019-2025

- **What was wrong or missing.** The rate used in the payment was not stored.
- **How we found it.** The change records cite the final special education summaries of the state agency.
- **What settled it.** Each final summary prints a disproportionate reimbursement rate of 0.40.
- **Rounds and evidence.** R21, R22. Passages MT-0020, MT-0021, MT-0022, MT-0023. Rules US-R11, US-R21, US-R60. Changes MT-H019, MT-H020, MT-H021.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2011-2013 | blank | none | R22 40 |
| `realized_rate_pct` | 2014-2017, 2019-2025 | blank | none | R21 40 |

### 4. Wrong column, `census_pct`, `enrollment_cap_pct`, fiscal 2018-2024

- **What was wrong or missing.** Reimbursement or threshold values stood in the columns for a census share and an enrollment cap. The record says the formula type supports no census share or cap.
- **How we found it.** An earlier list had flagged the cells of 40 across three columns as ambiguous.
- **What settled it.** The record keeps 40 percent only as the share for reimbursement of excess cost.
- **Rounds and evidence.** R08. Passages MT-0010. Changes MT-H011, MT-H012.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2024 | 40 | none | R08 blank |
| `enrollment_cap_pct` | 2021-2024 | 40 | none | R08 blank |

### 5. Unsupported value removed, `high_cost_rate_pct`, fiscal 2021-2025

- **What was wrong or missing.** The column for a high cost rate held 40. The change record names a review entry and gives no reason in words.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Changes MT-H017.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2021-2025 | 40 | none | R20 blank |

### 6. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The base amount column was emptied. The reason is not recorded.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes MT-H009, MT-H010.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 1 and 293.74 | none | R07 blank |

### 7. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The count of zero was emptied. The reason is not recorded.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes MT-H018.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

## Other changes

12 of the 28 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 8, `weight_unit` 4. `value_history.csv` lists them.

## Still open

- No paid rate is stored for 1995 to 2010 or for 2018.
- The agency budget overview prints 40 percent for 2003 to 2010, but it states the formula rate in advance and not the rate paid, so the release leaves those years blank.
- The 2018 summary also prints 0.40, but it is not marked final and it says its amounts do not reflect a later reduction.
- The release stores no dollar amount for the block grants.
- The release lists no known errors for this state.
