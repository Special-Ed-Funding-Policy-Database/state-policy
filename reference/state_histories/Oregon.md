# Oregon: how the values were settled

Oregon paid through an added weight of 1.0 for each special education pupil in its state school fund, up to 11 percent of enrollment without approval, and from 2004 also reimbursed very high costs. Our first reading put the figure 11 in the reimbursement rate column and applied the formula to 1995, when grants repeated the year before. Later rounds moved the cap, entered the base of 4,500 dollars and the high cost terms, and added the paid share of high cost claims. A change of year convention then moved many paid shares one year earlier.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `OR-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | Each district's general purpose and transportation grant equaled its grant of the year before, adjusted by one funding percentage. | `formula_type` Stipulated; `weight_unit` na | OR-0011 |  |
| 1996-2003 | Special education pupils counted with an added weight of 1.0 in the state school fund, up to 11 percent of a district's pupils without approval. The target amount per weighted pupil was 4,500 dollars before a funding ratio. | `formula_type` Formula; `max_weight_value` 1; `min_weight_value` 1; `n_weight_categories` 1; `primary_weight_value` 1; `base_perpupil_amount` 4500; `enrollment_cap_pct` 11; `weight_unit` multiplier; `weight_basis` additional | OR-0012, OR-0023, OR-0032 |  |
| 2004-2007 | The weight continued and a high cost disability account paid approved costs above 25,000 dollars, then above 30,000 dollars from 2006, prorated when the account was short. | `formula_type` Formula; `max_weight_value` 1; `min_weight_value` 1; `n_weight_categories` 1; `primary_weight_value` 1; `high_cost_threshold` 25000 and 30000; `base_perpupil_amount` 4500; `enrollment_cap_pct` 11; `high_cost_rate_pct` 100; `realized_rate_pct` 4 values from 60 to 77.98; `weight_unit` multiplier; `weight_basis` additional | OR-0051, OR-0054, OR-0060, OR-0062 | OR-R01, OR-R02 |
| 2008-2025 | The weight and the high cost grant continued. From 2015 the state also paid for educational services at pediatric nursing facilities. The share of high cost claims actually paid ranged from 76 to about 25 percent. | `formula_type` Formula; `max_weight_value` 1; `min_weight_value` 1; `n_weight_categories` 1; `primary_weight_value` 1; `high_cost_threshold` 30000; `base_perpupil_amount` 4500; `enrollment_cap_pct` 11; `secondary_rate_pct` 100, blank in other years; `high_cost_rate_pct` 100; `realized_rate_pct` 18 values from 25.1949647 to 76; `weight_unit` multiplier; `weight_basis` additional | OR-0067, OR-0077, OR-0079, OR-0110 | OR-R02, OR-R03 |

## What changed and why

### 1. Wrong column, `enrollment_cap_pct`, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The figure 11 is the percent limit on the special education count and not a rate of reimbursement.
- **How we found it.** Not recorded
- **What settled it.** The law applies the extra weight up to 11 percent of a district's pupils without further approval.
- **Rounds and evidence.** R02. Passages OR-0012. Changes OR-H091, OR-H034.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2015-2017 | blank | none | R02 11 |
| `reimbursement_rate_pct` | 1995-2025 | 11 | none | R02 blank |

### 2. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes OR-H016.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995 | 30 | none | R07 blank |
| `base_perpupil_amount` | 1996-2024 | 30 | R07 blank | R21 4500 |

### 3. Missing value, `base_perpupil_amount`, fiscal 1996-2024

- **What was wrong or missing.** The base amount that the weights multiply was absent.
- **How we found it.** A search of saved records.
- **What settled it.** The law prints a statewide target of 4,500 dollars per weighted pupil, and agency estimate sheets use the same figure.
- **Rounds and evidence.** R21. Passages OR-0023, OR-0032, OR-0050, OR-0097. Rules US-R08, US-R10. Changes OR-H017, OR-H018, OR-H019, OR-H020, OR-H021, OR-H022, OR-H023, OR-H024 and 9 more.
- **What the change log holds.** A reason in words or a quotation for 17 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1996-2024 | 30 | R07 blank | R21 4500 |

### 4. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure is the base that weights multiply and not a special education amount. The record files it as a value error.
- **How we found it.** A sweep of which columns apply in each year.
- **What settled it.** A weighted year takes no flat special education amount.
- **Rounds and evidence.** R21. Passages OR-0111. Rules US-R23, US-R09. Changes OR-H094.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 4500 | none | R21 blank |

### 5. Wrong year, `enrollment_cap_pct`, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_basis`, `weight_unit`, fiscal 1995

