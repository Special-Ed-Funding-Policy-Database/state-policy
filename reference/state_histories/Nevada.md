# Nevada: how the values were settled

Nevada funded special education in program units through 2016 and from 2017 shared a fixed sum by counts of pupils with disabilities, limited to 13 percent of enrollment. Our first readings stored a formula type, stray base amounts and the cap of 13 in rate columns. Later rounds moved the cap to its column, typed every year as categorical and left the base blank.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NV-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2016 | The state funded special education in program units. Each appropriation act listed the units and their amount for every school district. A count of pupils under age five with disabilities also entered the basic support count at six-tenths. | `formula_type` Categorical; `weight_unit` na | NV-0001, NV-0003, NV-0004, NV-0014, NV-0023, NV-0027, NV-0029 |  |
| 2017 | A 2015 law ended the unit allocations to districts, apart from 40 units reserved for added needs in 2017. The state divided the appropriation for pupils with disabilities by their count, with funding limited to 13 percent of total enrollment. A contingency account could reimburse extraordinary costs. | `formula_type` Categorical; `enrollment_cap_pct` 13; `weight_unit` na | NV-0031, NV-0032, NV-0033, NV-0035 | US-R42, NV-R01 |
| 2018-2025 | The state continued to share a fixed sum by counts of pupils with disabilities under the 13 percent limit. Pupils above the limit could bring half of the added amount. A contingency reimbursement ran beside it. | `formula_type` Categorical; `enrollment_cap_pct` 13; `weight_unit` na | NV-0037, NV-0039, NV-0041, NV-0049, NV-0051, NV-0054, NV-0055 | US-R42, NV-R01 |

## What changed and why

### 1. Wrong unit, `base_perpupil_amount`, fiscal 2019-2024

- **What was wrong or missing.** 185.17 could not be a base amount per pupil.
- **How we found it.** A cleaning of the database and then a review of base amounts across states.
- **What settled it.** A base per pupil is a dollar amount of thousands of dollars.
- **Rounds and evidence.** R02, R07. Rules US-R16. Changes NV-H015, NV-H016.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2019-2020 | 185.17 | R02 5897 → R20 5967 and 6218 | R21 blank |
| `base_perpupil_amount` | 2021-2024 | 185.17 | none | R07 blank |

### 2. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2016

- **What was wrong or missing.** A per-pupil base stood in years that funded program units. No weight multiplied a base in those years.
- **How we found it.** A comparison of two model readings with a rule for unit years.
- **What settled it.** In a year of program units there is no base that weights multiply.
- **Rounds and evidence.** R20. Passages NV-0004, NV-0027. Rules US-R08. Changes NV-H017, NV-H018.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2016 | 5897 | none | R20 blank |

### 3. Wrong year, `base_perpupil_amount`, fiscal 2017, 2019-2020

- **What was wrong or missing.** One figure stood in several years. Each year has its own amount.
- **How we found it.** A comparison of two model readings that both found the figure of the year.
- **What settled it.** Appropriation acts and department tables print the amount for each year.
- **Rounds and evidence.** R20. Changes NV-H019, NV-H020, NV-H021.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2017 | 5897 | R20 5774 | R21 blank |
| `base_perpupil_amount` | 2019-2020 | 185.17 | R02 5897 → R20 5967 and 6218 | R21 blank |

### 4. Definition, `base_perpupil_amount`, fiscal 2017-2020, 2025

- **What was wrong or missing.** The figures were general basic support amounts. No special education weight multiplied them. The change record files the step as a value error.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The base column applies only where a special education weight multiplies the base.
- **Rounds and evidence.** R21. Passages NV-0062. Rules US-R23, US-R08. Changes NV-H022, NV-H023, NV-H024, NV-H025, NV-H026.
- **What the change log holds.** A reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2017 | 5897 | R20 5774 | R21 blank |
| `base_perpupil_amount` | 2018, 2025 | 5897 and 9414 | none | R21 blank |
| `base_perpupil_amount` | 2019-2020 | 185.17 | R02 5897 → R20 5967 and 6218 | R21 blank |

### 5. Wrong column, `high_cost_rate_pct`, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** 13 is the cap on funded pupils as a percent of enrollment. It is not a share of cost. It also stood in years before the cap existed.
- **How we found it.** A documentation audit noted it and a later review removed it.
- **What settled it.** The number belongs only in the enrollment cap column.
- **Rounds and evidence.** R20. Passages NV-0031. Rules US-R16. Changes NV-H034, NV-H038.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2018-2024 | 13 | none | R20 blank |
| `reimbursement_rate_pct` | 1995-2025 | 13 | none | R20 blank |

### 6. Missing value, `enrollment_cap_pct`, fiscal 2017-2020, 2025

- **What was wrong or missing.** The cap was absent in these years.
- **How we found it.** A later review of the law and of the legislative overview.
- **What settled it.** The law limits funding through the multiplier to 13 percent of total enrollment.
- **Rounds and evidence.** R20, R21. Passages NV-0031, NV-0039, NV-0060. Rules US-R15. Changes NV-H027, NV-H028, NV-H029.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2017-2020 | blank | none | R20 13 |
| `enrollment_cap_pct` | 2025 | blank | none | R21 13 |

### 7. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** A unit grant or a fixed sum divided by a count is not a weight formula. One step read 2004 to 2013 as stipulated amounts before a later step set them to categorical.
- **How we found it.** A check of each year against the appropriation acts.
- **What settled it.** Units funded at a set amount and a fixed pool shared by counts are both categorical.
- **Rounds and evidence.** R19, R21. Passages NV-0014, NV-0032, NV-0037. Rules US-R42, US-R02, US-R27. Changes NV-H030, NV-H031, NV-H032, NV-H033.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2003, 2014-2016 | Formula | none | R19 Categorical |
| `formula_type` | 2004-2013 | Formula | R19 Stipulated | R21 Categorical |
| `formula_type` | 2017-2025 | Formula | none | R21 Categorical |

### 8. Definition, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** No reason is recorded for removing the count of 0 for 1995 to 2020. One step had entered a count of 1 for 2021 to 2025, although a pool shared by counts has no schedule of pupil categories.
- **How we found it.** A later review of the schedules.
- **What settled it.** Where no pupil schedule exists, no count is stored.
- **Rounds and evidence.** R02, R21. Rules US-R42, US-R05. Changes NV-H035, NV-H036, NV-H037.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2020 | 0 | none | R02 blank |
| `n_weight_categories` | 2021-2025 | 0 | R02 1 | R21 blank |

### 9. Wrong unit, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit named a multiplier where no weight is stored.
- **How we found it.** A check of each cell and then the unit rule.
- **What settled it.** The unit is none when no weight is stored. This does not mean that the law had no multiplier.
- **Rounds and evidence.** R03, R19, R20. Rules US-R04. Changes NV-H039, NV-H040, NV-H041, NV-H042, NV-H043.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 2 changes, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2003, 2014-2016 | blank | R03 multiplier → R19 na_categorical | R20 na |
| `weight_unit` | 2004-2013 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2017-2025 | blank | R03 multiplier | R20 na |

## Other changes

14 of the 43 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 14. `value_history.csv` lists them.

## Still open

- The share paid by the contingency reimbursement and the paid rates for 2017 to 2025 have no document.
- For 2021 and 2022 the count that bound each district is not saved.
- The reading of the contingency reimbursement as a general high-cost program is an inference.
- Several values are tied to their year only indirectly.
- The release lists no known errors for this state.
