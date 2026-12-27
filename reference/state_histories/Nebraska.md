# Nebraska: how the values were settled

Nebraska repaid part of each district allowable special education cost, at ninety percent in the mid 1990s, then at a pro rata share set by the appropriation and at 80 percent in 2024. Our first reading carried a rate of 57 percent over every year. Later rounds entered the printed 90 and 80, emptied the years where the law set no percentage and stored the paid shares in their own column.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NE-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state reimbursed districts for special education costs. For school year 1994-95 it paid ninety percent of allowable excess cost and the same share of transportation. The law then moved to a pro rata payment from the appropriation. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 90; `secondary_rate_pct` 90, blank in other years; `weight_unit` na | NE-0004, NE-0052, NE-0007, NE-0003 | NE-R01, NE-R02 |
| 1997-2013 | The state paid a pro rata share of allowable costs from the appropriation, in the year after the cost. The law printed no percentage. A separate transportation payment was also pro rata, and grants covered programs for children under five. | `formula_type` Cost reimbursement; `realized_rate_pct` 9 values from 51 to 68.67, blank in other years; `weight_unit` na | NE-0015, NE-0019, NE-0020, NE-0029, NE-0032, NE-0034 | NE-R02, NE-R03, NE-R07, NE-R05 |
| 2014-2023 | The same pro rata design continued. | `formula_type` Cost reimbursement; `realized_rate_pct` 4 values from 45.25 to 57, blank in other years; `weight_unit` na | NE-0030, NE-0037, NE-0042, NE-0044, NE-0046 | NE-R04, US-R11 |
| 2024 | A 2023 law raised the reimbursement to 80 percent of allowable excess cost with money from an education fund. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 80; `weight_unit` na | NE-0047, NE-0049 | US-R11 |
| 2025 | A 2025 law replaced the fixed 80 percent with a pro rata payment from May 21, 2025. | `formula_type` Cost reimbursement; `weight_unit` na | NE-0051 | NE-R06 |

## What changed and why

### 1. Wrong number, `reimbursement_rate_pct`, fiscal 1995-1996

- **What was wrong or missing.** The law for these years printed ninety percent. Why 57 was first stored is not recorded.
- **How we found it.** Readers found the printed share in the 1995 act. Two readers found it for 1996 and one for 1995.
- **What settled it.** The 1995 act pays ninety percent of allowable excess cost.
- **Rounds and evidence.** R20. Passages NE-0004, NE-0052. Changes NE-H038, NE-H039.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-1996 | 57 | none | R20 90 |

### 2. Unsupported value removed, `reimbursement_rate_pct`, fiscal 1997-2023

- **What was wrong or missing.** No saved text prints 57 as a share set by law. The law paid a pro rata amount from the appropriation. The agency paid rates were moved to the column for paid shares.
- **How we found it.** A review of each year for a printed percentage.
- **What settled it.** A column for the share set by law is blank when the law sets no percentage.
- **Rounds and evidence.** R20. Passages NE-0015, NE-0027, NE-0030. Rules US-R11. Changes NE-H040, NE-H041, NE-H042, NE-H043, NE-H044, NE-H045, NE-H046.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1997-2023 | 57 | none | R20 blank |

### 3. Wrong number, `reimbursement_rate_pct`, fiscal 2024

- **What was wrong or missing.** The 2023 law set 80 percent for the payment of this year.
- **How we found it.** Two readers found the printed share.
- **What settled it.** The 2023 law that raised reimbursement to 80 percent.
- **Rounds and evidence.** R20. Passages NE-0047. Changes NE-H047.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2024 | 57 | none | R20 80 |

### 4. Wrong year, `reimbursement_rate_pct`, fiscal 2025

- **What was wrong or missing.** A 2025 law struck the 80 percent and inserted a pro rata payment during the year. The record marks the stored 80 as a value error, although the 80 did operate for part of the year.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** The rule that a year takes the law in effect for it, read with the May 2025 effective date.
- **Rounds and evidence.** R25. Passages NE-0051. Rules NE-R06, US-R11. Changes NE-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2025 | 80 | none | R25 blank |

### 5. Missing value, `realized_rate_pct`, fiscal 2004-2014, 2019-2021

- **What was wrong or missing.** The paid share was not stored. The older years are paid one year after the school year in the agency table.
- **How we found it.** Searches of agency worksheets, board memos and yearly allocation memos.
- **What settled it.** The agency statements of the rate it paid.
- **Rounds and evidence.** R20, R23, R28. Passages NE-0019, NE-0020, NE-0024, NE-0026, NE-0029, NE-0032, NE-0034, NE-0037, NE-0044, NE-0045, NE-0046. Rules NE-R04, NE-R05, NE-R07. Changes NE-H022, NE-H023, NE-H024, NE-H025, NE-H026, NE-H027, NE-H029, NE-H030 and 6 more.
- **What the change log holds.** A reason in words or a quotation for 10 changes and nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2004-2007 | blank | none | R28 4 values from 64.01 to 68.67 |
| `realized_rate_pct` | 2008-2013 | blank | none | R20 5 values from 51 to 61 |
| `realized_rate_pct` | 2014, 2019-2021 | blank | none | R23 4 values from 45.25 to 57 |

### 6. Wrong column, `realized_rate_pct`, fiscal 2024

- **What was wrong or missing.** The 80 percent share set by law was first entered as the paid share. It was then removed because it is not a printed paid rate.
- **How we found it.** A later reading of the saved records for the state.
- **What settled it.** The paid column holds only a rate that a record shows as paid.
- **Rounds and evidence.** R21, R25. Passages NE-0049. Rules US-R60. Changes NE-H028, NE-H033.
- **What the change log holds.** A standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2024 | blank | R21 80 | R25 blank |

### 7. Missing value, `secondary_rate_pct`, fiscal 1995

- **What was wrong or missing.** The transportation share was not stored. The saved text of the act was damaged and an automatic check could not read the word.
- **How we found it.** A search of the acts and a look at the page image.
- **What settled it.** The 1995 act pays ninety percent of transportation cost before 1995-96.
- **Rounds and evidence.** R21. Passages NE-0003. Rules NE-R01, NE-R02. Changes NE-H049.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995 | blank | none | R21 90 |

### 8. Label, `formula_type`, fiscal 2021-2024

- **What was wrong or missing.** A repayment of cost had been labeled a formula.
- **How we found it.** Readers of the saved law checked the years.
- **What settled it.** The law reimburses a share of allowable cost.
- **Rounds and evidence.** R19. Passages NE-0042, NE-0047. Changes NE-H020.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2021-2024 | Formula | none | R19 Cost reimbursement |

### 9. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The count of zero was emptied. The reason is not recorded.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes NE-H021.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

## Other changes

22 of the 52 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 19, `weight_unit` 3. `value_history.csv` lists them.

## Still open

- No paid share is stored for 1995 to 2003, 2015 to 2018 and 2022 to 2025.
- The year of several memo rates is taken from the label the memo prints. The record does not show whether the label is the year of the cost or of payment.
- The 2012 rate of 51 is approximate. A legislative note gives 54.
- A memo of 2018 and a memo of 2019 give different rates for 2017-18, and neither was stored.
- The release lists no known errors for this state.
