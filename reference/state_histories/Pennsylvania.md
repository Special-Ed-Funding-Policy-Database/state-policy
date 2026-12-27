# Pennsylvania: how the values were settled

Pennsylvania paid special education on an assumed share of enrollment through 2000. From 2001 through 2009 it generally carried each district at its prior year amount and added supplements, several of them shared by an assumed share of enrollment. It froze the district amounts in 2003. It held districts at the 2009 amount from 2010 through 2014. From 2015 it shared out only the increase above that base by a weighted count. Our first reading kept one weight where the law set three. Later rounds restored the three weights, moved frozen years out of the weighted type and left the form of the weights open.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `PA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1999 | The state paid each district a dollar amount on an assumed share of its enrollment. It assumed 15 percent at one factor and 1 percent at a much larger factor. Separate supplements and reimbursements also paid. | `formula_type` Census-based; `census_pct` 16; `weight_unit` na | PA-0003, PA-0014, PA-0019, PA-0022, PA-0027 | PA-R01 |
| 2000-2002 | In 2000 the census aid continued on an assumed share of enrollment. In 2001 and 2002 each district was paid its prior year amount plus a supplement shared by wealth ratio and 16 percent of enrollment. In all three years a further supplement paid districts whose identified share was far above the statewide rate, using earlier child counts. | `formula_type` Census-based; `census_pct` 16; `weight_unit` na | PA-0033, PA-0036, PA-0042, PA-0045, PA-0048 | PA-R02 |
| 2003 | Each district's payments were raised to 101.5 percent of the 2002 payments. | `formula_type` Stipulated; `weight_unit` na | PA-0050 |  |
| 2004-2009 | Each district was paid its prior year amount. A funding supplement was added, shared out by each district's wealth ratio and 16 percent of its earlier enrollment. | `formula_type` Census-based; `census_pct` 16; `weight_unit` na | PA-0051, PA-0057, PA-0065, PA-0072, PA-0080 |  |
| 2010-2014 | Each district was paid the amount it received in 2009. | `formula_type` Stipulated; `weight_unit` na | PA-0082, PA-0088, PA-0089 |  |
| 2015-2020 | The frozen base stayed. Only the increase above it went out by a weighted count with three cost categories. | `formula_type` Formula; `max_weight_value` 7.46; `min_weight_value` 1.51; `n_weight_categories` 3; `primary_weight_value` 1.51; `high_cost_threshold` 75000; `weight_unit` multiplier | PA-0093, PA-0094, PA-0098, PA-0101, PA-0102, PA-0109, PA-0112 | PA-R03, PA-R04, PA-R05 |
| 2021 | Each district was paid its 2020 amount. | `formula_type` Stipulated; `high_cost_threshold` 75000; `weight_unit` na | PA-0099, PA-0100, PA-0101 |  |
| 2022-2025 | The weighted distribution of the increase resumed. From 2023 the law used three-year average counts and new weights. | `formula_type` Formula; `max_weight_value` 7.46 and 6.34; `min_weight_value` 1.51 and 1.64; `n_weight_categories` 3; `primary_weight_value` 1.51 and 1.64; `high_cost_threshold` 75000; `weight_unit` multiplier | PA-0123, PA-0124, PA-0125, PA-0126, PA-0127, PA-0130 | PA-R03, PA-R05 |

## What changed and why

### 1. Wrong year, `min_weight_value`, `primary_weight_value`, `max_weight_value`, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** The stored values came from before a 2022 act changed the weights. The figure 3.77 was also the middle weight and not the top one.
- **How we found it.** An outside audit pulled the 2022 act.
- **What settled it.** Act 55 of 2022 sets weights of 1.64, 3.08 and 6.34 from 2023.
- **Rounds and evidence.** R04. Passages PA-0126, PA-0127. Changes PA-H033, PA-H038, PA-H043, PA-H048.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 3.77 | none | R04 6.34 |
| `min_weight_value` | 2025 | 1.51 | none | R04 1.64 |
| `n_weight_categories` | 2025 | 2 | none | R04 3 |
| `primary_weight_value` | 2025 | 1.51 | none | R04 1.64 |

### 2. Wrong number, `allocation_mechanism`, `min_weight_value`, `primary_weight_value`, `max_weight_value`, `n_weight_categories`, `formula_type`, fiscal 2015-2025

- **What was wrong or missing.** The schedule had been collapsed to one weight in most years. The years 2023 and 2024 also kept the old weight after the law changed it.
- **How we found it.** We raised it in a memo and an independent audit checked it before the change.
- **What settled it.** The 2014 act sets three weights and the 2022 act replaces them from 2023. The weights share out only the increase above a frozen base.
- **Rounds and evidence.** R10. Passages PA-0101, PA-0102, PA-0125. Changes PA-H001, PA-H002, PA-H003, PA-H004, PA-H022, PA-H023, PA-H034, PA-H035 and 3 more.
- **What the change log holds.** Nothing for 11 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2015-2020, 2022-2025 | 4 different wordings | R10 Frozen base + weighted 3-tier distribution of annual increment | R21 Multiple weights: 3 special-education entries on identified pupils; overlays: high-cost overlay, Reimbursement of approved district special-education costs, other special-education programs, Fixed district amounts (listing, appropriation or prior-year amount) |
| `allocation_mechanism` | 2021 | Multiple weights | R10 Frozen base + weighted 3-tier distribution of annual increment → R20 Frozen at FY2020 allocation: each district receives its 2019-20 amount (Act 30 of 2020, sec. 2509.5(ccc)); no weighted distribution of an annual increment in FY2021 | R21 Fixed district amounts (listing, appropriation or prior-year amount); overlays: high-cost overlay, Reimbursement of approved district special-education costs, other special-education programs |
| `formula_type` | 2015-2025 | Stipulated and Formula | R10 Weighted | R20 Formula and Stipulated |
| `max_weight_value` | 2015-2020, 2022-2024 | 1.51 | none | R10 7.46 and 6.34 |
| `max_weight_value` | 2021 | 1.51 | R10 7.46 | R20 blank |
| `min_weight_value` | 2023-2024 | 1.51 | none | R10 1.64 |
| `n_weight_categories` | 2021 | 1 | R10 3 | R20 blank |
| `n_weight_categories` | 2022-2024 | 1 | none | R10 3 |
| `primary_weight_value` | 2023-2024 | 1.51 | none | R10 1.64 |

### 3. Wrong year, `allocation_mechanism`, `formula_type`, `min_weight_value`, `primary_weight_value`, `max_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 2014

