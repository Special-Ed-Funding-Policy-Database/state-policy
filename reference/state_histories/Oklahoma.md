# Oklahoma: how the values were settled

Oklahoma paid special education through category weights inside its foundation and salary incentive aid formula in every year. Our first reading held a gifted or speech weight in place of the main weight, uneven category counts and no base amount. Reviews of the law and the department's tables set the main weight at 0.4, recounted the categories and entered the yearly foundation factor.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `OK-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | The state paid foundation and salary incentive aid on weighted average daily membership. Each special education category added its own weight. | `formula_type` Formula; `max_weight_value` 3.8; `min_weight_value` 0.05; `n_weight_categories` 10; `primary_weight_value` 0.4; `base_perpupil_amount` 4 values from 1149 to 1216; `weight_unit` multiplier; `weight_basis` additional | OK-0001, OK-0003, OK-0006, OK-0092 | OK-R01 |
| 1999-2006 | The same weighted formula continued under the codified weight table. | `formula_type` Formula; `max_weight_value` 3.8; `min_weight_value` 0.05; `n_weight_categories` 10; `primary_weight_value` 0.4; `base_perpupil_amount` 8 values from 1239 to 1463; `weight_unit` multiplier; `weight_basis` additional | OK-0093, OK-0003 | OK-R01 |
| 2007-2018 | The weighted formula continued. Department worksheets listed autism and traumatic brain injury among the categories. | `formula_type` Formula; `max_weight_value` 3.8; `min_weight_value` 0.05; `n_weight_categories` 3 values from 10 to 12; `primary_weight_value` 0.4; `base_perpupil_amount` 12 values from 1501 to 1667; `weight_unit` multiplier; `weight_basis` additional | OK-0026, OK-0027, OK-0028, OK-0096, OK-0098, OK-0099 | OK-R01, OK-R02 |
| 2019-2022 | The 2018 law revised the category labels and added categories. | `formula_type` Formula; `max_weight_value` 3.8; `min_weight_value` 0.05; `n_weight_categories` 12; `primary_weight_value` 0.4; `base_perpupil_amount` 4 values from 1718.78 to 1834.81; `weight_unit` multiplier; `weight_basis` additional | OK-0034, OK-0094, OK-0100 | OK-R01 |
| 2023-2025 | The department's statewide weight report lists developmental delay on its own line with zero pupils. | `formula_type` Formula; `max_weight_value` 3.8; `min_weight_value` 0.05; `n_weight_categories` 13; `primary_weight_value` 0.4; `base_perpupil_amount` 3 values from 1972.13 to 2137.56; `weight_unit` multiplier; `weight_basis` additional | OK-0065, OK-0068, OK-0069, OK-0095, OK-0101 | OK-R01 |

## What changed and why

### 1. Wrong number, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** The stored weights did not match the department's weight table. The statute gives 0.34 to gifted pupils.
- **How we found it.** A review fetched the department's 2024-25 weight guidance.
- **What settled it.** The guidance table lists 3.80 as the highest weight and 0.05 as the speech and language weight.
- **Rounds and evidence.** R02, R05. Passages OK-0086. Changes OK-H059, OK-H060, OK-H064, OK-H065, OK-H082.
- **What the change log holds.** Nothing for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 0.34 | R02 3.39 | R05 3.8 |
| `min_weight_value` | 2025 | 0.34 | R02 0.003 → R05 0.05 → R21 0 | R30 0.05 |
| `primary_weight_value` | 2025 | 0.34 | R02 0.05 | R14 0.4 |

### 2. Wrong column, `max_weight_value`, `primary_weight_value`, fiscal 1995-2025

- **What was wrong or missing.** The smallest weight stood where the weight of the most common disability and the top weight belong.
- **How we found it.** A later check of the values against the law and the department's table.
- **What settled it.** The law gives 0.4 to learning disabilities and 3.8 to vision impairment.
- **Rounds and evidence.** R02, R14. Passages OK-0001, OK-0003. Changes OK-H058, OK-H061, OK-H083, OK-H084.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2021 | 0.05 | none | R02 3.8 |
| `max_weight_value` | 2022-2024 | 0.05 | none | R14 3.8 |
| `primary_weight_value` | 1995-1997 | 0.05 | R14 blank | R16 0.4 |
| `primary_weight_value` | 1998-2024 | 0.05 | none | R14 0.4 |
| `primary_weight_value` | 2025 | 0.34 | R02 0.05 | R14 0.4 |

