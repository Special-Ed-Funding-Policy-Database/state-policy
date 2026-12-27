# New York: how the values were settled

New York paid special education aid through weighted public excess cost aid until 2007 and through a weight of 1.41 inside Foundation Aid from 2008, with separate aid for very high costs. Aid was set aside or frozen in 2002, 2010-2012 and 2021. Our first reading held a base of 24000 dollars in every year, a rate of 49 and no weights for the excess cost years. Later rounds read the state's aid handbooks, entered the weights and foundation amounts and removed the unsupported figures.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NY-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state paid public excess cost aid for pupils with disabilities. Each counted pupil carried an added weight. The district's own expense per pupil and its wealth based aid ratio set the dollar. A high cost aid paid part of the cost of very expensive pupils. | `formula_type` Formula; `max_weight_value` 1.7; `min_weight_value` 0.13; `n_weight_categories` 4; `primary_weight_value` 0.13; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `weight_unit` multiplier; `weight_basis` additional | NY-0001, NY-0007, NY-0005 | NY-R07, NY-R09 |
| 1997 | Public excess cost aid continued with three counted weights. The old 0.13 factor moved out of the counted schedule and stayed in the expense and save harmless calculations. | `formula_type` Formula; `max_weight_value` 1.7; `min_weight_value` 0.9; `n_weight_categories` 3; `primary_weight_value` 0.9; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `weight_unit` multiplier; `weight_basis` additional | NY-0001, NY-0015 | NY-R08, NY-R09 |
| 1998-2001 | Public excess cost aid was the main program. It multiplied the district's approved operating expense per pupil, within a floor and a ceiling, by its aid ratio and its weighted pupils. High cost aid and a summer program paid approved costs on top. | `formula_type` Formula; `max_weight_value` 1.7; `min_weight_value` 0.9; `n_weight_categories` 3; `primary_weight_value` 0.9; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` multiplier; `weight_basis` additional | NY-0019, NY-0022, NY-0024, NY-0018 | NY-R01, NY-R04, NY-R05 |
| 2002 | The budget set aside excess cost aid amounts without a formula. High cost aid continued. | `formula_type` Stipulated; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` na | NY-0052 | NY-R02, NY-R06 |
| 2003-2007 | Weighted public excess cost aid returned. The top weight was 1.68 in 2003 and 1.65 from 2004. | `formula_type` Formula; `max_weight_value` 1.68 and 1.65; `min_weight_value` 0.9; `n_weight_categories` 3; `primary_weight_value` 0.9; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` multiplier; `weight_basis` additional | NY-0055, NY-0064, NY-0073, NY-0036 | NY-R01, NY-R04 |
| 2008-2009 | Foundation Aid replaced the older aids. Pupils with disabilities carried one added weight of 1.41 inside the foundation formula. High cost aid and private placement aid stayed separate. | `formula_type` Formula; `max_weight_value` 1.41; `min_weight_value` 1.41; `n_weight_categories` 1; `primary_weight_value` 1.41; `high_cost_threshold` 10000; `base_perpupil_amount` 5258 and 5410; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` multiplier; `weight_basis` additional | NY-0094, NY-0098, NY-0104 | NY-R01, NY-R03 |
| 2010-2012 | Foundation Aid payable was frozen at the 2008-09 level. High cost aid and approved cost programs continued. | `formula_type` Stipulated; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` na | NY-0117, NY-0124, NY-0130 |  |
| 2013-2020 | Foundation Aid again moved with the formula, with phase in limits. The weight was 1.41. | `formula_type` Formula; `max_weight_value` 1.41; `min_weight_value` 1.41; `n_weight_categories` 1; `primary_weight_value` 1.41; `high_cost_threshold` 10000; `base_perpupil_amount` 8 values from 5961 to 6714; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` multiplier; `weight_basis` additional | NY-0138, NY-0168, NY-0199 | NY-R01, NY-R05 |
| 2021 | Each district received the same Foundation Aid as in 2019-20. Private placement and high cost aid continued. | `formula_type` Stipulated; `high_cost_threshold` 10000; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` na | NY-0204 |  |
| 2022-2025 | Foundation Aid moved with the formula again with the weight of 1.41. | `formula_type` Formula; `max_weight_value` 1.41; `min_weight_value` 1.41; `n_weight_categories` 1; `primary_weight_value` 1.41; `high_cost_threshold` 10000; `base_perpupil_amount` 4 values from 6917 to 8040; `cost_threshold_multiplier` 3; `secondary_rate_pct` 80; `weight_unit` multiplier; `weight_basis` additional | NY-0228, NY-0210, NY-0239 | NY-R01 |

