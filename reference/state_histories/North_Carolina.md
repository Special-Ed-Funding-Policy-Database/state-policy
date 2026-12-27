# North Carolina: how the values were settled

North Carolina paid a flat amount for each child with a disability, up to a capped share of average daily membership, through the whole period. Our first reading stored one cap history that was wrong after 2004, carried one per-child figure across ten years and held it in the base amount column. An August 2026 correction replaced the cap series. Later rounds moved the amount to the per-child column and filled it for each year from the budget acts and department documents.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NC-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state paid a flat amount for each child up to 12.5 percent of average daily membership. It paid a much smaller amount for each child above that share. | `formula_type` Categorical; `max_weight_value` 1956.52 and 2040.63; `min_weight_value` 418.76 and 427.35; `n_weight_categories` 2; `sped_perpupil_amount` 1956.52 and 2040.63; `enrollment_cap_pct` 12.5; `weight_unit` dollar_tier | NC-0001, NC-0002, NC-0003, NC-0004 | US-R09, US-R43 |
| 1997-2017 | The state paid one flat amount for each child up to 12.5 percent of average daily membership. From 2005 the records also show smaller programs beside it, such as repayment for group home placements. | `formula_type` Categorical; `max_weight_value` 21 values from 2059.14 to 3985.53; `min_weight_value` 21 values from 2059.14 to 3985.53; `n_weight_categories` 1; `sped_perpupil_amount` 21 values from 2059.14 to 3985.53; `enrollment_cap_pct` 12.5; `weight_unit` dollar_tier | NC-0005, NC-0009, NC-0016, NC-0023, NC-0063, NC-0066, NC-0069, NC-0072 | NC-R01, US-R02 |
| 2018-2021 | The same per-child grant applied with the limit at 12.75 percent. | `formula_type` Categorical; `max_weight_value` 4 values from 4125.27 to 4549.88; `min_weight_value` 4 values from 4125.27 to 4549.88; `n_weight_categories` 1; `sped_perpupil_amount` 4 values from 4125.27 to 4549.88; `enrollment_cap_pct` 12.75; `weight_unit` dollar_tier | NC-0075, NC-0078, NC-0083, NC-0092, NC-0082 | NC-R01 |
| 2022-2025 | The same grant applied with the limit at 13 percent. From 2025 the child count date moved from April to December. | `formula_type` Categorical; `max_weight_value` 3 values from 4600 to 5365.09; `min_weight_value` 3 values from 4600 to 5365.09; `n_weight_categories` 1; `sped_perpupil_amount` 3 values from 4600 to 5365.09; `enrollment_cap_pct` 13; `weight_unit` dollar_tier | NC-0096, NC-0102, NC-0109, NC-0111, NC-0113, NC-0115 | NC-R01, US-R10 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The 2024 figure had been carried into 2025.
- **How we found it.** A later round of checks on the 2025 values.
- **What settled it.** The department's initial allotment figure for 2025.
- **Rounds and evidence.** R05. Passages NC-0111. Changes NC-H013.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 5309 | R05 5365.09 | R20 blank |

### 2. Wrong year, `base_perpupil_amount`, fiscal 2014-2020, 2022-2024

- **What was wrong or missing.** One figure stood in ten years. The department prints a different factor for most years.
- **How we found it.** A repair list drawn up in September 2026 and checked page by page.
- **What settled it.** The department's budget highlights printed a factor for each year. Later rounds took these out of the base column. The special education column now holds amounts that differ from the highlight factors in several years.
- **Rounds and evidence.** R14. Changes NC-H014, NC-H015, NC-H016, NC-H017, NC-H018, NC-H019, NC-H020, NC-H021 and 2 more.
- **What the change log holds.** Nothing for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2014 | blank | R14 3761.75 | R21 blank |
| `base_perpupil_amount` | 2015-2020, 2022-2023 | 4549.88 | R14 8 values from 3926.97 to 5275.72 | R20 blank |
| `base_perpupil_amount` | 2024 | 4549.88 | R14 5309.31 | R21 blank |

### 3. Wrong column, `base_perpupil_amount`, fiscal 2014-2025

- **What was wrong or missing.** The figure is a grant for each child and not an amount that weights multiply. In one round the figures for 2016 to 2023 were first taken out because no accepted record supported them.
- **How we found it.** A later audit of the whole data set and then a review of which columns apply.
- **What settled it.** A base amount is one that special education weights multiply. North Carolina has no weight.
- **Rounds and evidence.** R20, R21. Passages NC-0069, NC-0072, NC-0075, NC-0078, NC-0083. Rules US-R08, US-R23. Changes NC-H024, NC-H025, NC-H026, NC-H027, NC-H028, NC-H029, NC-H030, NC-H031 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 8 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2014 | blank | R14 3761.75 | R21 blank |
| `base_perpupil_amount` | 2015-2020, 2022-2023 | 4549.88 | R14 8 values from 3926.97 to 5275.72 | R20 blank |
| `base_perpupil_amount` | 2021 | 4549.88 | none | R20 blank |
| `base_perpupil_amount` | 2024 | 4549.88 | R14 5309.31 | R21 blank |
| `base_perpupil_amount` | 2025 | 5309 | R05 5365.09 | R20 blank |