### 3. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 1995-1997

- **What was wrong or missing.** The weights were removed because the only schedule then saved began in 1997-98. They were restored after the 1994 law was read. The lowest and highest weights were not shown to be wrong. The first main weight, 0.05, was wrong. The count changed under the counting rule.
- **How we found it.** A later search recovered the enrolled 1994 and 1996 laws.
- **What settled it.** The 1994 law prints the whole category table and the 1996 law carried it through 1997.
- **Rounds and evidence.** R15, R16. Passages OK-0092. Rules US-R05. Changes OK-H062, OK-H063, OK-H066, OK-H067, OK-H073, OK-H074, OK-H085.
- **What the change log holds.** A standard note on how the value was checked for 4 changes and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1997 | 3.8 | R15 blank | R16 3.8 |
| `min_weight_value` | 1995-1997 | 0.05 | R15 blank | R16 0.05 |
| `n_weight_categories` | 1995-1997 | 8 | R15 blank | R16 10 |
| `primary_weight_value` | 1995-1997 | 0.05 | R14 blank | R16 0.4 |

### 4. Wrong number, `n_weight_categories`, fiscal 2019-2025

- **What was wrong or missing.** The stored counts did not agree with the schedule. They changed again in later rounds.
- **How we found it.** Reviews of the values and of the department's table.
- **What settled it.** The department's weight table for 2025 supports 13, and that count was carried to 2022 to 2024. What settled the first change to 8 is not recorded.
- **Rounds and evidence.** R02, R03, R14. Passages OK-0086. Changes OK-H069, OK-H070, OK-H071, OK-H072.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2019-2021 | 13 and 1 | R02 8 | R17 12 |
| `n_weight_categories` | 2022 | 1 | R14 13 | R17 12 |
| `n_weight_categories` | 2023-2024 | 1 | R14 13 → R17 12 | R21 13 |
| `n_weight_categories` | 2025 | 1 | R02 8 → R03 13 → R17 12 | R21 13 |

### 5. Wrong number, `n_weight_categories`, fiscal 1998-2025

- **What was wrong or missing.** The count of 8 matched no counting rule and the count of 13 included the summer program.
- **How we found it.** A year by year check of the weight tables in the law.
- **What settled it.** A reading of the weight tables gave 10 categories to 2018 and 12 after the 2018 law added two. A summer program is not a category of pupil. A later round found added categories that this reading had missed and raised the count in several years.
- **Rounds and evidence.** R17. Passages OK-0093, OK-0094. Rules US-R05. Changes OK-H075, OK-H076, OK-H077.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1998-2006, 2011, 2017 | 8 | none | R17 10 |
| `n_weight_categories` | 2007-2010, 2012-2016, 2018 | 8 | R17 10 | R21 11 and 12 |
| `n_weight_categories` | 2019-2021 | 13 and 1 | R02 8 | R17 12 |
| `n_weight_categories` | 2022 | 1 | R14 13 | R17 12 |
| `n_weight_categories` | 2023-2024 | 1 | R14 13 → R17 12 | R21 13 |
| `n_weight_categories` | 2025 | 1 | R02 8 → R03 13 → R17 12 | R21 13 |

### 6. Wrong number, `n_weight_categories`, fiscal 2007-2010, 2012-2016, 2018, 2023-2025

