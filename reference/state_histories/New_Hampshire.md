# New Hampshire: how the values were settled

New Hampshire paid through a weighted foundation aid formula until 1999, then through adequacy grants with a weight, then through targeted aid for eligible towns, and from 2010 mainly through a flat amount per special education pupil. It also repaid part of very high pupil costs throughout. Our first reading stored the high-cost multiples 3.5 and 10 as pupil weights. A July 2026 review moved them to the high-cost columns and entered the per-pupil amounts. Later rounds filled thresholds and paid shares from department worksheets, moved base costs to the base column and relabelled formula types by rule.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NH-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1999 | The state paid special education basic aid through its foundation aid formula. The 1999 values are carried from the earlier years. The formula weighted pupils by type of program and also used district property wealth, income and tax effort. A separate catastrophic aid program paid 80 percent of a pupil's cost above 3 1/2 times the state average and all cost above 10 times. The education department paid court-ordered placement costs above 3 times the average. In 1999 a new law repealed foundation aid but kept the April 1999 payment. | `formula_type` Formula; `max_weight_value` 2.57; `min_weight_value` 2.12; `n_weight_categories` 2; `primary_weight_value` 2.12; `high_cost_threshold` 5 values from 17563 to 20304; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 98.5, blank in other years; `weight_unit` multiplier; `weight_basis` total | NH-0003, NH-0009, NH-0137, NH-0138, NH-0011, NH-0004 | US-R45, NH-R02, NH-R04 |
| 2000-2004 | Adequate education grants gave each disabled child an additional weight of 1.0 on a statewide base cost per pupil. Catastrophic aid for high-cost pupils continued beside the grants. | `formula_type` Formula; `max_weight_value` 1; `min_weight_value` 1; `n_weight_categories` 1; `primary_weight_value` 1; `high_cost_threshold` 5 values from 20860.98 to 26744.97; `base_perpupil_amount` 3 values from 3201 to 3390; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 92.135, blank in other years; `weight_unit` multiplier; `weight_basis` additional | NH-0017, NH-0018, NH-0021, NH-0033, NH-0034, NH-0031 | US-R08, US-R09, NH-R06 |
| 2005 | Our reading is that the grant formula of this year had no special education term. Catastrophic aid was the special education program that paid by pupil cost. | `formula_type` High-cost reimbursement; `high_cost_threshold` 28403.59; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 69.5598; `weight_unit` na | NH-0036, NH-0037 | US-R02 |
| 2006-2009 | Targeted aid went only to towns that passed limits on property value and family income. In 2006 it paid 0.95 times a per-pupil amount for each disabled pupil. The 2007 grants repeated 2006. In 2008 an appropriation of $100 million was divided among disabled pupils of eligible towns. The 2009 grants repeated 2008. | `formula_type` Formula or Stipulated or Categorical; `max_weight_value` 0.95 and 3858.6499, blank in other years; `min_weight_value` 0.95 and 3858.6499, blank in other years; `n_weight_categories` 1, blank in other years; `primary_weight_value` 0.95, blank in other years; `sped_perpupil_amount` 3858.6499, blank in other years; `high_cost_threshold` 4 values from 32307.1 to 38683.79; `base_perpupil_amount` 4123, blank in other years; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 90.745, blank in other years; `weight_unit` multiplier or na or dollar_tier; `weight_basis` additional, blank in other years | NH-0038, NH-0042, NH-0045, NH-0047, NH-0050, NH-0053 | NH-R01, NH-R10, US-R38 |
| 2010-2013 | A new formula added $1,856 for each special education pupil to the cost of adequacy in 2010 and 2011. Total grants were still subject to a ceiling and a hold harmless grant in 2010. In 2012 and 2013 each town's grant was held at its 2011 amount. | `formula_type` Categorical and Stipulated; `max_weight_value` 1856, blank in other years; `min_weight_value` 1856, blank in other years; `n_weight_categories` 1, blank in other years; `sped_perpupil_amount` 1856, blank in other years; `high_cost_threshold` 4 values from 41060.85 to 46259.89; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 4 values from 69.016 to 85.1186; `weight_unit` dollar_tier and na | NH-0058, NH-0059, NH-0060, NH-0064 | US-R38, US-R02 |
| 2014-2018 | The formula added a flat amount for each special education pupil. The passages for 2014 to 2017 also print a ceiling on the growth of a town's total grant. Catastrophic aid continued and took the name special education aid. | `formula_type` Categorical; `max_weight_value` 3 values from 1881.98 to 1956.09; `min_weight_value` 3 values from 1881.98 to 1956.09; `n_weight_categories` 1; `sped_perpupil_amount` 3 values from 1881.98 to 1956.09; `high_cost_threshold` 5 values from 47555.97 to 53731.05; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 5 values from 72.4 to 75.482; `weight_unit` dollar_tier | NH-0068, NH-0071, NH-0073, NH-0075, NH-0076, NH-0079, NH-0080, NH-0087 | US-R02 |
| 2019-2025 | The formula added a flat amount for each special education pupil and special education aid repaid part of high costs. From 2023 the state also paid episode of treatment placements in full. | `formula_type` Categorical; `max_weight_value` 5 values from 1956.09 to 2142; `min_weight_value` 5 values from 1956.09 to 2142; `n_weight_categories` 1; `sped_perpupil_amount` 5 values from 1956.09 to 2142; `high_cost_threshold` 6 values from 55313.58 to 69697.81; `cost_threshold_multiplier` 3.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 80; `realized_rate_pct` 5 values from 68.79 to 98.2763, blank in other years; `weight_unit` dollar_tier | NH-0087, NH-0094, NH-0099, NH-0109, NH-0115, NH-0119, NH-0103, NH-0117 | US-R02, US-R09, NH-R04 |