- **What was wrong or missing.** The three-weight schedule stood in a year that paid the frozen amount. The working note gives no further reason.
- **How we found it.** Not recorded
- **What settled it.** Districts were paid their 2009 amount through 2014.
- **Rounds and evidence.** R20. Passages PA-0089. Changes PA-H008, PA-H026, PA-H036, PA-H040, PA-H046, PA-H050, PA-H057.
- **What the change log holds.** A reference to a working file for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2014 | Weighted (3-tier expenditure) | R20 Frozen at FY2009 allocation | R21 Fixed district amounts (listing, appropriation or prior-year amount); overlays: Reimbursement of approved district special-education costs, other special-education programs |
| `formula_type` | 2014 | Weighted | none | R20 Stipulated |
| `max_weight_value` | 2014 | 7.46 | none | R20 blank |
| `min_weight_value` | 2014 | 1.51 | none | R20 blank |
| `n_weight_categories` | 2014 | 3 | none | R20 blank |
| `primary_weight_value` | 2014 | 1.51 | none | R20 blank |
| `weight_unit` | 2014 | blank | R03 multiplier | R20 na |

### 4. Unsupported value removed, `allocation_mechanism`, `formula_type`, `min_weight_value`, `primary_weight_value`, `max_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 2021

- **What was wrong or missing.** The schedule did not set the 2021 payment.
- **How we found it.** We applied one rule for years in which payments were frozen.
- **What settled it.** A 2020 act paid each district the amount it had received in 2020.
- **Rounds and evidence.** R20. Passages PA-0099, PA-0100, PA-0101. Changes PA-H009, PA-H028, PA-H037, PA-H041, PA-H047, PA-H051, PA-H058.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2021 | Multiple weights | R10 Frozen base + weighted 3-tier distribution of annual increment → R20 Frozen at FY2020 allocation: each district receives its 2019-20 amount (Act 30 of 2020, sec. 2509.5(ccc)); no weighted distribution of an annual increment in FY2021 | R21 Fixed district amounts (listing, appropriation or prior-year amount); overlays: high-cost overlay, Reimbursement of approved district special-education costs, other special-education programs |
| `formula_type` | 2021 | Formula | R10 Weighted | R20 Stipulated |
| `max_weight_value` | 2021 | 1.51 | R10 7.46 | R20 blank |
| `min_weight_value` | 2021 | 1.51 | none | R20 blank |
| `n_weight_categories` | 2021 | 1 | R10 3 | R20 blank |
| `primary_weight_value` | 2021 | 1.51 | none | R20 blank |
| `weight_unit` | 2021 | blank | R03 multiplier | R20 na |

### 5. Label, `formula_type`, fiscal 2015-2020, 2022-2025

- **What was wrong or missing.** The older label was replaced by the common type names.
- **How we found it.** We applied the same type rules to all states.
- **What settled it.** Weights on identified pupils inside a formula are typed as formula.
- **Rounds and evidence.** R20. Passages PA-0101. Rules US-R01. Changes PA-H027.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2015-2020, 2022-2025 | Stipulated and Formula | R10 Weighted | R20 Formula |

### 6. Definition, `formula_type`, fiscal 2000-2002

- **What was wrong or missing.** Hybrid counted the incidence supplement as a second kind of program. A later rule treats it as an adjustment inside the census formula.
- **How we found it.** We reviewed the type under one rule on main programs.
- **What settled it.** The supplement uses the census formula's own dollar factor.
- **Rounds and evidence.** R19, R21. Passages PA-0036, PA-0045. Rules PA-R02, US-R02. Changes PA-H024, PA-H029.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2000-2002 | Census-based | R19 Hybrid | R21 Census-based |

