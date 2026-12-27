# Ohio: how the values were settled

Ohio paid for special education through staffing units, then through category weights on a state formula, then through frozen amounts, dollar amounts by category and again weights. A catastrophic cost payment ran beside the main money from 1999. Our first reading stored weights and one base figure across years where the law did not support them. Later rounds removed the unit-era weights, put each act's multiples and dollar amounts in their years and filled the high-cost thresholds. The reading ended with six category weights and a statewide base cost for 2022-2025.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `OH-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state funded special education in units. A unit was a group of children in one disability category. The unit amount was the minimum salary of the unit's teacher, plus 15 percent of it, plus a classroom allowance. | `formula_type` Formula; `weight_unit` na | OH-0001 | OH-R02 |
| 1998 | Our reading is that unit funding continued with a supplemental allowance for each unit. No weight is stored for this year. | `formula_type` Formula; `weight_unit` na | OH-0004, OH-0005 | OH-R02 |
| 1999-2001 | A new formula multiplied a district's state share, the formula amount and its total special education weight. In 1999 it used seven eighths of the formula amount. In 2000 and 2001 it used the full amount. Two category weights applied, 0.22 and 3.01. From 2000 the state also paid speech service units by enrollment. It paid catastrophic costs above $25,000. | `formula_type` Formula and Hybrid; `max_weight_value` 3.01; `min_weight_value` 0.22; `n_weight_categories` 2; `primary_weight_value` 0.22; `high_cost_threshold` 25000; `base_perpupil_amount` 3 values from 3851 to 4294; `weight_unit` multiplier; `weight_basis` additional | OH-0014, OH-0015, OH-0016, OH-0019, OH-0021, OH-0029, OH-0030, OH-0036 | OH-R02, OH-R03 |
| 2002-2009 | Six category weights applied to the formula amount and the state share. The law paid only part of each weight in several years. Speech service units and a catastrophic cost payment continued beside the weights. | `formula_type` Hybrid; `max_weight_value` 4.7342; `min_weight_value` 0.2892; `n_weight_categories` 6; `primary_weight_value` 0.3691; `high_cost_threshold` 4 values from 25000 to 27375; `base_perpupil_amount` 8 values from 4814 to 5732; `weight_unit` multiplier; `weight_basis` additional | OH-0038, OH-0039, OH-0040, OH-0042, OH-0052, OH-0054, OH-0062, OH-0073, OH-0074, OH-0076, OH-0078, OH-0088 | OH-R01, OH-R03 |
| 2010-2011 | The category weights counted pupils to set the number of special education teacher and aide positions. The state paid those positions at a statewide teacher salary adjusted by a district factor. | `formula_type` Formula; `max_weight_value` 4.7205; `min_weight_value` 0.2906; `n_weight_categories` 6; `primary_weight_value` 0.7374; `high_cost_threshold` 27375; `weight_unit` multiplier; `weight_basis` additional | OH-0090, OH-0091, OH-0093, OH-0096, OH-0098, OH-0100, OH-0191 | OH-R04, OH-R05 |
| 2012-2013 | Each district's aid was built from its 2011 resources. The special education allocation was held at the 2011 amount. Catastrophic cost payments continued. | `formula_type` Stipulated; `high_cost_threshold` 27375; `weight_unit` na | OH-0101, OH-0103, OH-0104 |  |
| 2014-2019 | The state paid a fixed dollar amount for each pupil in six categories, multiplied by the district's state share index. Catastrophic cost payments continued. | `formula_type` Categorical; `max_weight_value` 4 values from 24407 to 25637; `min_weight_value` 4 values from 1503 to 1578; `n_weight_categories` 6; `sped_perpupil_amount` 4 values from 3813 to 4005; `high_cost_threshold` 27375; `weight_unit` dollar_tier | OH-0108, OH-0110, OH-0111, OH-0112, OH-0114, OH-0118, OH-0119, OH-0120, OH-0125, OH-0126, OH-0127 | OH-R03 |
| 2020-2021 | Main district payments equalled the 2019 payments. The 2021 payment added a supplement tied to enrollment growth. Preschool and catastrophic cost programs stayed active. | `formula_type` Stipulated; `high_cost_threshold` 27375; `weight_unit` na | OH-0132, OH-0133 |  |
| 2022-2025 | A new formula multiplied a statewide base cost by one of six category weights and the district's state share. It was phased in. Catastrophic cost payments continued. | `formula_type` Formula; `max_weight_value` 3.9554; `min_weight_value` 0.2435; `n_weight_categories` 6; `primary_weight_value` 0.6179; `high_cost_threshold` 27375; `base_perpupil_amount` 7351.71 and 8241.61; `weight_unit` multiplier; `weight_basis` additional | OH-0137, OH-0140, OH-0143, OH-0144, OH-0147, OH-0149, OH-0150, OH-0156 | OH-R03 |

