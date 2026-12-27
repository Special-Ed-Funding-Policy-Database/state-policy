# Virginia: how the values were settled

Virginia paid for special education mainly by funding its share of the teachers that state staffing standards require, with smaller reimbursements beside them. Our first readings stored the percents of an add-on first funded in fiscal 2026 as weights in every earlier year. Later rounds removed them and entered the caseload table that sets the funded positions from 2001. The formula label changed several times as the treatment of the reimbursement programs changed.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `VA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | No saved document ties a payment method to this year. | `weight_unit` na |  |  |
| 1996 | The state paid its share of the special education teachers that the Standards of Quality require. Our reading is that the caseload limits of the time decided how many positions pupils required. No saved record shows that the budget act funded those limits. | `formula_type` Formula; `weight_unit` na | VA-0001 | VA-R04 |
| 1997-1998 | The state paid its share of the special education teachers that the Standards of Quality require, as an additional payment to each school division. It also set aside money for the state share of tuition at approved regional programs. | `formula_type` Formula; `weight_unit` na | VA-0003, VA-0005 | VA-R04 |
| 1999-2000 | The position payment continued. A regulation also reimbursed 60 percent of the hourly pay of teachers for pupils taught at home, up to a set rate. | `formula_type` Hybrid; `reimbursement_rate_pct` 60; `weight_unit` na | VA-0003, VA-0005, VA-0006, VA-0007 | VA-R02, VA-R04 |
| 2001-2009 | Positions followed a printed table of caseload limits by disability and level of service. Speech pathologists had a standard of 68 pupils from the budget act. Homebound costs were reimbursed by the local composite index. | `formula_type` Hybrid; `max_weight_value` 68; `min_weight_value` 6; `n_weight_categories` 31; `primary_weight_value` 24; `support_unit_divisor` 24; `weight_unit` divisor | VA-0012, VA-0013, VA-0014, VA-0017, VA-0066 | VA-R02, VA-R03 |
| 2010-2025 | The same structure continued with a revised caseload table of 29 entries. | `formula_type` Hybrid; `max_weight_value` 68; `min_weight_value` 6; `n_weight_categories` 29; `primary_weight_value` 24; `support_unit_divisor` 24; `weight_unit` divisor | VA-0017, VA-0031, VA-0032, VA-0033, VA-0037, VA-0067, VA-0068 | VA-R01, VA-R03 |

## What changed and why

### 1. Wrong year, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `sped_perpupil_amount`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The values described a new add-on that was first funded in fiscal 2026. They stood in years from 1995 to 2025.
- **How we found it.** A check of the 2025 budget amendment and then of the earlier years.
- **What settled it.** Virginia funded special education through required staffing. The add-on had no money in fiscal 2025 and appears in the second year of the 2024 to 2026 budget. A later round entered the staffing caseloads for 2001 to 2025.
- **Rounds and evidence.** R02, R03, R04, R14. Changes VA-H035, VA-H036, VA-H037, VA-H040, VA-H041, VA-H042, VA-H046, VA-H047 and 6 more.
- **What the change log holds.** Nothing for 14 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2000 | blank | R02 5.25 | R14 blank |
| `max_weight_value` | 2001-2014 | blank | R02 5.25 → R14 blank | R25 68 |
| `max_weight_value` | 2015-2024 | 5.25 | R14 blank | R25 68 |
| `max_weight_value` | 2025 | 5.25 | R04 blank | R25 68 |
| `min_weight_value` | 1995-2000 | blank | R02 4.75 | R14 blank |
| `min_weight_value` | 2001-2014 | blank | R02 4.75 → R14 blank | R25 6 |
| `min_weight_value` | 2015-2024 | 4.75 | R14 blank | R25 6 |
| `min_weight_value` | 2025 | 4.75 | R04 blank | R25 6 |
| `n_weight_categories` | 2015-2024 | 14 | R14 blank | R25 29 |
| `n_weight_categories` | 2025 | 2 | R04 blank | R25 29 |
| `primary_weight_value` | 1995-2000 | blank | R02 4.75 | R14 blank |
| `primary_weight_value` | 2001-2014 | blank | R02 4.75 → R14 blank | R25 24 |
| `primary_weight_value` | 2015-2024 | 4.75 | R14 blank | R25 24 |
| `primary_weight_value` | 2025 | 4.75 | R04 blank | R25 24 |
| `sped_perpupil_amount` | 2025 | 250.8 | none | R04 blank |
| `weight_unit` | 1995-2000 | blank | R03 multiplier | R14 na |
| `weight_unit` | 2001-2025 | blank | R03 multiplier → R14 na | R25 divisor |

### 2. Not recorded, `n_weight_categories`, fiscal 1995-2014

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes VA-H045.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2000 | 0 | none | R02 blank |
| `n_weight_categories` | 2001-2014 | 0 | R02 blank | R25 31 and 29 |

### 3. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `support_unit_divisor`, `weight_unit`, fiscal 2001-2025

- **What was wrong or missing.** The caseload table that sets funded positions was not stored.
- **How we found it.** A later reading of the regulations for each year.
- **What settled it.** The regulation titles the table caseload maximums as funded by the appropriation act. Reading it as the pupil schedule is an inference.
- **Rounds and evidence.** R25. Passages VA-0012, VA-0013, VA-0014, VA-0031, VA-0033, VA-0037. Rules VA-R03, US-R28. Changes VA-H038, VA-H039, VA-H043, VA-H044, VA-H048, VA-H049, VA-H050, VA-H051 and 6 more.
- **What the change log holds.** A standard note on how the value was checked for 14 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2001-2014 | blank | R02 5.25 → R14 blank | R25 68 |
| `max_weight_value` | 2015-2024 | 5.25 | R14 blank | R25 68 |
| `max_weight_value` | 2025 | 5.25 | R04 blank | R25 68 |
| `min_weight_value` | 2001-2014 | blank | R02 4.75 → R14 blank | R25 6 |
| `min_weight_value` | 2015-2024 | 4.75 | R14 blank | R25 6 |
| `min_weight_value` | 2025 | 4.75 | R04 blank | R25 6 |
| `n_weight_categories` | 2001-2014 | 0 | R02 blank | R25 31 and 29 |
| `n_weight_categories` | 2015-2024 | 14 | R14 blank | R25 29 |
| `n_weight_categories` | 2025 | 2 | R04 blank | R25 29 |
| `primary_weight_value` | 2001-2014 | blank | R02 4.75 → R14 blank | R25 24 |
| `primary_weight_value` | 2015-2024 | 4.75 | R14 blank | R25 24 |
| `primary_weight_value` | 2025 | 4.75 | R04 blank | R25 24 |
| `support_unit_divisor` | 2001-2025 | blank | none | R25 24 |
| `weight_unit` | 2001-2025 | blank | R03 multiplier → R14 na | R25 divisor |

### 4. Missing value, `reimbursement_rate_pct`, fiscal 1999-2000

- **What was wrong or missing.** The state share of the homebound reimbursement was absent.
- **How we found it.** A later reading of the saved records.
- **What settled it.** A 1993 regulation reimburses 60 percent of eligible hourly teacher cost. That it applied in these years is an inference.
- **Rounds and evidence.** R25. Passages VA-0007. Rules VA-R02, US-R12. Changes VA-H057.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1999-2000 | blank | none | R25 60 |

### 5. Unsupported value removed, `formula_type`, fiscal 1995-1996

- **What was wrong or missing.** No payment record was tied to 1995 and 1996. The label for 1996 was put back after documents were read, so it was not wrong for that year.
- **How we found it.** A search for a record of each year.
- **What settled it.** A 1996 act names the special education payment among those received in 1995-96.
- **Rounds and evidence.** R21, R23. Rules US-R22, US-R26, VA-R04. Changes VA-H027, VA-H031.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Formula | none | R21 blank |
| `formula_type` | 1996 | Formula | R21 blank | R23 Formula |

### 6. Label, `formula_type`, fiscal 1997-2025

- **What was wrong or missing.** The label depends on whether a reimbursement program counts beside the positions as a main program. Successive rounds answered this differently. The last one counts the homebound reimbursement, funded on record from 1999.
- **How we found it.** Repeated recomputation of the label from the programs recorded for each year.
- **What settled it.** Positions are funded by formula and homebound cost is reimbursed, and the two classes together make a year Hybrid.
- **Rounds and evidence.** R20, R21, R24, R25. Passages VA-0006, VA-0007, VA-0017. Rules US-R02, US-R27, VA-R02, VA-R04. Changes VA-H022, VA-H023, VA-H025, VA-H026, VA-H028, VA-H030, VA-H032, VA-H033 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997-1998 | Formula | R20 Hybrid | R21 Formula |
| `formula_type` | 1999-2000, 2006 | Formula | R20 Hybrid and Categorical → R21 Formula | R25 Hybrid |
| `formula_type` | 2001-2005 | Formula | none | R25 Hybrid |
| `formula_type` | 2007-2022, 2024 | Formula | none | R24 Hybrid |
| `formula_type` | 2023, 2025 | Formula | R20 Hybrid → R21 Formula | R24 Hybrid |

### 7. Wrong number, `formula_type`, fiscal 2006

- **What was wrong or missing.** One step read the year's clause as categorical staff aid. The payment is the same caseload-based position payment as in other years. The later step to Hybrid is listed with the other years.
- **How we found it.** A comparison with the neighboring years.
- **What settled it.** Years with the same programs take the same label.
- **Rounds and evidence.** R20, R21. Passages VA-0017, VA-0020. Rules US-R27, US-R02. Changes VA-H024, VA-H029.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2006 | Formula | R20 Categorical → R21 Formula | R25 Hybrid |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996 | Formula | R21 blank | R23 Formula |
| `formula_type` | 1997-1998 | Formula | R20 Hybrid | R21 Formula |
| `formula_type` | 1999-2000, 2006 | Formula | R20 Hybrid and Categorical → R21 Formula | R25 Hybrid |
| `formula_type` | 2023, 2025 | Formula | R20 Hybrid → R21 Formula | R24 Hybrid |

## Other changes

21 of the 64 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 21. `value_history.csv` lists them.

## Still open

- No formula type is stored for 1995.
- That the caseload table is the pupil schedule and that positions followed caseloads before 2001 are inferred readings.
- The 60 percent homebound share for 1999 and 2000 is inferred from an older regulation. The paid share is not known.
- A late version listed a payment for education in jails for 2001 to 2002 as not stored.
- Most values of the caseload table are tied to their year only indirectly.
- The release lists no known errors for this state.