### 7. Label, `formula_type`, fiscal 2003, 2010-2013

- **What was wrong or missing.** The payments in these years followed an earlier year's amount and not a census count.
- **How we found it.** We verified the type year by year.
- **What settled it.** The acts paid 101.5 percent of 2002 in 2003 and the 2009 amount in 2010-2013.
- **Rounds and evidence.** R19. Passages PA-0050, PA-0082, PA-0088. Rules US-R02. Changes PA-H025.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2003, 2010-2013 | Census-based | none | R19 Stipulated |

### 8. Label, `allocation_mechanism`, fiscal 1995, 1998, 2001

- **What was wrong or missing.** The text described one flat subsidy. We recorded it as an error.
- **How we found it.** We read each year's act and listed every active channel.
- **What settled it.** The acts for 1995 and 1998 name two factors and further supplements. The act for 2001 pays each district its prior year amount and adds supplements.
- **Rounds and evidence.** R20. Passages PA-0003, PA-0022, PA-0042. Changes PA-H005, PA-H006, PA-H007.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 1995, 1998, 2001 | Census-based (16% assumed rate, flat subsidy) | R20 Census-based aid: 15% of ADM at $1,035 plus 1% at $12,500; expenditure-based supplemental funding or Census-based aid: 15% of school-age ADM at $1,150 plus 1% at $13,450; expenditure-based supplemental funding or Prior-year base plus census-based supplemental aid and expenditure/incidence supplements | R21 Assumed special-education share of total enrollment; other special-education programs; overlays: Reimbursement of approved district special-education costs, Fixed district amounts (listing, appropriation or prior-year amount), Special-education amount per total enrolled pupil and Assumed special-education share of total enrollment; overlays: Reimbursement of approved district special-education costs, other special-education programs, Fixed district amounts (listing, appropriation or prior-year amount), Special-education amount per total enrolled pupil |

### 9. Unsupported value removed, `census_pct`, fiscal 2003, 2010-2013, 2025

- **What was wrong or missing.** The formula of these years did not apply an assumed share. The value was recorded as an error.
- **How we found it.** A review of the years in which each parameter applies.
- **What settled it.** The payments followed earlier amounts or a weighted count.
- **Rounds and evidence.** R21. Passages PA-0050, PA-0082. Rules US-R23, US-R15. Changes PA-H021.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2003, 2010-2013, 2025 | 16 | none | R21 blank |

### 10. Missing value, `n_weight_categories`, fiscal 1995-2013, 2015-2020

- **What was wrong or missing.** A count of zero stood where no schedule applied or where three categories applied.
- **How we found it.** For 2015 to 2020, our own memo of August 2026. For the removal of the zeros, not recorded.
- **What settled it.** The 2014 act sets three categories.
- **Rounds and evidence.** R02, R10. Passages PA-0093, PA-0094. Changes PA-H042, PA-H044.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2013 | 0 | none | R02 blank |
| `n_weight_categories` | 2015-2020 | 0 | R02 blank | R10 3 |

### 11. Missing value, `high_cost_threshold`, fiscal 2015-2025

- **What was wrong or missing.** The threshold of the extraordinary expense fund had not been stored.
- **How we found it.** A review of the saved acts.
- **What settled it.** The law funds students whose annual expense is at least $75,000.
- **Rounds and evidence.** R21. Passages PA-0098, PA-0109. Rules US-R13. Changes PA-H030, PA-H031, PA-H032.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2015-2025 | blank | none | R21 75000 |

### 12. Definition, `weight_basis`, fiscal 2015-2020, 2022-2025

- **What was wrong or missing.** No record prints the weights as additional to a regular pupil weight or as a total. The weights share out a pool.
- **How we found it.** We reviewed the basis of weights under one rule.
- **What settled it.** The question stays open.
- **Rounds and evidence.** R20, R21. Passages PA-0101. Rules US-R07. Changes PA-H052, PA-H053, PA-H054.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 2015-2020, 2022-2025 | blank | R20 additional | R21 blank |

### 13. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** A unit of weight was shown in years with no pupil weight.
- **How we found it.** We verified the cells year by year.
- **What settled it.** The state paid by assumed shares or frozen amounts in these years.
- **Rounds and evidence.** R03, R19. Changes PA-H055, PA-H056.
- **What the change log holds.** A standard note on how the value was checked for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2013 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2014, 2021 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2015-2020, 2022-2025 | blank | none | R03 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2000-2002 | Census-based | R19 Hybrid | R21 Census-based |
| `formula_type` | 2022-2025 | Formula | R10 Weighted | R20 Formula |

## Other changes

11 of the 58 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 11. `value_history.csv` lists them.

## Still open

- The form of the 2015-2025 weights, additional or total, is an open definition question.
- It says the size of each year's pool is still needed.
- Several census descriptions and high-cost thresholds rest on a convention for the year.
- The release lists no known errors for this state.