## What changed and why

### 1. Unsupported value removed, `allocation_mechanism`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 1995-1997

- **What was wrong or missing.** The state funded staffing units in these years. The stored multiplier from 0.24 to 2.34 came from secondary sources and did not match the law. A check of August 25, 2026 identified the figures as weights of Kentucky.
- **How we found it.** We traced the values to their sources and found only secondary sources for the multipliers.
- **What settled it.** A contemporary legislative account describes unit funding with no multiplier for each pupil.
- **Rounds and evidence.** R18, R20. Passages OH-0001. Rules OH-R02. Changes OH-H001, OH-H079, OH-H092, OH-H105, OH-H119, OH-H145.
- **What the change log holds.** A reference to a working file for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 1995-1997 | Weighted (3-category multiplier) | R18 Resource-based (staffing units) | R21 Funded units from identified pupil counts |
| `max_weight_value` | 1995-1997 | 2.34 | none | R18 blank |
| `min_weight_value` | 1995-1997 | 0.24 | none | R18 blank |
| `n_weight_categories` | 1995-1997 | 3 | none | R18 blank |
| `primary_weight_value` | 1995-1997 | 0.24 | none | R18 blank |
| `weight_unit` | 1995-1997 | blank | R03 multiplier | R20 na |

### 2. Unsupported value removed, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, fiscal 1998, 2012-2014, 2021

- **What was wrong or missing.** The working notes give no reason. The later reading is that 2012 and 2013 paid a frozen amount.
- **How we found it.** Not recorded
- **What settled it.** For 2012 and 2013 the law held the special education allocation at the 2011 amount. In 2014 the law began to pay dollar amounts. For 2021 the law repeated the 2019 payments. For 1998 the release records that no document was found.
- **Rounds and evidence.** R20. Passages OH-0104. Changes OH-H080, OH-H093, OH-H106, OH-H109, OH-H121.
- **What the change log holds.** A reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1998, 2012-2013 | 4.73 | none | R20 blank |
| `min_weight_value` | 1998, 2012-2013 | 0.29 | none | R20 blank |
| `n_weight_categories` | 1998, 2012-2013 | 6 | none | R20 blank |
| `n_weight_categories` | 2021 | 1 | R02 6 | R20 blank |
| `primary_weight_value` | 1998, 2012-2014 | 0.29 | none | R20 blank |

### 3. Unsupported value removed, `allocation_mechanism`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 2020-2021

- **What was wrong or missing.** A pupil schedule that did not set the current payment stayed in these years. The 2021 law set dollar amounts and no pupil weight.
- **How we found it.** We checked the act that set the payments for the two years.
- **What settled it.** The act paid each district its 2019 amounts.
- **Rounds and evidence.** R18, R19, R20. Passages OH-0132. Changes OH-H007, OH-H089, OH-H090, OH-H102, OH-H103, OH-H111, OH-H120, OH-H127 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2020 | Multiple weights (6 categories - dollar amounts) | R20 Main aid frozen at FY2019 payments; preschool and catastrophic-cost programs remain active | R21 Fixed district amounts (listing, appropriation or prior-year amount); overlays: dollar amounts per identified pupil, high-cost overlay, Reimbursement of approved district special-education costs |
| `max_weight_value` | 2020 | 0.24 | none | R20 blank |
| `max_weight_value` | 2021 | 0.24 | R02 3.9554 | R20 blank |
| `min_weight_value` | 2020 | 0.24 | none | R20 blank |
| `min_weight_value` | 2021 | 0.24 | R02 0.2435 | R20 blank |
| `n_weight_categories` | 2020 | 6 | none | R20 blank |
| `primary_weight_value` | 2020 | 0.24 | none | R20 blank |
| `primary_weight_value` | 2021 | 0.24 | R02 0.2435 | R18 blank |
| `weight_unit` | 2020-2021 | blank | R03 multiplier | R19 na |

### 4. Wrong year, `min_weight_value`, `max_weight_value`, `primary_weight_value`, fiscal 1999-2001

