# Mississippi: how the values were settled

Mississippi paid for special education mainly through teacher units until 2024, first one unit per approved teacher and later salary schedule value and weighted pupil counts. From 2025 a student-based formula added weights in three tiers to a base amount. Our first reading carried the base and the tier weights of the 2024 law back over earlier years. Later rounds removed them, entered the weights of the department's rule for 2012 to 2024 and restored the formula label from 1997.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MS-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | No saved document prints the funding law of these two years, so we do not say how the state paid. | `weight_unit` na |  | MS-R04 |
| 1997-2002 | The state added one teacher unit for each teacher employed in an approved program for exceptional children, with 70 percent of a unit for programs for ages three and four. Smaller programs reimbursed some costs and paid fixed appropriations. | `formula_type` Formula; `weight_unit` na | MS-0001, MS-0006, MS-0009, MS-0013, MS-0018, MS-0021, MS-0024 | MS-R04, MS-R01 |
| 2003-2011 | For each teacher in an approved program the state added the full value of the state salary schedule plus employer retirement and social security, with 70 percent for ages three and four. Reimbursement and position programs ran beside it. | `formula_type` Formula; `weight_unit` na | MS-0026, MS-0027, MS-0031 | MS-R04, MS-R02 |
| 2012-2024 | The department gave each pupil with a disability a weighted value by placement and level of support, from 1.5 to 3.0. It divided the weighted total by 18, 22 or 27 by grade to find teacher units. The units were paid on the salary schedule. | `formula_type` Formula; `max_weight_value` 3; `min_weight_value` 1.5; `n_weight_categories` 8; `primary_weight_value` 1.5; `weight_unit` multiplier; `weight_basis` total | MS-0061, MS-0062, MS-0065, MS-0074, MS-0139, MS-0140 | MS-R05 |
| 2025 | A 2024 law replaced the older program with a student-based formula. It added weights in three tiers of 0.60, 1.10 and 1.30 times a base of $6,695.34. | `formula_type` Formula; `max_weight_value` 1.3; `min_weight_value` 0.6; `n_weight_categories` 3; `primary_weight_value` 0.6; `base_perpupil_amount` 6695.34; `weight_unit` multiplier; `weight_basis` additional | MS-0124, MS-0125, MS-0126, MS-0127, MS-0142 | US-R28 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** 6,695 is the rounded student base of the 2025 law. Teacher units before 2025 were paid on the salary schedule, so no student base applied. For 1995 and 1996 there is no document at all.
- **How we found it.** A comparison of two model readings of each year.
- **What settled it.** Special education teacher units are paid on the salary schedule.
- **Rounds and evidence.** R20. Passages MS-0026, MS-0124. Rules US-R65. Changes MS-H028, MS-H029, MS-H030, MS-H031, MS-H032.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 6695 | none | R20 blank |

### 2. Wrong number, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The stored base was rounded.
- **How we found it.** A later reading of the 2024 funding act.
- **What settled it.** The 2024 law prints a student base of $6,695.34.
- **Rounds and evidence.** R20. Passages MS-0124. Rules US-R17. Changes MS-H033.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 6695 | none | R20 6695.34 |

### 3. Wrong year, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 1995-2011

- **What was wrong or missing.** 0.6 and 1.3 are the tier weights of the 2024 law. They stood in years long before that law.
- **How we found it.** A check for our paper on August 25, 2026 noted that the 2025 weight had been carried back. The values were removed after two model readings.
- **What settled it.** No saved document prints a weight schedule for these years.
- **Rounds and evidence.** R20. Passages MS-0126, MS-0127. Rules US-R10. Changes MS-H040, MS-H041, MS-H044, MS-H045, MS-H053, MS-H054.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2011 | 1.3 | none | R20 blank |
| `min_weight_value` | 1995-2011 | 0.6 | none | R20 blank |
| `primary_weight_value` | 1995-2011 | 0.6 | none | R20 blank |

### 4. Wrong year, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 2012-2024

- **What was wrong or missing.** The tier weights of the 2024 law stood where the weights of the teacher unit method belonged.
- **How we found it.** A later reading of the department's rule.
- **What settled it.** The rule's table of placement and support prints values from 1.5 to 3.0.
- **Rounds and evidence.** R20. Passages MS-0062, MS-0074, MS-0139, MS-0140. Rules MS-R05. Changes MS-H042, MS-H043, MS-H046, MS-H047, MS-H055, MS-H056.
- **What the change log holds.** A reference to a working file for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2012-2024 | 1.3 | none | R20 3 |
| `min_weight_value` | 2012-2024 | 0.6 | none | R20 1.5 |
| `primary_weight_value` | 2012-2024 | 0.6 | none | R20 1.5 |

### 5. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit named a multiplier in years that have no stored weight.
- **How we found it.** A comparison of two model readings.
- **What settled it.** A year with no stored weight takes the unit none.
- **Rounds and evidence.** R03, R20. Rules US-R04. Changes MS-H060, MS-H061, MS-H062.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2011 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2012-2025 | blank | none | R03 multiplier |