## What changed and why

### 1. Wrong number, `base_perpupil_amount`, fiscal 1995-2009, 2013-2025

- **What was wrong or missing.** The record calls the 24000 dollars a carried base and names no source for it. Where the excess cost formula applied, the base was each district's own expense.
- **How we found it.** Not recorded. A later round read the state's aid handbooks and their table of foundation amounts.
- **What settled it.** The handbooks print the foundation amount for each year. The excess cost formula before 2008 holds no statewide dollar.
- **Rounds and evidence.** R17, R20. Passages NY-0098, NY-0104, NY-0133, NY-0210, NY-0239. Rules NY-R04. Changes NY-H024, NY-H025, NY-H026, NY-H027, NY-H028, NY-H031, NY-H032, NY-H033 and 10 more.
- **What the change log holds.** A reason in words or a quotation for 11 changes and a standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2007 | 24000 | none | R17 blank |
| `base_perpupil_amount` | 2008 | 24000 | none | R17 5258 |
| `base_perpupil_amount` | 2009, 2013-2020, 2022-2025 | 24000 | none | R20 13 values from 5410 to 8040 |
| `base_perpupil_amount` | 2021 | 24000 | R20 6835 | R21 blank |

### 2. Unsupported value removed, `high_cost_rate_pct`, `reimbursement_rate_pct`, fiscal 1995-2006, 2018-2020

- **What was wrong or missing.** A single rate of 49 stood in every year. For 1995-1997 the weighted-formula record is not verified for those years. For 1998-2001 and 2003-2006 the rate varies by district. For 2002 the payment is a fixed allocation. For 2018-2020 the reason is not recorded.
- **How we found it.** Not recorded
- **What settled it.** The formula uses each district's own aid ratio.
- **Rounds and evidence.** R17, R21. Rules NY-R09. Changes NY-H066, NY-H103, NY-H104, NY-H105.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2018-2020 | 49 | none | R21 blank |
| `reimbursement_rate_pct` | 1995-2006 | 49 | none | R17 blank |

### 3. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was 24000 times the weight of 1.41. It was a product that we had derived and not an amount in law. The first correction only changed its unit.
- **How we found it.** A review of the values. The record does not say more.
- **What settled it.** The law gives a weight and no flat amount.
- **Rounds and evidence.** R02, R08. Changes NY-H110, NY-H111.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 33.84 | R02 33840 | R08 blank |

### 4. Wrong unit, `high_cost_threshold`, fiscal 2021-2024

- **What was wrong or missing.** The amount was stored in the wrong scale.
- **How we found it.** A review noted that the adjacent years held the full dollar value.
- **What settled it.** The state's notice of the 10000 dollar threshold.
- **Rounds and evidence.** R08. Passages NY-0213. Changes NY-H067.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2021-2024 | 10 | none | R08 10000 |

### 5. Missing value, `cost_threshold_multiplier`, `high_cost_threshold`, fiscal 1998-2025

- **What was wrong or missing.** The values were empty, so nothing earlier was contradicted.
- **How we found it.** A later search of the saved handbooks for the high cost terms.
- **What settled it.** The aid formula deducts three times the district's expense. The eligibility test names the lesser of 10000 dollars or four times. We keep 10000 as a written convention from 2002.
- **Rounds and evidence.** R21. Passages NY-0005, NY-0024, NY-0041, NY-0213. Rules NY-R05, NY-R06. Changes NY-H045, NY-H046, NY-H047, NY-H048, NY-H068, NY-H069, NY-H070, NY-H071.
- **What the change log holds.** A reason in words or a quotation for 8 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1998-2025 | blank | none | R21 3 |
| `high_cost_threshold` | 1998-2017, 2025 | blank | none | R21 10000 |

### 6. Missing value, `secondary_rate_pct`, fiscal 1998-2025

- **What was wrong or missing.** The rate for the July and August program was empty.
- **How we found it.** A later search of the saved handbooks.
- **What settled it.** The handbooks print 80 percent state aid for the summer part of twelve month programs.
- **Rounds and evidence.** R21. Passages NY-0018, NY-0072. Changes NY-H106, NY-H107, NY-H108, NY-H109.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1998-2025 | blank | none | R21 80 |