## What changed and why

### 1. Wrong column, `primary_weight_value`, `min_weight_value`, `max_weight_value`, `weight_unit`, `cost_threshold_multiplier`, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 1995-2025

- **What was wrong or missing.** The multiples that start catastrophic aid had been stored as pupil weights and as a dollar threshold. They are not rewards for identifying a child. The multiple and share for 1995 to 1998 were filled later.
- **How we found it.** We questioned an implausibly large maximum reward in the data. The July 2026 review that followed corrected the weight columns. A June 2026 units check by a model led to the blank in the dollar column. The 1995 to 1998 fill cites the state audit of catastrophic aid.
- **What settled it.** The catastrophic aid law pays 80 percent above three and a half times the state average and all cost above ten times. The audit counts payment a year after cost.
- **Rounds and evidence.** R08, R09, R20. Passages NH-0011, NH-0025. Rules US-R12. Changes NH-H036, NH-H037, NH-H052, NH-H053, NH-H058, NH-H091, NH-H109, NH-H135 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995-1998 | blank | none | R20 3.5 |
| `cost_threshold_multiplier` | 1999-2006, 2008-2025 | blank | none | R09 3.5 |
| `cost_threshold_multiplier` | 2007 | blank | R09 3.5 → R20 blank | R21 3.5 |
| `high_cost_rate_pct` | 1995-1998 | blank | none | R20 80 |
| `high_cost_rate_pct` | 1999-2000, 2012-2024 | blank | none | R09 80 |
| `high_cost_rate_pct` | 2001-2011 | blank | R09 80 → R20 blank | R21 80 |
| `high_cost_threshold` | 1995-1998 | 3.5 | R08 blank | R21 4 values from 17563 to 19817 |
| `max_weight_value` | 1999 | 10 | R09 blank → R20 8.72 | R21 2.57 |
| `max_weight_value` | 2000-2004, 2008, 2010-2011, 2014-2025 | 10 | R09 blank | R21 10 values from 1 to 3858.6499 |
| `max_weight_value` | 2005, 2007, 2009, 2012-2013 | 10 | none | R09 blank |
| `max_weight_value` | 2006 | 10 | R09 blank | R20 0.95 |
| `min_weight_value` | 1999, 2006 | 3.5 | R09 blank | R20 2.12 and 0.95 |
| `min_weight_value` | 2000-2004, 2008, 2010-2011, 2014-2025 | 3.5 | R09 blank | R21 10 values from 1 to 3858.6499 |
| `min_weight_value` | 2005, 2007, 2009, 2012-2013 | 3.5 | none | R09 blank |
| `primary_weight_value` | 1999, 2006 | 3.5 | R09 blank | R20 2.12 and 0.95 |
| `primary_weight_value` | 2000-2004 | 3.5 | R09 blank | R21 1 |
| `primary_weight_value` | 2005, 2007-2025 | 3.5 | none | R09 blank |
| `weight_unit` | 1999, 2006 | blank | R03 multiplier → R09 na | R20 multiplier |
| `weight_unit` | 2000-2004, 2010-2011, 2014, 2020-2025 | blank | R03 multiplier → R09 na → R19 multiplier or na_categorical or dollar_tier → R20 na | R21 multiplier and dollar_tier |
| `weight_unit` | 2005, 2007, 2009 | blank | R03 multiplier | R09 na |
| `weight_unit` | 2008, 2015-2019 | blank | R03 multiplier → R09 na | R21 dollar_tier |
| `weight_unit` | 2012-2013 | blank | R03 multiplier → R09 na → R19 na_categorical | R20 na |