- **What was wrong or missing.** The formula of later years had been applied to 1995. The law set each 1994-95 grant equal to the grant of the year before, adjusted by one percentage.
- **How we found it.** A reading of the 1993 law.
- **What settled it.** An earlier grant times a uniform factor is a stipulated amount and has no pupil schedule.
- **Rounds and evidence.** R21. Passages OR-0011. Rules US-R14, US-R38, US-R02. Changes OR-H035, OR-H036, OR-H053, OR-H054, OR-H055, OR-H056, OR-H096, OR-H098.
- **What the change log holds.** A reason in words or a quotation for 7 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 1995 | 11 | none | R21 blank |
| `formula_type` | 1995 | Formula | none | R21 Stipulated |
| `max_weight_value` | 1995 | 1 | none | R21 blank |
| `min_weight_value` | 1995 | 1 | none | R21 blank |
| `n_weight_categories` | 1995 | 1 | none | R21 blank |
| `primary_weight_value` | 1995 | 1 | none | R21 blank |
| `weight_basis` | 1995 | blank | R20 additional | R21 blank |
| `weight_unit` | 1995 | blank | R03 multiplier | R21 na |

### 6. Unsupported value removed, `high_cost_threshold`, fiscal 2001-2003

- **What was wrong or missing.** No saved record keyed to these years prints the stored threshold of 30,000 dollars. The 1999 and 2001 editions of the law have no high cost account and no threshold. The 25,000 dollar provision appears only in the 2003 edition.
- **How we found it.** A rule that removes a figure no record of the year prints.
- **What settled it.** The editions of the law for 1999 and 2001 governed these years.
- **Rounds and evidence.** R20. Changes OR-H047.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2001-2003 | 30000 | none | R20 blank |

### 7. Wrong number, `high_cost_threshold`, fiscal 2004-2005

- **What was wrong or missing.** The stored threshold was the later figure.
- **How we found it.** Two separate readings of the saved records.
- **What settled it.** The 2003 law and the agency estimate sheet give 25,000 dollars for this biennium.
- **Rounds and evidence.** R20. Passages OR-0051, OR-0054. Changes OR-H048.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2004-2005 | 30000 | none | R20 25000 |

### 8. Missing value, `high_cost_threshold`, fiscal 2015-2017, 2021-2025

- **What was wrong or missing.** The threshold was absent.
- **How we found it.** A search of saved records and a matched pair of law editions for 2025.
- **What settled it.** The law pays approved costs above 30,000 dollars.
- **Rounds and evidence.** R20, R21. Passages OR-0066, OR-0067. Rules US-R13, US-R53. Changes OR-H049, OR-H050, OR-H051, OR-H052.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2015-2017 | blank | none | R21 30000 |
| `high_cost_threshold` | 2021-2025 | blank | none | R20 30000 |

### 9. Wrong number, `high_cost_rate_pct`, fiscal 2021-2025

- **What was wrong or missing.** Our reading is that the 11 was the percent cap on the count. The record gives no source for 40. The share above the threshold is the whole approved excess before any proration.
- **How we found it.** A check of the stored share against the law.
- **What settled it.** The law pays approved costs minus 30,000 dollars and prorates only when the account is short.
- **Rounds and evidence.** R20. Passages OR-0067. Rules US-R11. Changes OR-H037, OR-H038.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2021-2025 | 11 and 40 | none | R20 100 |

### 10. Missing value, `high_cost_rate_pct`, fiscal 2004-2020