- **What was wrong or missing.** The count missed categories that later documents print.
- **How we found it.** A later review of the department's worksheets and reports.
- **What settled it.** The worksheets list autism and traumatic brain injury and the report from 2023 adds developmental delay.
- **Rounds and evidence.** R21. Passages OK-0096, OK-0097, OK-0098, OK-0099, OK-0101. Rules US-R05, US-R28, US-R45. Changes OK-H078, OK-H079, OK-H080, OK-H081.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2007-2010, 2012-2016, 2018 | 8 | R17 10 | R21 11 and 12 |
| `n_weight_categories` | 2023-2024 | 1 | R14 13 → R17 12 | R21 13 |
| `n_weight_categories` | 2025 | 1 | R02 8 → R03 13 → R17 12 | R21 13 |

### 7. Wrong number, `min_weight_value`, fiscal 2023-2025

- **What was wrong or missing.** The later round held that a printed developmental delay line with weight zero is the smallest counted weight.
- **How we found it.** A later review of the department's statewide report.
- **What settled it.** The report prints developmental delay at 0.000.
- **Rounds and evidence.** R21. Passages OK-0065. Rules US-R05, US-R06. Changes OK-H068.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2023-2024 | 0.05 | R21 0 | R30 0.05 |
| `min_weight_value` | 2025 | 0.34 | R02 0.003 → R05 0.05 → R21 0 | R30 0.05 |

### 8. Missing value, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of the department's table of formula factors.
- **What settled it.** We store the foundation aid factor and not the total that includes the salary incentive factor. In 2010 and 2011 we store the factor marked final.
- **Rounds and evidence.** R21, R24. Passages OK-0006, OK-0031, OK-0032. Rules OK-R01, OK-R02. Changes OK-H019, OK-H020, OK-H021, OK-H022, OK-H023, OK-H024, OK-H025, OK-H026 and 23 more.
- **What the change log holds.** A reason in words or a quotation for 31 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2009, 2012-2025 | blank | none | R21 29 values from 1149 to 2137.56 |
| `base_perpupil_amount` | 2010-2011 | blank | none | R24 1548 and 1542 |

### 9. Label, `formula_type`, fiscal 1995-2003, 2005-2025

- **What was wrong or missing.** Nothing was wrong in the final label. The changes followed labelling rules.
- **How we found it.** A verification pass checked year cells and later reviews settled the rules.
- **What settled it.** The category weights are the main channel. A 1993 approved cost provision has no saved payment record.
- **Rounds and evidence.** R19, R20, R21. Passages OK-0001. Rules US-R02, US-R34. Changes OK-H050, OK-H051, OK-H052, OK-H053, OK-H054, OK-H055, OK-H056, OK-H057.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 5 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1999 | Formula | R19 Hybrid | R21 Formula |
| `formula_type` | 2000-2003, 2005-2025 | Formula | R19 Weighted | R20 Formula |

### 10. Wrong number, `min_weight_value`, fiscal 2023-2025

- **What was wrong or missing.** Round R21 used the developmental delay line to set the minimum weight to 0.
- **How we found it.** The models read the department's statewide report with its guidance on developmental delay.
- **What settled it.** The report prints 0.000 beside a count of zero pupils. The department gives each such pupil the weight of the suspected disability. The speech or language impairment factor of 0.05 sets the minimum. The developmental delay line counts as one printed entry under OK-R03. The count stays 13.
- **Rounds and evidence.** R30. Passages OK-0065, OK-0101, OK-0102, OK-0103. Rule OK-R03. Changes OK-H088.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2023-2024 | 0.05 | R21 0 | R30 0.05 |
| `min_weight_value` | 2025 | 0.34 | R02 0.003 → R05 0.05 → R21 0 | R30 0.05 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1997 | 3.8 | R15 blank | R16 3.8 |
| `min_weight_value` | 1995-1997 | 0.05 | R15 blank | R16 0.05 |
| `n_weight_categories` | 2023-2024 | 1 | R14 13 → R17 12 | R21 13 |
| `n_weight_categories` | 2025 | 1 | R02 8 → R03 13 → R17 12 | R21 13 |
| `formula_type` | 1995-1999 | Formula | R19 Hybrid | R21 Formula |
| `formula_type` | 2000-2003, 2005-2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

20 of the 88 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 18, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The category count is 10 in 2011 and 2017 while the years next to them hold 11 or 12.
- The worksheet schedules for 2012 and 2015 are not settled.