### 2. Missing value, `sped_perpupil_amount`, fiscal 2000-2004, 2010-2024

- **What was wrong or missing.** The amount a district got for one more child was absent from the data. A later round blanked the 2000 to 2004 entries because they are the base cost per pupil. It also blanked the 2012 to 2013 entries.
- **How we found it.** The July 2026 review of the weight columns found it.
- **What settled it.** The state's grant explanations and the grant statute.
- **Rounds and evidence.** R09. Passages NH-0021, NH-0034, NH-0059, NH-0071, NH-0079, NH-0087, NH-0094, NH-0099, NH-0109. Changes NH-H162, NH-H163, NH-H164, NH-H166, NH-H167, NH-H168, NH-H169, NH-H170 and 2 more.
- **What the change log holds.** Nothing for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2000-2004, 2012-2013 | blank | R09 4 values from 1856 to 3390 | R21 blank |
| `sped_perpupil_amount` | 2010-2011, 2016-2024 | blank | none | R09 6 values from 1856 to 2100 |
| `sped_perpupil_amount` | 2014-2015 | blank | R09 1886 | R20 1881.98 |

### 3. Wrong number, `base_perpupil_amount`, `sped_perpupil_amount`, `high_cost_threshold`, `n_weight_categories`, fiscal 2014-2015, 2025

- **What was wrong or missing.** The 2025 base and amount did not match the grant sheet. The 2025 count included the regular base rate. The 2014 to 2015 figure was a midpoint that stood in until the sheet was found. The record files the old 2025 threshold as a gap in evidence and does not call it wrong. The 2025 base was later taken out again for a different reason.
- **How we found it.** A check by a model found the 2025 base and amount. A second reading found the 2014 to 2015 figure. A later reading of the records gave the threshold and the count.
- **What settled it.** The department's grant sheets and its 2025 disbursement table print the figures.
- **Rounds and evidence.** R08, R20, R21. Passages NH-0071, NH-0075, NH-0118, NH-0119, NH-0121, NH-0136. Rules US-R05, US-R28. Changes NH-H029, NH-H161, NH-H174, NH-H059, NH-H134.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 7356 | R08 4182 | R21 blank |
| `high_cost_threshold` | 2025 | 72131 | none | R20 69697.81 |
| `n_weight_categories` | 2025 | 2 | none | R21 1 |
| `sped_perpupil_amount` | 2014-2015 | blank | R09 1886 | R20 1881.98 |
| `sped_perpupil_amount` | 2025 | 22068 | none | R08 2142 |

### 4. Unsupported value removed, `base_perpupil_amount`, `census_pct`, `n_weight_categories`, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The stored base equalled a year number and had no source. The records give no reason for the other three removals. The 80 percent share of catastrophic aid stays in the high-cost share column.
- **How we found it.** A second check by a model found the base figure. For the others, not recorded.
- **What settled it.** No document supported the base figure. For the others, not recorded.
- **Rounds and evidence.** R02, R08, R20. Changes NH-H028, NH-H035, NH-H125, NH-H159.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1999, 2005, 2007-2024 | 1995 | none | R08 blank |
| `base_perpupil_amount` | 2000-2004 | 1995 | R08 blank | R21 3 values from 3201 to 3390 |
| `base_perpupil_amount` | 2006 | 1995 | R08 blank | R23 4123 |
| `census_pct` | 2018-2020 | 100 | none | R02 blank |
| `n_weight_categories` | 1999 | 0 | R02 blank → R20 5 | R21 2 |
| `n_weight_categories` | 2000-2004, 2008, 2010-2011, 2014-2024 | 0 | R02 blank | R21 1 |
| `n_weight_categories` | 2005, 2007, 2009, 2012-2013 | 0 | none | R02 blank |
| `n_weight_categories` | 2006 | 0 | R02 blank | R20 1 |
| `reimbursement_rate_pct` | 1995-2025 | 80 | none | R20 blank |