### 4. Missing value, `sped_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The amount a district got for one more child was not in the per-child column.
- **How we found it.** Later rounds read the budget acts and department documents year by year.
- **What settled it.** Where an act prints the amount we hold it before the salary and benefit changes that the act directs. Where no saved act prints it we hold the department's figure.
- **Rounds and evidence.** R20, R21, R23. Passages NC-0001, NC-0003, NC-0005, NC-0016, NC-0066, NC-0069, NC-0072, NC-0075, NC-0078, NC-0083, NC-0092, NC-0096, NC-0109, NC-0111. Rules NC-R01, US-R09. Changes NC-H110, NC-H111, NC-H112, NC-H113, NC-H114, NC-H115, NC-H116, NC-H117 and 22 more.
- **What the change log holds.** A reason in words or a quotation for 28 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 1995-2006, 2016-2019, 2022-2024 | blank | none | R21 18 values from 1956.52 to 5309.31 |
| `sped_perpupil_amount` | 2007-2014, 2020-2021 | blank | none | R23 10 values from 2972.52 to 4549.88 |
| `sped_perpupil_amount` | 2015, 2025 | blank | none | R20 3768.11 and 5365.09 |

### 5. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The per-child schedule had not been entered in the schedule columns.
- **How we found it.** A second reading of each year's record.
- **What settled it.** The budget acts and department documents print the schedule of each year.
- **Rounds and evidence.** R20, R21, R23. Passages NC-0001, NC-0002, NC-0003, NC-0004, NC-0005, NC-0016, NC-0066, NC-0069. Rules US-R04, US-R06. Changes NC-H045, NC-H046, NC-H047, NC-H048, NC-H049, NC-H050, NC-H051, NC-H052 and 59 more.
- **What the change log holds.** A reason in words or a quotation for 4 changes, a standard note on how the value was checked for 62 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2006, 2015-2019, 2022-2025 | blank | none | R21 20 values from 1956.52 to 5365.09 |
| `max_weight_value` | 2007-2014, 2020-2021 | blank | none | R23 10 values from 2972.52 to 4549.88 |
| `min_weight_value` | 1995-2006, 2015-2019, 2022-2025 | blank | none | R21 20 values from 418.76 to 5365.09 |
| `min_weight_value` | 2007-2014, 2020-2021 | blank | none | R23 10 values from 2972.52 to 4549.88 |
| `n_weight_categories` | 1995-2006, 2015-2019, 2022-2025 | 0 | R02 blank | R21 2 and 1 |
| `n_weight_categories` | 2007-2014, 2020-2021 | 0 | R02 blank | R23 1 |
| `weight_unit` | 1995-2006, 2015-2019, 2022-2025 | blank | R03 multiplier → R20 na | R21 dollar_tier |
| `weight_unit` | 2007-2014, 2020-2021 | blank | R03 multiplier → R20 na | R23 dollar_tier |

### 6. Not recorded, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes NC-H105.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2006, 2015-2019, 2022-2025 | 0 | R02 blank | R21 2 and 1 |
| `n_weight_categories` | 2007-2014, 2020-2021 | 0 | R02 blank | R23 1 |

### 7. Wrong column, `census_pct`, fiscal 2025

- **What was wrong or missing.** The figure repeated the 13 percent limit on funded enrollment.
- **How we found it.** A cleaning round. The record does not say how.
- **What settled it.** The limit belongs in the enrollment cap column.
- **Rounds and evidence.** R08. Passages NC-0113. Rules US-R15. Changes NC-H036.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2025 | 13 | none | R08 blank |

### 8. Wrong year, `enrollment_cap_pct`, fiscal 2005-2024

- **What was wrong or missing.** The 13 percent limit had been carried back to 2005. The years after 2014 were missing.
- **How we found it.** A check of the whole cap history against primary sources, followed by a hostile audit.
- **What settled it.** The session laws for fiscal 2005, 2006, 2017, 2018, 2019 and 2022 and the department's policy manual print the limit of each period.
- **Rounds and evidence.** R11. Passages NC-0017, NC-0023, NC-0063, NC-0075, NC-0082, NC-0096. Rules US-R15. Changes NC-H037, NC-H038, NC-H039, NC-H040.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2005-2014 | 13 | none | R11 12.5 |
| `enrollment_cap_pct` | 2015-2024 | blank | none | R11 3 values from 12.5 to 13 |

### 9. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason for leaving the first labels. A pass then read 2005 to 2008 as two kinds of program together and a later one corrected that because the group home repayment is a smaller separate program.
- **How we found it.** Two later audits of the whole data set.
- **What settled it.** The per-child grant is the only main program, so the year takes its class.
- **Rounds and evidence.** R20, R21. Passages NC-0014, NC-0016, NC-0023. Rules US-R02, US-R27, US-R34. Changes NC-H041, NC-H042, NC-H043, NC-H044.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2004, 2009-2025 | Stipulated and Formula | none | R20 Categorical |
| `formula_type` | 2005-2008 | Stipulated | R20 Hybrid | R21 Categorical |

## Other changes

13 of the 143 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 12, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The per-child series mixes two bases. It holds act amounts before adjustments for 2007 to 2019, 2022 and 2023 and department factors for 2020, 2021, 2024 and 2025.
- The amount of 4600 for 2023 comes from the 2021 act. A department figure of 5275.72 once stood for that year. No rule has decided 2023 to 2025.
- A department figure of 3926.97 once stood for 2015. The 2015 act sets the same amount for 2016 and the records do not explain the match.
- For 2012, 2013, 2014 and 2022 the department prints a factor that differs from the act amount we hold.
- How often the limit held before 2015 is not well documented.