- **What was wrong or missing.** The stored figures differ from the act of these years. Our reading is that they are rounded multiples of a law that began in 2002.
- **How we found it.** Not recorded
- **What settled it.** The 1999 law prints a multiple of 0.22 for the first group and 3.01 for the second.
- **Rounds and evidence.** R20. Passages OH-0014, OH-0015. Changes OH-H081, OH-H094, OH-H122.
- **What the change log holds.** A reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2001 | 4.73 | none | R20 3.01 |
| `min_weight_value` | 1999-2001 | 0.29 | none | R20 0.22 |
| `primary_weight_value` | 1999-2001 | 0.29 | none | R20 0.22 |

### 5. Wrong number, `min_weight_value`, `max_weight_value`, fiscal 2002-2011

- **What was wrong or missing.** The stored figures were two-decimal roundings. A 2009 act changed both multiples for 2010 and 2011.
- **How we found it.** We read the multiples at the statute line.
- **What settled it.** The 2001 act prints the first pair and the 2009 act prints the second.
- **Rounds and evidence.** R20. Passages OH-0039, OH-0042, OH-0096, OH-0098. Changes OH-H082, OH-H083, OH-H095, OH-H096.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2002-2011 | 4.73 | none | R20 4.7342 and 4.7205 |
| `min_weight_value` | 2002-2011 | 0.29 | none | R20 0.2892 and 0.2906 |

### 6. Definition, `primary_weight_value`, fiscal 2002-2011

- **What was wrong or missing.** The stored figure followed the first category in the list, which was speech. The primary weight is now the weight for specific learning disability.
- **How we found it.** We applied one rule on which entry is primary.
- **What settled it.** The law prints the multiple for specific learning disability in each act.
- **Rounds and evidence.** R20. Passages OH-0052, OH-0062, OH-0074, OH-0100. Changes OH-H123, OH-H124.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 2002-2011 | 0.29 | none | R20 0.3691 and 0.7374 |

### 7. Wrong number, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, fiscal 2021-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Passages OH-0137, OH-0143. Changes OH-H078, OH-H091, OH-H104, OH-H118.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2021 | 0.24 | R02 3.9554 | R20 blank |
| `max_weight_value` | 2022-2024 | 0.24 | none | R02 3.9554 |
| `min_weight_value` | 2021 | 0.24 | R02 0.2435 | R20 blank |
| `min_weight_value` | 2022-2024 | 0.24 | none | R02 0.2435 |
| `n_weight_categories` | 2021 | 1 | R02 6 | R20 blank |
| `n_weight_categories` | 2022-2024 | 1 | none | R02 6 |
| `primary_weight_value` | 2021 | 0.24 | R02 0.2435 | R18 blank |
| `primary_weight_value` | 2022-2024 | 0.24 | R02 0.2435 | R21 0.6179 |

### 8. Wrong number, `primary_weight_value`, fiscal 2022-2025

- **What was wrong or missing.** The stored figure was the speech and language weight. The primary weight is the weight for specific learning disability.
- **How we found it.** We compared the years. The 2025 cell was corrected first and the earlier years followed.
- **What settled it.** Category two of the statute names specific learning disability at 0.6179.
- **Rounds and evidence.** R20, R21. Passages OH-0140, OH-0149. Rules US-R43, US-R06. Changes OH-H128, OH-H129, OH-H130.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 2022-2024 | 0.24 | R02 0.2435 | R21 0.6179 |
| `primary_weight_value` | 2025 | 0.2435 | none | R20 0.6179 |

### 9. Wrong unit, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `sped_perpupil_amount`, `weight_unit`, fiscal 2014-2019

- **What was wrong or missing.** The law paid dollars in these years and not multiples of a base. The 2014 special education amount held the speech figure.
- **How we found it.** We read the dated versions of the statute. A check on September 28, 2026 had found that the 2014 to 2019 weights were dollar amounts and held the change as a conflict.
- **What settled it.** The statute prints a dollar amount for each category and year.
- **Rounds and evidence.** R20. Passages OH-0111, OH-0112, OH-0114, OH-0118, OH-0119, OH-0120, OH-0125, OH-0126, OH-0127. Changes OH-H084, OH-H085, OH-H086, OH-H087, OH-H088, OH-H097, OH-H098, OH-H099 and 11 more.
- **What the change log holds.** A reference to a working file for 19 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2014-2019 | 4.73 and 0.24 | none | R20 4 values from 24407 to 25637 |
| `min_weight_value` | 2014-2019 | 0.29 and 0.24 | none | R20 4 values from 1503 to 1578 |
| `primary_weight_value` | 2015-2019 | 0.24 | none | R20 blank |
| `sped_perpupil_amount` | 2014 | 1503 | none | R20 3813 |
| `sped_perpupil_amount` | 2015-2019 | blank | none | R20 3 values from 3849 to 4005 |
| `weight_unit` | 2014-2019 | blank | R03 multiplier | R20 dollar_tier |