### 5. Wrong column, `base_perpupil_amount`, `sped_perpupil_amount`, fiscal 2000-2004, 2025

- **What was wrong or missing.** The 2000 to 2004 figures were the base cost that the special education weight multiplied. The 2025 base was right as a regular base but no special education weight multiplied it. The record files the blanks as value errors.
- **How we found it.** Not recorded
- **What settled it.** The base column holds the amount that weights multiply. A product that no document prints is not stored as a special education amount.
- **Rounds and evidence.** R21. Passages NH-0017, NH-0021, NH-0034, NH-0119. Rules US-R08, US-R09, US-R23. Changes NH-H030, NH-H031, NH-H032, NH-H033, NH-H175, NH-H176, NH-H177.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2000-2004 | 1995 | R08 blank | R21 3 values from 3201 to 3390 |
| `base_perpupil_amount` | 2025 | 7356 | R08 4182 | R21 blank |
| `sped_perpupil_amount` | 2000-2004 | blank | R09 3 values from 3201 to 3390 | R21 blank |

### 6. Definition, `formula_type`, `sped_perpupil_amount`, fiscal 2005, 2012-2013

- **What was wrong or missing.** These years had no grant term that moved with the count of special education pupils. In 2005 the formula had no such term. In 2012 to 2013 each town's grant was fixed at its 2011 total. An amount of 0 stored for 2005 was later blanked because the column does not apply, which does not mean that 0 misstated the payment.
- **How we found it.** A July 2026 review found the 2005 gap. A later check of each cell changed the 2005 label. For 2012 to 2013 the grant text for the biennium was read.
- **What settled it.** With no formula term the high-cost program sets the type of 2005. Grants held at earlier totals are a stipulated amount.
- **Rounds and evidence.** R09, R19, R21. Passages NH-0036, NH-0064. Rules US-R02, US-R23, US-R09, US-R38. Changes NH-H040, NH-H041, NH-H165, NH-H178, NH-H051, NH-H179.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 1 change, a reference to a working file for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2005 | Formula | R09 No separate SPED allocation | R19 High-cost reimbursement |
| `formula_type` | 2012-2013 | Formula | R19 Categorical | R21 Stipulated |
| `sped_perpupil_amount` | 2005, 2012-2013 | blank | R09 0 and 1856 | R21 blank |

### 7. Definition, `formula_type`, fiscal 1995-1998, 2007-2025

- **What was wrong or missing.** The labels did not follow the funded programs of the year. A check first labelled 2015 to 2019 and 2025 Hybrid because high-cost aid ran beside a flat amount. The next round changed those years to Categorical.
- **How we found it.** A check of each cell against the sources gave the labels of the first round. The reasons for the changes of the second round are not recorded.
- **What settled it.** Under the public rule a high-cost layer on top of the main program does not make a year Hybrid. The 2007 and 2009 grants repeated the year before.
- **Rounds and evidence.** R19, R20. Passages NH-0003, NH-0045, NH-0050, NH-0053, NH-0073, NH-0115, NH-0119, NH-0137. Rules US-R02, US-R38. Changes NH-H042, NH-H043, NH-H044, NH-H045, NH-H046, NH-H047, NH-H048, NH-H049 and 1 more.
- **What the change log holds.** A standard note on how the value was checked for 4 changes and a reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1998, 2007-2009 | Reimbursement and Formula | none | R20 Formula or Stipulated or Categorical |
| `formula_type` | 2010-2011, 2014, 2020-2024 | Formula | none | R19 Categorical |
| `formula_type` | 2012-2013 | Formula | R19 Categorical | R21 Stipulated |
| `formula_type` | 2015-2019, 2025 | Formula | R19 Hybrid | R20 Categorical |

### 8. Missing value, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, `weight_unit`, `base_perpupil_amount`, `sped_perpupil_amount`, fiscal 1995-1999, 2006, 2008

