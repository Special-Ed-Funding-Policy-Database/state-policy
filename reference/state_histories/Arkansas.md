# Arkansas: how the values were settled

Arkansas weighted special education pupils by service setting in 1995 and 1996, then paid for special education through line items and, from 2005, through a foundation matrix based on total enrollment, with a high-cost fund beside it. Our first reading held no allocation for the early years and stray figures of 15 and 100 in dollar columns. Later rounds entered the early weights, filled the terms and paid shares of the high-cost fund and relabelled the formula type several times.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `AR-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state aid formula added weights for special education pupils by the setting in which they were served, from 0.40 for itinerant service to 2.35 for a special day school. Residential treatment had its own set-aside, and other line items ran beside it. | `formula_type` Formula; `max_weight_value` 2.35; `min_weight_value` 0.4; `n_weight_categories` 6; `primary_weight_value` 0.4; `weight_unit` multiplier; `weight_basis` additional | AR-0004, AR-0007, AR-0008, AR-0138 | US-R44, US-R45 |
| 1997-2004 | The state appropriated named line items for special education services, early childhood programs and residential centers, and paid part of the cost of catastrophic cases. A rule also required districts to spend a set amount on special education. | `weight_unit` na | AR-0009, AR-0016, AR-0020, AR-0021, AR-0035 | AR-R04, AR-R05, AR-R07 |
| 2005-2019 | Special education teachers were funded inside the foundation matrix at 2.9 teachers for every 500 pupils of all kinds. For an eligible case a catastrophic fund paid the first 15,000 dollars, 80 percent of costs above that up to 50,000 and 50 percent from there to 100,000, subject to proration. | `formula_type` Census-based; `high_cost_threshold` 15000; `high_cost_rate_pct` 80; `realized_rate_pct` 5 values from 36.8183 to 47.894, blank in other years; `weight_unit` na | AR-0036, AR-0037, AR-0072, AR-0146 | US-R34 |
| 2020-2025 | The matrix continued. The high-cost fund paid 100 percent of costs above $15,000 up to $65,000 and 80 percent above that up to a cap, subject to proration. | `formula_type` Census-based; `high_cost_threshold` 15000; `high_cost_rate_pct` 100; `realized_rate_pct` 6 values from 58.1 to 83.69; `weight_unit` na | AR-0118, AR-0121, AR-0131, AR-0132, AR-0133 | US-R34, US-R11 |

## What changed and why

### 1. Missing value, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_basis`, `weight_unit`, fiscal 1995-1996

- **What was wrong or missing.** The first reading missed the add-on weights of the school aid formula.
- **How we found it.** A later comparison of two model readings.
- **What settled it.** A 1989 law, carried into the 1993 code, adds weights by service setting.
- **Rounds and evidence.** R20. Passages AR-0004, AR-0007, AR-0138. Rules US-R44. Changes AR-H056, AR-H072, AR-H073, AR-H075, AR-H076, AR-H078, AR-H080, AR-H081 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 9 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | No separate SPED allocation | none | R20 Formula |
| `max_weight_value` | 1995-1996 | blank | R20 3.1 | R21 2.35 |
| `min_weight_value` | 1995-1996 | blank | none | R20 0.4 |
| `n_weight_categories` | 1995-1996 | blank | R20 7 | R21 6 |
| `primary_weight_value` | 1995-1996 | blank | none | R20 0.4 |
| `weight_basis` | 1995-1996 | blank | none | R20 additional |
| `weight_unit` | 1995-1996 | blank | R03 na | R20 multiplier |

### 2. Definition, `max_weight_value`, `n_weight_categories`, fiscal 1995-1996

- **What was wrong or missing.** Nothing was misread. The residential weight of 3.1 belongs to a set-aside program and not to the main schedule.
- **How we found it.** A change of definition applied to all states.
- **What settled it.** Entries for pupils placed outside district programs do not belong to the main pupil schedule.
- **Rounds and evidence.** R21. Passages AR-0007, AR-0008. Rules US-R34, US-R44, US-R45. Changes AR-H074, AR-H079.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1996 | blank | R20 3.1 | R21 2.35 |
| `n_weight_categories` | 1995-1996 | blank | R20 7 | R21 6 |

### 3. Unsupported value removed, `formula_type`, fiscal 1997-2004

- **What was wrong or missing.** The state did fund special education in these years. Several rounds typed the years as categorical or as high-cost reimbursement. The main line of money prints no method of distribution, so no type can be computed.
- **How we found it.** Repeated readings of the appropriation acts.
- **What settled it.** The appropriation line for special education services is the main program and no saved record prints how it was distributed.
- **Rounds and evidence.** R19, R21, R25. Passages AR-0009, AR-0021. Rules US-R26, AR-R04, AR-R07. Changes AR-H047, AR-H048, AR-H049, AR-H059, AR-H060, AR-H061, AR-H062, AR-H063 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997, 2002 | No separate SPED allocation | R19 Categorical | R21 blank |
| `formula_type` | 1998, 2000-2001 | No separate SPED allocation | R19 Categorical → R21 High-cost reimbursement | R25 blank |
| `formula_type` | 1999 | No separate SPED allocation | R21 High-cost reimbursement | R25 blank |
| `formula_type` | 2003-2004 | No separate SPED allocation and Stipulated | R19 High-cost reimbursement | R25 blank |

### 4. Definition, `formula_type`, fiscal 2004-2025