### 10. Definition, `allocation_mechanism`, `n_weight_categories`, fiscal 1999-2011, 2014-2019

- **What was wrong or missing.** The first recount counted each named disability. The later rule counts each printed weight or amount once. The count of two for 1999-2001 replaces a six that did not fit that law.
- **How we found it.** We recounted the entries and then applied one counting rule.
- **What settled it.** The law prints two weights in 1999-2001 and six from 2002.
- **Rounds and evidence.** R20, R21. Passages OH-0014, OH-0015, OH-0111. Rules US-R28, US-R05. Changes OH-H006, OH-H107, OH-H108, OH-H110, OH-H112, OH-H113, OH-H114, OH-H115 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2018-2019 | Multiple weights (6 categories - dollar amounts) | R20 Dollar schedule (14 named SPED entries) | R21 Dollar schedule per identified pupil (6 special-education entries); overlays: high-cost overlay, Reimbursement of approved district special-education costs, Fixed district amounts (listing, appropriation or prior-year amount) |
| `n_weight_categories` | 1999-2011, 2014-2019 | 6 | R20 3 values from 11 to 14 | R21 2 and 6 |

### 11. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Changes OH-H136.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 1753.687 | none | R20 blank |

### 12. Wrong number, `base_perpupil_amount`, fiscal 1999-2009, 2022-2025

- **What was wrong or missing.** One figure had been repeated across the years. It did not match the annual amounts in the documents.
- **How we found it.** A follow-up noted that the 2025 documentation differed from the stored figure. A later reading covered each year. Two readers agreed on 1999 and 2000 and one reader gave the amounts for 2001 to 2009.
- **What settled it.** A legislative table and the acts print the amount for each year. Department files print it for 2022-2025.
- **Rounds and evidence.** R04, R18, R20. Passages OH-0019, OH-0030, OH-0072, OH-0088, OH-0147, OH-0156. Changes OH-H030, OH-H031, OH-H034, OH-H035, OH-H036, OH-H037, OH-H038, OH-H039 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 11 changes, a reference to a working file for 3 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1999-2009, 2022-2024 | 7202 | none | R20 13 values from 3851 to 8241.61 |
| `base_perpupil_amount` | 2025 | 7202 | R04 8240 | R18 8241.61 |

### 13. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-1998, 2010-2021

- **What was wrong or missing.** The note for 1995-1997 says no source settled the value and the note for 2010-2011 says no record printed it. A later rule says unit funding had no statewide base in 1995-1998. For 2012-2021 the reason is not recorded.
- **How we found it.** A search of the saved records found no print of the figure for 2010.
- **What settled it.** For 1995-1998 the unit amount varied with the teacher salary. For 2010 and 2011 the weights counted teacher positions and no statewide base multiplied them. For 2012-2021 the basis is not recorded.
- **Rounds and evidence.** R20. Passages OH-0001. Rules OH-R02. Changes OH-H032, OH-H033, OH-H045, OH-H046, OH-H047.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1998, 2012-2021 | 7202 | none | R20 blank |
| `base_perpupil_amount` | 2010-2011 | 7202 | R20 blank → R21 56902 and 57812 | R27 blank |

### 14. Definition, `base_perpupil_amount`, fiscal 2010-2011

- **What was wrong or missing.** The figures are the statewide teacher salary in the law. A later rule says a salary component is not the whole base.
- **How we found it.** We reviewed the base cells of two states under one rule.
- **What settled it.** The model also used a district factor and separate support components.
- **Rounds and evidence.** R21, R27. Passages OH-0090, OH-0091. Rules OH-R05. Changes OH-H050, OH-H051, OH-H052, OH-H053.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2010-2011 | 7202 | R20 blank → R21 56902 and 57812 | R27 blank |

### 15. Label, `formula_type`, fiscal 1995-2013