- **What was wrong or missing.** The share above the threshold was absent.
- **How we found it.** A search of saved records.
- **What settled it.** The laws of 2003 and 2005 and later editions pay the cost above the threshold.
- **Rounds and evidence.** R21. Passages OR-0051, OR-0060, OR-0067. Rules US-R11, US-R12. Changes OR-H039, OR-H040, OR-H041, OR-H042, OR-H043, OR-H044, OR-H045, OR-H046.
- **What the change log holds.** A reason in words or a quotation for 8 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2004-2020 | blank | none | R21 100 |

### 11. Missing value, `secondary_rate_pct`, fiscal 2015-2025

- **What was wrong or missing.** The second rate was absent. Our first fill for 2016 to 2025 took the share of the high cost program. A later ruling made the account for pupils in pediatric nursing facilities the second program and kept the value of 100. The year 2015 had been marked as not applicable.
- **How we found it.** A further reading of saved records.
- **What settled it.** A 2014 law makes the education department responsible for those students from 2014-15.
- **Rounds and evidence.** R24, R25. Passages OR-0079. Rules OR-R03, US-R62. Changes OR-H092, OR-H093.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 2015 | blank | none | R25 100 |
| `secondary_rate_pct` | 2016-2025 | blank | none | R24 100 |

### 12. Missing value, `realized_rate_pct`, fiscal 2004-2025

- **What was wrong or missing.** The paid share of the high cost grant was absent.
- **How we found it.** Searches and later readings of agency worksheets and legislative histories.
- **What settled it.** The agency worksheets print the factor applied to each grant for most years. A legislative history prints it for 2004 and 2005 and an agency rate table prints it for 2006.
- **Rounds and evidence.** R21, R24, R25. Passages OR-0062, OR-0110, OR-0142. Rules US-R60, US-R67, US-R68. Changes OR-H057, OR-H058, OR-H059, OR-H060, OR-H061, OR-H062, OR-H063, OR-H064 and 14 more.
- **What the change log holds.** A reason in words or a quotation for 21 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2004-2008, 2016-2019, 2024 | blank | none | R25 10 values from 32.2140273 to 77.98 |
| `realized_rate_pct` | 2009-2015, 2020-2022, 2025 | blank | R24 11 values from 32.21402728 to 75.99375471 | R25 11 values from 25.1949647 to 62.72 |
| `realized_rate_pct` | 2023 | blank | R21 41 | R25 40.7579774 |

### 13. Definition, `realized_rate_pct`, fiscal 2009-2015, 2020-2022, 2025

- **What was wrong or missing.** Each factor had stood one year after the grant year, because it was keyed to the year of reconciliation payment. The record files this as a change of convention and not as a misreading.
- **How we found it.** A later reading of the worksheets and the payment cycle.
- **What settled it.** A state exception stores each factor under the grant year printed on the worksheet, and the common factor with the most printed decimals.
- **Rounds and evidence.** R25. Passages OR-0068, OR-0098, OR-0110. Rules OR-R01, OR-R02, US-R71. Changes OR-H074, OR-H075, OR-H076, OR-H077, OR-H078, OR-H079, OR-H080, OR-H085 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 11 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2009-2015, 2020-2022, 2025 | blank | R24 11 values from 32.21402728 to 75.99375471 | R25 11 values from 25.1949647 to 62.72 |

### 14. Wrong number, `realized_rate_pct`, fiscal 2023

- **What was wrong or missing.** The stored figure was an approximate print. The record files the change as a fix of process.
- **How we found it.** A further reading of the worksheet.
- **What settled it.** The exact final agency factor is preferred to an approximate figure of about 41 percent.
- **Rounds and evidence.** R25. Passages OR-0105. Rules OR-R02. Changes OR-H088.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2023 | blank | R21 41 | R25 40.7579774 |

## Other changes

17 of the 98 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 15, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The amount for a mild pupil above the 11 percent cap is not established.
- The threshold is blank for 2001 to 2003 because no record of those years prints it.
- The paid share is stored by grant year under a state exception that can be overridden.
- A known defect of release 1.2.10 is that a program row for 2004 to 2017 was flagged unclear or not funded although a saved line prints an amount.
- The release lists no known errors for this state.