- **What was wrong or missing.** The earlier labels did not describe the main money, which comes through a matrix based on all pupils. One step also let the high-cost fund set or mix the label.
- **How we found it.** Successive checks of each year against the sources.
- **What settled it.** The matrix funds special education teachers by total enrollment, and a high-cost program on top does not change the type.
- **Rounds and evidence.** R19, R20, R21. Passages AR-0072, AR-0121, AR-0146. Rules US-R02, US-R27. Changes AR-H050, AR-H051, AR-H052, AR-H053, AR-H054, AR-H055, AR-H057, AR-H058 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 6 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2004 | Stipulated | R19 High-cost reimbursement | R25 blank |
| `formula_type` | 2005-2024 | Stipulated and Formula | R19 High-cost reimbursement and Hybrid | R20 Census-based |
| `formula_type` | 2025 | Stipulated | R19 Hybrid | R21 Census-based |

### 5. Wrong unit, `base_perpupil_amount`, fiscal 1995-2024

- **What was wrong or missing.** 15 could not be a dollar amount per pupil.
- **How we found it.** A review of base amounts across states.
- **What settled it.** A base per pupil is a dollar amount.
- **Rounds and evidence.** R07. Rules US-R16. Changes AR-H044.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2024 | 15 | none | R07 blank |

### 6. Wrong unit, `high_cost_threshold`, fiscal 2021-2024

- **What was wrong or missing.** 100 was not a dollar threshold.
- **How we found it.** An audit of the database.
- **What settled it.** The program's threshold is a dollar amount.
- **Rounds and evidence.** R08. Passages AR-0118. Changes AR-H069.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2021-2024 | 100 | R08 blank | R21 15000 |

### 7. Unsupported value removed, `enrollment_cap_pct`, fiscal 1995-2003

- **What was wrong or missing.** The change record gives no reason. A note for our paper describes 12.5 percent as a limit inside the rule on required district spending and not as state money.
- **How we found it.** A later comparison of two model readings.
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Rules US-R15. Changes AR-H046.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 1995-2003 | 12.5 | none | R20 blank |

### 8. Not recorded, `n_weight_categories`, fiscal 2004-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes AR-H077.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2004-2025 | 0 | none | R02 blank |

### 9. Definition, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** 7,771 is the foundation amount for 2024-25. It is not misread. No special education weight multiplies it, so it is not a special education base. The change record files the step as a value error.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The base column applies only where a weight multiplies it.
- **Rounds and evidence.** R21. Passages AR-0137. Rules US-R23, US-R08. Changes AR-H045.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 7771 | none | R21 blank |

### 10. Missing value, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 2005-2025

- **What was wrong or missing.** The terms of the high-cost program were absent.
- **How we found it.** A search of the saved records.
- **What settled it.** The department's rules and guidance print the threshold and the shares.
- **Rounds and evidence.** R21. Passages AR-0036, AR-0037, AR-0118, AR-0133. Rules US-R13, US-R33. Changes AR-H066, AR-H067, AR-H068, AR-H070, AR-H071.
- **What the change log holds.** A reason in words or a quotation for 5 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2005-2025 | blank | none | R21 80 and 100 |
| `high_cost_threshold` | 2005-2020 | blank | none | R21 15000 |
| `high_cost_threshold` | 2021-2024 | 100 | R08 blank | R21 15000 |

### 11. Missing value, `realized_rate_pct`, fiscal 2015-2025

- **What was wrong or missing.** The paid shares were absent.
- **How we found it.** A search of the saved records.
- **What settled it.** Legislative research reports print the paid share of each year.
- **Rounds and evidence.** R21, R22. Passages AR-0085, AR-0088, AR-0100, AR-0112, AR-0125, AR-0131. Rules US-R11, US-R60. Changes AR-H082, AR-H083, AR-H084, AR-H085, AR-H086, AR-H087, AR-H088, AR-H089 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 9 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2015-2023 | blank | none | R21 9 values from 36.8183 to 83.69 |
| `realized_rate_pct` | 2024-2025 | blank | none | R22 64.8 and 58.1 |

### 12. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit named a multiplier in years with no stored weight.
- **How we found it.** A check of each cell and then the retirement of a special code for categorical years.
- **What settled it.** The unit describes the stored minimum and maximum weights.
- **Rounds and evidence.** R03, R19, R20. Rules US-R04. Changes AR-H094, AR-H095, AR-H096, AR-H097, AR-H098, AR-H099, AR-H100, AR-H102.
- **What the change log holds.** A standard note on how the value was checked for 5 changes, a reference to a working file for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1996 | blank | R03 na | R20 multiplier |
| `weight_unit` | 1997, 2003 | blank | none | R03 na |
| `weight_unit` | 1998-2002 | blank | R03 na → R19 na_categorical | R20 na |
| `weight_unit` | 2004-2025 | blank | R03 multiplier | R19 na |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1998-2002 | blank | R03 na → R19 na_categorical | R20 na |

## Other changes

43 of the 102 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 43. `value_history.csv` lists them.

## Still open

- No formula type is stored for 1997 to 2004 and most program terms of those years have no document.
- The high-cost threshold before 2005 is not stored. A later report gives $30,000. The readers split between that amount and a blank.
- For 2023 one edition of a study prints a paid share of 65.6 and the release holds 65.7.
- The 1995 and 1996 weights are tied to those years only indirectly.
- The release lists no known errors for this state.