### 7. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 1995-2006

- **What was wrong or missing.** The first reading held no weights for a program that weighted pupils. The count of 0 was blanked before the weights were entered.
- **How we found it.** A later pass that read the handbooks year by year.
- **What settled it.** Each handbook prints the weights of the placement categories. For 1998 to 2007 one clause names several placements under one weight and counts once, and two more entries share a weight of 0.90.
- **Rounds and evidence.** R02, R17. Passages NY-0019, NY-0022, NY-0036, NY-0055, NY-0064, NY-0073. Rules NY-R01. Changes NY-H073, NY-H074, NY-H075, NY-H081, NY-H088, NY-H089, NY-H096.
- **What the change log holds.** A reason in words or a quotation for 6 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1998-2001, 2003-2006 | blank | none | R17 3 values from 1.65 to 1.7 |
| `min_weight_value` | 1998-2001, 2003-2006 | blank | none | R17 0.9 |
| `n_weight_categories` | 1995-1997 | 0 | R02 blank | R28 4 and 3 |
| `n_weight_categories` | 1998-2001, 2003-2006 | 0 | R02 blank | R17 3 |
| `n_weight_categories` | 2002 | 0 | none | R02 blank |
| `primary_weight_value` | 1998-2001, 2003-2006 | blank | none | R17 0.9 |

### 8. Wrong year, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 2007

- **What was wrong or missing.** The weight of the Foundation Aid formula was stored one year before that formula first paid.
- **How we found it.** A later pass that read the handbooks year by year.
- **What settled it.** Foundation Aid first paid in fiscal 2008. Fiscal 2007 still used excess cost aid.
- **Rounds and evidence.** R17. Passages NY-0073, NY-0094. Rules NY-R03. Changes NY-H076, NY-H082, NY-H090, NY-H097.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2007 | 1.41 | none | R17 1.65 |
| `min_weight_value` | 2007 | 1.41 | none | R17 0.9 |
| `n_weight_categories` | 2007 | 1 | none | R17 3 |
| `primary_weight_value` | 2007 | 1.41 | none | R17 0.9 |

### 9. Label, `formula_type`, fiscal 1998-2001, 2003-2009, 2013-2014

- **What was wrong or missing.** The main aid was labelled as reimbursement of high costs although it weighted identified pupils. Later moves between weighted, hybrid and formula followed changes in our labelling rules.
- **How we found it.** A later pass that read the handbooks. The later label moves came from a check of the cells and from reviews of the labelling rules.
- **What settled it.** The main program is a weighted formula. High cost aid is a smaller separate program.
- **Rounds and evidence.** R17, R19, R20. Passages NY-0026, NY-0043. Rules NY-R04. Changes NY-H050, NY-H052, NY-H054, NY-H056, NY-H057.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1998-1999 | High-cost reimbursement | R17 Weighted | R20 Formula |
| `formula_type` | 2000-2001, 2003-2006 | High-cost reimbursement | R17 Weighted → R19 Hybrid | R20 Formula |
| `formula_type` | 2007-2008 | Weighted | R19 Hybrid | R20 Formula |
| `formula_type` | 2009, 2013-2014 | Weighted | none | R20 Formula |

### 10. Label, `formula_type`, `weight_unit`, fiscal 2002

- **What was wrong or missing.** The year had no allocation formula. The label then moved from stipulated to hybrid and back. The change rows give no reason for the move to hybrid.
- **How we found it.** A later pass read a report of the state board on fiscal 2002.
- **What settled it.** The report states that the 2001-02 budget set amounts aside and did not allocate by formula. The weight printed in advance for that year was not paid.
- **Rounds and evidence.** R17, R19, R20. Passages NY-0052. Rules NY-R02. Changes NY-H051, NY-H053, NY-H058, NY-H115, NY-H116, NY-H118.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a standard note on how the value was checked for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2002 | High-cost reimbursement | R17 Stipulated → R19 Hybrid | R20 Stipulated |
| `weight_unit` | 2002 | blank | R03 multiplier → R17 na → R19 multiplier | R20 na |

### 11. Definition, `formula_type`, fiscal 2015-2025