### 6. Not recorded, `n_weight_categories`, fiscal 1995-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes MS-H048.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2011 | 0 | none | R02 blank |
| `n_weight_categories` | 2012-2024 | 0 | R02 blank | R21 8 |

### 7. Missing value, `n_weight_categories`, fiscal 2012-2024

- **What was wrong or missing.** The weight schedule of these years had no count.
- **How we found it.** A later reading of the department's rule by two models.
- **What settled it.** The rule prints eight weights by placement and level of support.
- **Rounds and evidence.** R21. Passages MS-0139, MS-0140. Rules US-R05, US-R28. Changes MS-H050, MS-H051.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2012-2024 | 0 | R02 blank | R21 8 |

### 8. Definition, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** Nothing was misread. One round counted each named disability. The rule then counted each printed tier once.
- **How we found it.** A change of the counting rule.
- **What settled it.** The 2024 law prints three tiers with their own factors.
- **Rounds and evidence.** R20, R21. Passages MS-0125. Rules US-R28, US-R05. Changes MS-H049, MS-H052.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2025 | 3 | R20 13 | R21 3 |

### 9. Definition, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The amount is the mildest tier weight times the base. The change record files the step as a value error. The formula is a weight and not a set dollar amount, so the column does not apply.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The weight and the base carry the amount.
- **Rounds and evidence.** R21. Passages MS-0124, MS-0126. Rules US-R23, US-R09. Changes MS-H057.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 4017 | none | R21 blank |

### 10. Label, `weight_basis`, fiscal 2012-2025

- **What was wrong or missing.** The column that says whether a weight includes the pupil's base did not yet exist.
- **How we found it.** The column was added for all states and later filled from the records.
- **What settled it.** The teacher unit values are read as whole weights, which is an inference. The 2025 tiers add money to the base.
- **Rounds and evidence.** R20, R25. Passages MS-0139, MS-0142. Rules MS-R05, US-R50. Changes MS-H058, MS-H059.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 2012-2024 | blank | none | R25 total |
| `weight_basis` | 2025 | blank | none | R20 additional |

### 11. Definition, `formula_type`, fiscal 2025

- **What was wrong or missing.** Nothing was misread. One step named the new law Weighted. A rule then merged that class into Formula.
- **How we found it.** A check of each cell and then the merging rule.
- **What settled it.** The classes Weighted and Formula are one class.
- **Rounds and evidence.** R19, R20. Passages MS-0125. Rules US-R01. Changes MS-H034, MS-H036.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2025 | Formula | R19 Weighted | R20 Formula |

### 12. Definition, `formula_type`, fiscal 2021-2024

- **What was wrong or missing.** The change record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** The main program sets the label and the other programs of these years are smaller separate programs.
- **Rounds and evidence.** R20. Passages MS-0065. Rules US-R02. Changes MS-H035.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2021-2024 | Hybrid | none | R20 Formula |

### 13. Unsupported value removed, `formula_type`, fiscal 1995-2002

- **What was wrong or missing.** No saved document then tied a teacher funding method to these years. The label for 1997 to 2002 was put back after documents were read, so it was not wrong for those years.
- **How we found it.** A search for a record of each year.
- **What settled it.** The amended law of 1996 and the appropriation acts fund teacher units from 1997.
- **Rounds and evidence.** R21, R23, R25. Passages MS-0001, MS-0009. Rules US-R22, US-R26, MS-R04. Changes MS-H037, MS-H038, MS-H039.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | none | R21 blank |
| `formula_type` | 1997 | Formula | R21 blank | R25 Formula |
| `formula_type` | 1998-2002 | Formula | R21 blank | R23 Formula |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2025 | 3 | R20 13 | R21 3 |
| `allocation_mechanism` | 2005 | Resource-based (MAEP teacher units) | R20 Resource-based teacher units; Educable Child aid → R21 Funded units from identified pupil counts; overlays: Reimbursement of approved district special-education costs, Aid per approved staff position or program, Fixed district amounts (listing, appropriation or prior-year amount) → R23 Funded units from identified pupil counts; overlays: Reimbursement of approved district special-education costs, other special-education programs, Aid per approved staff position or program, Fixed district amounts (listing, appropriation or prior-year amount) | R25 Funded units from identified pupil counts; overlays: Reimbursement of approved district special-education costs, Aid per approved staff position or program, Fixed district amounts (listing, appropriation or prior-year amount) |
| `formula_type` | 1997 | Formula | R21 blank | R25 Formula |
| `formula_type` | 1998-2002 | Formula | R21 blank | R23 Formula |
| `formula_type` | 2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

27 of the 62 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 27. `value_history.csv` lists them.

## Still open

- No document is saved for 1995 and 1996.
- For 1997 to 2011 we read the teacher units as computed from identified pupils. This is an inference. The law pays for each teacher in an approved program, and the staffing ratios are not in a saved record.
- Many values from 2004 to 2024 are tied to their year only indirectly.
- That the values from 1.5 to 3.0 are whole weights is an inference.
- A question on the wording of the allocation description for 2003 to 2011 was left unsettled in the last review.
- The release lists no known errors for this state.