- **What was wrong or missing.** The weights of the foundation formula and the values of targeted aid were absent. The July 2026 round had recorded 2006 to 2009 as gaps.
- **How we found it.** A later reading of the saved records gave the 2006 base. For the other values, not recorded.
- **What settled it.** The state audit office's table of formula weights, the 2005 law on targeted aid and the department's 2008 explanation.
- **Rounds and evidence.** R20, R23. Passages NH-0038, NH-0042, NH-0050, NH-0123, NH-0125, NH-0127, NH-0137. Rules NH-R01, US-R08. Changes NH-H092, NH-H110, NH-H126, NH-H136, NH-H180, NH-H191, NH-H093, NH-H111 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2006 | 1995 | R08 blank | R23 4123 |
| `max_weight_value` | 1995-1998 | blank | R20 8.72 | R21 2.57 |
| `max_weight_value` | 1999 | 10 | R09 blank → R20 8.72 | R21 2.57 |
| `max_weight_value` | 2006 | 10 | R09 blank | R20 0.95 |
| `min_weight_value` | 1995-1998 | blank | none | R20 2.12 |
| `min_weight_value` | 1999, 2006 | 3.5 | R09 blank | R20 2.12 and 0.95 |
| `n_weight_categories` | 1995-1998 | blank | R20 5 | R21 2 |
| `n_weight_categories` | 1999 | 0 | R02 blank → R20 5 | R21 2 |
| `n_weight_categories` | 2006 | 0 | R02 blank | R20 1 |
| `primary_weight_value` | 1995-1998 | blank | none | R20 2.12 |
| `primary_weight_value` | 1999, 2006 | 3.5 | R09 blank | R20 2.12 and 0.95 |
| `sped_perpupil_amount` | 2008 | blank | none | R20 3858.6499 |
| `weight_basis` | 1995-1999, 2006 | blank | none | R20 total and additional |
| `weight_unit` | 1999, 2006 | blank | R03 multiplier → R09 na | R20 multiplier |

### 9. Definition, `max_weight_value`, `n_weight_categories`, fiscal 1995-1999

- **What was wrong or missing.** Nothing was misread. The preschool day, out-of-district and residential weights now count as separate smaller programs.
- **How we found it.** A change of definition applied to all states.
- **What settled it.** Entries only for preschool pupils or for pupils placed outside the district do not belong to the main pupil schedule.
- **Rounds and evidence.** R21. Passages NH-0005, NH-0006, NH-0008, NH-0137. Rules US-R45, US-R44, US-R05, US-R06. Changes NH-H094, NH-H095, NH-H128, NH-H129.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1998 | blank | R20 8.72 | R21 2.57 |
| `max_weight_value` | 1999 | 10 | R09 blank → R20 8.72 | R21 2.57 |
| `n_weight_categories` | 1995-1998 | blank | R20 5 | R21 2 |
| `n_weight_categories` | 1999 | 0 | R02 blank → R20 5 | R21 2 |

### 10. Missing value, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, fiscal 2000-2004, 2008, 2010-2011, 2014-2025

- **What was wrong or missing.** The statutory weight and the dollar schedule had not been entered in the schedule columns.
- **How we found it.** A second reader matched the schedule of each year.
- **What settled it.** The 1999 law gives a disabled child an additional weight of 1.0. The 2004 audit states the same thing as a total of 2.0. The department's grant sheets print one dollar amount for each later year.
- **Rounds and evidence.** R21. Passages NH-0017, NH-0018, NH-0033, NH-0058, NH-0071, NH-0079, NH-0087, NH-0094, NH-0099, NH-0115, NH-0119, NH-0124. Rules US-R05, US-R06, US-R07, US-R50. Changes NH-H096, NH-H097, NH-H098, NH-H099, NH-H100, NH-H101, NH-H102, NH-H103 and 28 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 31 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2000-2004, 2008, 2010-2011, 2014-2025 | 10 | R09 blank | R21 10 values from 1 to 3858.6499 |
| `min_weight_value` | 2000-2004, 2008, 2010-2011, 2014-2025 | 3.5 | R09 blank | R21 10 values from 1 to 3858.6499 |
| `n_weight_categories` | 2000-2004, 2008, 2010-2011, 2014-2024 | 0 | R02 blank | R21 1 |
| `primary_weight_value` | 2000-2004 | 3.5 | R09 blank | R21 1 |
| `weight_basis` | 2000-2004 | blank | none | R21 additional |