- **What was wrong or missing.** Nothing was wrong in the final label. One round counted private placement aid as a second main channel. A later rule treated it as a smaller separate program.
- **How we found it.** A review of the labelling rule.
- **What settled it.** The main program is the weighted Foundation Aid. Private placement aid is an addition, as in the earlier years.
- **Rounds and evidence.** R20, R21. Passages NY-0168, NY-0190. Changes NY-H061, NY-H062, NY-H063.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2015-2025 | Formula | R20 Hybrid | R21 Formula and Stipulated |

### 12. Definition, `base_perpupil_amount`, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_unit`, fiscal 2010-2012, 2021

- **What was wrong or missing.** The formula was printed but did not operate. Districts received the amount of an earlier year. For 2021 the base had first been replaced by 6835 and then blanked.
- **How we found it.** A review that read the freeze notes in the handbooks.
- **What settled it.** Our rule that a frozen year holds no weight or base.
- **Rounds and evidence.** R20, R21. Passages NY-0117, NY-0124, NY-0130, NY-0204. Changes NY-H029, NY-H030, NY-H044, NY-H059, NY-H060, NY-H064, NY-H077, NY-H078 and 13 more.
- **What the change log holds.** A reason in words or a quotation for 20 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2010-2012 | 24000 | none | R20 blank |
| `base_perpupil_amount` | 2021 | 24000 | R20 6835 | R21 blank |
| `formula_type` | 2010-2012 | Weighted | none | R20 Stipulated |
| `formula_type` | 2021 | Formula | R20 Hybrid | R21 Stipulated |
| `max_weight_value` | 2010-2012, 2021 | 1.41 | none | R20 blank |
| `min_weight_value` | 2010-2012, 2021 | 1.41 | none | R20 blank |
| `n_weight_categories` | 2010-2012, 2021 | 1 | none | R20 blank |
| `primary_weight_value` | 2010-2012, 2021 | 1.41 | none | R20 blank |
| `weight_unit` | 2010-2012, 2021 | blank | R03 multiplier | R20 na |

### 13. Missing value, `cost_threshold_multiplier`, `formula_type`, `high_cost_threshold`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_basis`, `weight_unit`, fiscal 1995-1997

- **What was wrong or missing.** The handbooks of these years had not been recovered. The label and weight unit were blanked for lack of a record and then filled. We had also declined to carry the 1998 formula back.
- **How we found it.** The handbooks for 1994-95 to 1996-97 were read in the last rounds.
- **What settled it.** Each handbook prints the weights and the high cost formula. Two readings without sight of the proposed values agreed on fiscal 1997.
- **Rounds and evidence.** R20, R28. Passages NY-0001, NY-0005, NY-0007, NY-0015. Rules NY-R07, NY-R08, NY-R09. Changes NY-H049, NY-H055, NY-H065, NY-H072, NY-H080, NY-H086, NY-H087, NY-H094 and 6 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 12 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995-1997 | blank | none | R28 3 |
| `formula_type` | 1995-1997 | High-cost reimbursement | R20 blank | R28 Formula |
| `high_cost_threshold` | 1995-1997 | blank | none | R28 10000 |
| `max_weight_value` | 1995-1997 | blank | none | R28 1.7 |
| `min_weight_value` | 1995-1997 | blank | none | R28 0.13 and 0.9 |
| `n_weight_categories` | 1995-1997 | 0 | R02 blank | R28 4 and 3 |
| `primary_weight_value` | 1995-1997 | blank | none | R28 0.13 and 0.9 |
| `weight_basis` | 1995-1997 | blank | none | R28 additional |
| `weight_unit` | 1995-1997 | blank | R03 multiplier → R20 na | R28 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2002 | High-cost reimbursement | R17 Stipulated → R19 Hybrid | R20 Stipulated |
| `formula_type` | 2015-2020, 2022-2025 | Formula | R20 Hybrid | R21 Formula |
| `weight_unit` | 1995-1997 | blank | R03 multiplier → R20 na | R28 multiplier |
| `weight_unit` | 2002 | blank | R03 multiplier → R17 na → R19 multiplier | R20 na |

## Other changes

25 of the 122 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 23, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The dollar threshold of 10000 from 2002 to 2025 is a convention. It is not a verified boundary for every district and year.
- Whether a second reimbursement rate applied in 1995-1997 is not established.
- Declassification aid, save harmless aid, the summer program and agency placement aid are printed for 1995-1997 but are stored only from 1998.