- **What was wrong or missing.** The earlier label was Weighted. From 2000 two main channels of different kinds paid, the category weights and the speech units. In 2012 and 2013 the amount was frozen.
- **How we found it.** We applied the same type rules to all states.
- **What settled it.** The type follows how the main money moved.
- **Rounds and evidence.** R20, R21. Passages OH-0029, OH-0038, OH-0104. Rules US-R02, US-R34. Changes OH-H057, OH-H058, OH-H059, OH-H060, OH-H061.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1999, 2010-2013 | Weighted | none | R20 Formula and Stipulated |
| `formula_type` | 2000-2009 | Weighted | R20 Formula | R21 Hybrid |

### 16. Label, `formula_type`, fiscal 2014-2021

- **What was wrong or missing.** The earlier label did not describe dollar amounts by category or a frozen payment.
- **How we found it.** We verified the type year by year.
- **What settled it.** The law paid dollars by category and then repeated the 2019 payments.
- **Rounds and evidence.** R19. Passages OH-0110, OH-0132. Rules US-R02. Changes OH-H054, OH-H055, OH-H056.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2014-2021 | Weighted and Formula | none | R19 Categorical and Stipulated |

### 17. Missing value, `high_cost_threshold`, fiscal 1999-2024

- **What was wrong or missing.** The threshold had not been stored.
- **How we found it.** We searched the enrolled acts and statute versions.
- **What settled it.** Each act or statute version states the amount. The 1999 to 2001 law states it for category three. The later law states it for categories two to five. Some years are continued from an earlier act.
- **Rounds and evidence.** R21. Passages OH-0021, OH-0050, OH-0056, OH-0064, OH-0078, OH-0103, OH-0108, OH-0133. Rules US-R13. Changes OH-H062, OH-H063, OH-H064, OH-H065, OH-H066, OH-H067, OH-H068, OH-H069 and 8 more.
- **What the change log holds.** A reason in words or a quotation for 16 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 1999-2024 | blank | none | R21 4 values from 25000 to 27375 |

### 18. Definition, `weight_basis`, fiscal 1999-2011, 2022-2025

- **What was wrong or missing.** For 2010 and 2011 the weights counted pupils for teacher and aide positions and no document prints them as additional. A later decision kept additional.
- **How we found it.** We restored earlier values and then ruled on the two open years.
- **What settled it.** A binding answer by a human reviewer settled 2010 and 2011.
- **Rounds and evidence.** R20, R21, R26. Passages OH-0026, OH-0090. Rules OH-R04, US-R07. Changes OH-H137, OH-H138, OH-H139, OH-H140.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1999-2009, 2022-2025 | blank | none | R20 additional |
| `weight_basis` | 2010-2011 | blank | R20 additional → R21 blank | R26 additional |

### 19. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** A unit of weight was shown in years with no pupil weight.
- **How we found it.** Two readers verified the cells.
- **What settled it.** No pupil weight set the payment in those years.
- **Rounds and evidence.** R03, R19. Changes OH-H141, OH-H142, OH-H143.
- **What the change log holds.** A standard note on how the value was checked for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1997, 2014-2019 | blank | R03 multiplier | R20 na and dollar_tier |
| `weight_unit` | 1998, 2012-2013, 2020-2021 | blank | R03 multiplier | R19 na |
| `weight_unit` | 1999-2011, 2022-2025 | blank | none | R03 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2002-2011, 2014-2019 | 6 | R20 13 and 14 | R21 6 |
| `weight_basis` | 2010-2011 | blank | R20 additional → R21 blank | R26 additional |

## Other changes

26 of the 147 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 26. `value_history.csv` lists them.

## Still open

- Its notes say the weights were not retrieved, although the release now holds weights for 1999-2011.
- The stored weights are the printed multiples. The law applied only part of them in 2002-2009, and the 2022-2025 formula was phased in.
- No weight or category count is stored for 1998 because no document was found.
- The unit formula for 1996-1997 rests on documents for the years around them.
- The choice of the catastrophic cost program as the second reimbursement program is an inference.
- The release lists one known error. It shows the one-eighth payment for related services as a separate payment in 2000-2001, although it was paid only in 1999.
- Several high-cost thresholds are continued from an earlier act.
- A later search for faults in the database did not cover Ohio.

## Errors and open questions listed after the release

- `funded_channels`, OH-O2, one-eighth payment for related services, fiscal 2000-2001. In the release: funded as a separate payment. In the law: paid in fiscal 1999 only. Am. Sub. H.B. 282 of 1999 drops the payment and makes one-eighth part of a rule on what a district must spend.