### 11. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit followed whether the weight columns held anything. Two rounds set it to none when the columns were empty, although a schedule existed. The record files the October step as a value error and the restoring step as a process fix.
- **How we found it.** A check of each cell and then a recalculation from the stored weights.
- **What settled it.** The unit describes the stored minimum and maximum weights.
- **Rounds and evidence.** R03, R19, R20, R21. Changes NH-H185, NH-H187, NH-H188, NH-H189, NH-H190, NH-H192, NH-H193, NH-H194 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes, a standard note on how the value was checked for 4 changes, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1998 | blank | none | R03 multiplier |
| `weight_unit` | 1999, 2006 | blank | R03 multiplier → R09 na | R20 multiplier |
| `weight_unit` | 2000-2004, 2010-2011, 2014, 2020-2025 | blank | R03 multiplier → R09 na → R19 multiplier or na_categorical or dollar_tier → R20 na | R21 multiplier and dollar_tier |
| `weight_unit` | 2005, 2007, 2009 | blank | R03 multiplier | R09 na |
| `weight_unit` | 2008, 2015-2019 | blank | R03 multiplier → R09 na | R21 dollar_tier |
| `weight_unit` | 2012-2013 | blank | R03 multiplier → R09 na → R19 na_categorical | R20 na |

### 12. Unsupported value removed, `high_cost_rate_pct`, `cost_threshold_multiplier`, fiscal 2001-2011

- **What was wrong or missing.** Neither value was wrong. Both were taken out until a document for the year was read and then put back.
- **How we found it.** A rebuild blanked values with no document for the year.
- **What settled it.** Department worksheets and the state audit office's accounts. Where a year had no document of its own, the value was continued between two records that agree.
- **Rounds and evidence.** R20, R21. Passages NH-0025, NH-0027, NH-0036, NH-0041, NH-0048, NH-0052. Rules US-R11, US-R13, US-R53, US-R50. Changes NH-H038, NH-H039, NH-H054, NH-H055, NH-H056, NH-H057.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2007 | blank | R09 3.5 → R20 blank | R21 3.5 |
| `high_cost_rate_pct` | 2001-2011 | blank | R09 80 → R20 blank | R21 80 |

### 13. Missing value, `high_cost_threshold`, fiscal 1995-2024

- **What was wrong or missing.** The dollar thresholds were absent. A public rule also records a year shift. An earlier decision had stored the next year's figure in 1995 to 1998 and left 1999 blank. Those figures do not appear in the change records. The 2003 product had three decimals and was later rounded once to cents.
- **How we found it.** A search of the saved records and later readings of them. A review found the year shift. The 2007 figure was read from the page image of a state history because the machine-read text showed a wrong last digit.
- **What settled it.** The state audit keys its table to the year of cost and says the state paid in the following year. The department's worksheets, a manual and district rows give the later figures. For 2003 and 2004 we multiplied the printed average cost by the statutory multiple.
- **Rounds and evidence.** R21, R23, R24, R25, R28. Passages NH-0001, NH-0012, NH-0013, NH-0014, NH-0016, NH-0020, NH-0022, NH-0026, NH-0028, NH-0030, NH-0036, NH-0041, NH-0046, NH-0048, NH-0052, NH-0056, NH-0062, NH-0065, NH-0067, NH-0069, NH-0072, NH-0077, NH-0082, NH-0085, NH-0090, NH-0092, NH-0096, NH-0098, NH-0104, NH-0112. Rules NH-R02, NH-R05, NH-R06, NH-R07, NH-R08, NH-R10, US-R13, US-R68. Changes NH-H060, NH-H061, NH-H062, NH-H063, NH-H064, NH-H065, NH-H066, NH-H067 and 23 more.
- **What the change log holds.** A reason in words or a quotation for 20 changes, a standard note on how the value was checked for 10 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 1995-1998 | 3.5 | R08 blank | R21 4 values from 17563 to 19817 |
| `high_cost_threshold` | 1999, 2001-2002, 2004-2006, 2008-2011 | blank | none | R21 10 values from 20304 to 42505.33 |
| `high_cost_threshold` | 2000, 2012-2017, 2020-2024 | blank | none | R23 11 values from 20860.98 to 66619.28 |
| `high_cost_threshold` | 2003 | blank | R21 25421.165 | R25 25421.17 |
| `high_cost_threshold` | 2007 | blank | none | R28 34210.86 |
| `high_cost_threshold` | 2018-2019 | blank | none | R24 53731.05 and 55313.58 |

### 14. Missing value, `realized_rate_pct`, fiscal 1998, 2004-2005, 2009-2020, 2023-2025

- **What was wrong or missing.** The paid shares were absent.
- **How we found it.** Searches and later readings of the department's worksheets.
- **What settled it.** The share applied in each year's worksheet. In 2012 the column heading governed over a different footnote. In 2018 the payment record governed over a later table.
- **Rounds and evidence.** R21, R22, R23, R24. Passages NH-0015, NH-0032, NH-0037, NH-0051, NH-0055, NH-0061, NH-0066, NH-0067, NH-0070, NH-0074, NH-0078, NH-0081, NH-0084, NH-0089, NH-0093, NH-0102, NH-0113, NH-0120. Rules NH-R03, US-R60, US-R67, US-R68, US-R11. Changes NH-H141, NH-H142, NH-H143, NH-H144, NH-H145, NH-H146, NH-H147, NH-H148 and 10 more.
- **What the change log holds.** A reason in words or a quotation for 17 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1998, 2004-2005, 2009-2011, 2025 | blank | none | R21 7 values from 68.79 to 98.5 |
| `realized_rate_pct` | 2012, 2018 | blank | none | R24 69.016 and 72.4 |
| `realized_rate_pct` | 2013-2017, 2019, 2023-2024 | blank | none | R22 8 values from 70.2208 to 98.2763 |
| `realized_rate_pct` | 2020 | blank | none | R23 94.4728155 |

### 15. Missing value, `secondary_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The second state share was absent.
- **How we found it.** A later reading of the law.
- **What settled it.** The department bears all cost of a court-ordered placement above three times the state average. The law prints no percent, so 100 is our reading of the words any costs.
- **Rounds and evidence.** R24. Passages NH-0004, NH-0029, NH-0086, NH-0114. Rules NH-R04, US-R12. Changes NH-H160.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-2025 | blank | none | R24 100 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1999, 2006 | blank | R03 multiplier → R09 na | R20 multiplier |
| `weight_unit` | 2000-2004, 2010-2011, 2014, 2020-2025 | blank | R03 multiplier → R09 na → R19 multiplier or na_categorical or dollar_tier → R20 na | R21 multiplier and dollar_tier |
| `weight_unit` | 2012-2013 | blank | R03 multiplier → R09 na → R19 na_categorical | R20 na |
| `cost_threshold_multiplier` | 2007 | blank | R09 3.5 → R20 blank | R21 3.5 |
| `high_cost_rate_pct` | 2001-2011 | blank | R09 80 → R20 blank | R21 80 |

## Other changes

27 of the 199 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 27. `value_history.csv` lists them.

## Still open

- The 2001 threshold of 22,177.54 rests on a document we do not hold. Another state list gives 24,020.08 for the school year ending in 2001 and the database uses that for 2002.
- The 2025 threshold of 69,697.81 and the 2025 paid share of 68.79 percent rest on documents we do not hold.
- 2021 and 2022 both hold 59,217.97. A report gives 62,949.81 for the later year and we kept the payment record. The 2021 figure comes from a manual headed state fiscal year 2020-2021.
- A later history prints 36,317.26 for 2008. The release keeps the worksheet's 36,317.36.
- The 2018 and 2019 thresholds are computed from district rows with no memo that prints them. One cross-check for 2018 differs by 1.3 percent for an unknown reason.
- No paid share is stored for 1995 to 1997, 1999 to 2002, 2006 to 2008 and 2021 to 2022. The state printed 104.0 and 104.6 for 2021 and 2022, and these do not establish a payment share.
- The high-cost share and multiple for 2012 to 2023 are continued from the 2011 worksheet to the 2024 records.
- The share of 100 for court-ordered placements is a reading of the law. Some cited versions of that law took effect after the years they support.
- No passage in the law table prints the 2005 grant formula without a special education term. That reading rests on the July 2026 review.
- The weights for 1999 rest on an audit of earlier years and a clause that kept the April 1999 payment under the old law.
- Funding of the small statewide contracts is unconfirmed for some years from 2000 to 2009 and 2020 to 2023.
- The law passage cited for 2025 is a current online version that includes later text, among it a floor of 80 percent on proration.
- The release lists no known errors for this state.
