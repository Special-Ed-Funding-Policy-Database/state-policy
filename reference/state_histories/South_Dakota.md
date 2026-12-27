# South Dakota: how the values were settled

South Dakota repaid district special education costs until the end of 1996 and then paid by a formula that assumed a share of all pupils had mild disabilities. From fiscal 2000 the same formula also paid a dollar amount for each pupil counted at higher disability levels. Our first reading called every year before this review a formula and held few numbers. October 2026 work labelled the early years, entered the assumed shares and the dollar amounts by year and removed several figures. The reading ended with a mix of an assumed share and a dollar schedule from 2000 to 2025, and no payment for one more mild pupil from 1999.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `SD-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state paid Special Education Aid that reimbursed district special education spending. The 1994 law entitled a district to all of the difference left after its local share. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `weight_unit` na | SD-0001, SD-0002, SD-0003 | SD-R04, SD-R07, SD-R08 |
| 1997-1998 | From January 1997 local need multiplied average daily membership by assumed shares of pupils and by a mild and a severe allocation. No count of identified pupils entered the main formula. | `formula_type` Census-based; `census_pct` 10.25; `weight_unit` na | SD-0006 | SD-R02, US-R02 |
| 1999 | The assumed share formula continued. | `formula_type` Census-based; `census_pct` 10.25; `weight_unit` na | SD-0006 | US-R02 |
| 2000-2001 | Level one was paid on an assumed share of average daily membership. Levels two to five were paid in dollars for each pupil on the prior year count. | `formula_type` Hybrid; `max_weight_value` 15808 and 16077; `min_weight_value` 7914 and 8049; `n_weight_categories` 5; `sped_perpupil_amount` 3504, blank in other years; `census_pct` 8.9; `weight_unit` dollar_tier | SD-0011, SD-0012, SD-0013, SD-0014, SD-0015, SD-0017, SD-0018 | SD-R06, US-R02 |
| 2002-2019 | The same design continued with a sixth level for prolonged assistance. The assumed share changed several times. | `formula_type` Hybrid; `max_weight_value` 15 values from 15882.21 to 28161.22; `min_weight_value` 15 values from 1608 to 8789.21; `n_weight_categories` 6; `sped_perpupil_amount` 8 values from 3533.13 to 5527.09, blank in other years; `census_pct` 5 values from 8.9 to 10.62; `weight_unit` dollar_tier | SD-0014, SD-0019, SD-0021, SD-0022, SD-0025, SD-0032, SD-0046, SD-0059, SD-0067 | SD-R01, SD-R03, SD-R05 |
| 2020-2025 | The same design continued. Level six no longer counted because its pupils came from the program for children from birth to three. | `formula_type` Hybrid; `max_weight_value` 6 values from 28865.25 to 36693.51; `min_weight_value` 6 values from 13074.98 to 16553; `n_weight_categories` 5; `sped_perpupil_amount` 6 values from 5665.27 to 7556; `census_pct` 3 values from 10 to 10.72; `weight_unit` dollar_tier | SD-0073, SD-0074, SD-0077, SD-0078, SD-0079, SD-0082, SD-0096 | SD-R03, US-R45 |

## What changed and why

### 1. Definition, `formula_type`, fiscal 1995-1998

- **What was wrong or missing.** The first label did not follow from the programs funded in each year. The record gives no reason for the step that emptied 1995 to 1997.
- **How we found it.** A search for the programs of each year. The 1995 and 1996 label came from a department report read later.
- **What settled it.** The department report defines the aid of 1995 and 1996 as repayment of district spending. The 1997 law set the assumed share formula.
- **Rounds and evidence.** R20, R21, R25. Passages SD-0001, SD-0002, SD-0003, SD-0006. Rules SD-R04, US-R02. Changes SD-H053, SD-H054, SD-H055, SD-H056.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | R20 blank | R25 Cost reimbursement |
| `formula_type` | 1997 | Formula | R20 blank | R21 Census-based |
| `formula_type` | 1998 | Formula | none | R20 Census-based |

### 2. Definition, `formula_type`, fiscal 1999-2025

- **What was wrong or missing.** The label did not show how the formula paid. In 1999 it paid on assumed shares of enrollment. From 2000 level one was paid on an assumed share while higher levels were paid on counts.
- **How we found it.** A check of each year's label against the law.
- **What settled it.** For 1999 the formula used assumed shares of enrollment. From 2000 it joins an assumed share of pupils with dollar amounts for counted pupils.
- **Rounds and evidence.** R19. Passages SD-0006, SD-0014, SD-0015. Rules US-R02. Changes SD-H049, SD-H050, SD-H051, SD-H052.
- **What the change log holds.** A standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999-2025 | Formula | none | R19 Census-based and Hybrid |

### 3. Missing value, `census_pct`, fiscal 1997-2024

- **What was wrong or missing.** The share of pupils the formula assumed to have mild disabilities was absent.
- **How we found it.** Searches of the saved acts and department briefs in October 2026.
- **What settled it.** The acts and department briefs that print the share for each year. Years between two records with the same share are carried from them. The 1997 figure covers January to June of that year.
- **Rounds and evidence.** R21, R23, R25. Passages SD-0006, SD-0015, SD-0025, SD-0032, SD-0046, SD-0059, SD-0067, SD-0082, SD-0096. Rules SD-R01, SD-R02, US-R53, US-R15. Changes SD-H035, SD-H036, SD-H037, SD-H038, SD-H039, SD-H040, SD-H041, SD-H042 and 6 more.
- **What the change log holds.** A reason in words or a quotation for 14 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 1997 | blank | none | R25 10.25 |
| `census_pct` | 1998-2003, 2005-2024 | blank | none | R21 7 values from 8.9 to 10.72 |
| `census_pct` | 2004 | blank | none | R23 8.9 |

### 4. Missing value, `sped_perpupil_amount`, fiscal 2000, 2005, 2009-2013, 2015-2025

- **What was wrong or missing.** The level one dollar amount was absent.
- **How we found it.** A search of the saved records.
- **What settled it.** Session laws and the department's table of allocations print the level one amount. The column still has no value for 2001 to 2004, 2006 to 2008 and 2014.
- **Rounds and evidence.** R21. Passages SD-0012, SD-0023, SD-0030, SD-0044, SD-0059, SD-0077, SD-0089, SD-0095. Rules US-R09. Changes SD-H119, SD-H120, SD-H121, SD-H122, SD-H123, SD-H124, SD-H125, SD-H126 and 9 more.
- **What the change log holds.** A reason in words or a quotation for 17 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2000, 2005, 2009-2013, 2015-2025 | blank | none | R21 15 values from 3504 to 7556 |

### 5. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, fiscal 2000-2025

- **What was wrong or missing.** The dollar schedule for higher disability levels was absent. For some years the lowest level is level six, which pays far less than level two.
- **How we found it.** The acts, the department history table and its yearly briefs were read in October 2026.
- **What settled it.** The amounts printed for each year. Level six counted from 2002 to 2019 and not from 2020, when the record shows its pupils were below school age.
- **Rounds and evidence.** R21, R23. Passages SD-0011, SD-0013, SD-0017, SD-0018, SD-0019, SD-0021, SD-0074, SD-0078, SD-0079. Rules SD-R03, SD-R06, US-R45. Changes SD-H062, SD-H063, SD-H064, SD-H065, SD-H066, SD-H067, SD-H068, SD-H069 and 44 more.
- **What the change log holds.** A reason in words or a quotation for 29 changes and a standard note on how the value was checked for 23 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2000, 2005, 2009-2013, 2015-2025 | blank | none | R21 15 values from 15808 to 36693.51 |
| `max_weight_value` | 2001-2004, 2006-2008, 2014 | blank | none | R23 8 values from 16077 to 20592.79 |
| `min_weight_value` | 2000, 2005, 2009-2013, 2015-2025 | blank | none | R21 15 values from 7205 to 16553 |
| `min_weight_value` | 2001-2004, 2006-2008, 2014 | blank | none | R23 8 values from 1608 to 8789.21 |
| `n_weight_categories` | 2000, 2015-2025 | 0 | R02 blank | R21 5 and 6 |

### 6. Definition, `max_weight_value`, `min_weight_value`, fiscal 1998

- **What was wrong or missing.** The two figures were allocations used on assumed shares of pupils. No schedule applied to identified pupils. This was a change of definition and not a misreading.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The 1998 formula multiplied assumed shares of membership by the allocations.
- **Rounds and evidence.** R20, R21. Passages SD-0006. Rules US-R44, US-R23. Changes SD-H060, SD-H085, SD-H061, SD-H086.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1998 | blank | R20 19713 | R21 blank |
| `min_weight_value` | 1998 | blank | R20 1643 | R21 blank |

### 7. Wrong number, `n_weight_categories`, fiscal 2001

- **What was wrong or missing.** The stored count was 6. Two readers printed 5 for 2001. The records do not say why 6 was stored.
- **How we found it.** Two readers checked the count against the act.
- **What settled it.** The act in force listed five levels.
- **Rounds and evidence.** R20. Passages SD-0101. Rules US-R05. Changes SD-H112.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2001 | 6 | none | R20 5 |

### 8. Unsupported value removed, `n_weight_categories`, fiscal 1995-2000, 2015-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes SD-H111.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1999 | 0 | none | R02 blank |
| `n_weight_categories` | 2000, 2015-2025 | 0 | R02 blank | R21 5 and 6 |

### 9. Wrong year, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The 2022 figure had been labelled as 2025.
- **How we found it.** A second audit of the 2025 values found it.
- **What settled it.** The department brief for 2025.
- **Rounds and evidence.** R05. Passages SD-0095. Changes SD-H030.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 6299.65 | R05 7556 | R20 blank |

### 10. Definition, `base_perpupil_amount`, fiscal 2021-2025

- **What was wrong or missing.** The level one amount is one entry in a dollar schedule and not a base that weights multiply.
- **How we found it.** A check of the column against its definition in October 2026.
- **What settled it.** The base column holds only an amount that weights multiply.
- **Rounds and evidence.** R20. Passages SD-0077, SD-0095. Rules US-R08. Changes SD-H032, SD-H033, SD-H034.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2021-2024 | 6299 | none | R20 blank |
| `base_perpupil_amount` | 2025 | 6299.65 | R05 7556 | R20 blank |

### 11. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2020

- **What was wrong or missing.** Our reading is that the stored 1.261 was not a dollar amount per pupil.
- **How we found it.** Our reading is that a review of units in the base column found it. The change row records nothing.
- **What settled it.** Our reading is that a general rule removed base values below 1,000 dollars.
- **Rounds and evidence.** R07. Changes SD-H031.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2020 | 1.261 | none | R07 blank |

### 12. Unsupported value removed, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 2025

- **What was wrong or missing.** The record gives no reason. The threshold moved from 4 to 30000 before both columns were emptied.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02, R20. Changes SD-H057, SD-H058, SD-H059.
- **What the change log holds.** A reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 2025 | 90 | none | R20 blank |
| `high_cost_threshold` | 2025 | 4 | R02 30000 | R20 blank |

### 13. Missing value, `reimbursement_rate_pct`, fiscal 1995-1996

- **What was wrong or missing.** The share the law gave districts was absent.
- **How we found it.** A later reading of the 1994 and 1995 session laws.
- **What settled it.** The 1994 law gave the whole remaining difference. The 1996 value is carried forward by continuity.
- **Rounds and evidence.** R28. Passages SD-0001. Rules SD-R07, SD-R08. Changes SD-H118.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-1996 | blank | none | R28 100 |

### 14. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The amounts in this state are dollars and not multipliers. The unit was also emptied while the amount columns were empty and restored when they were filled.
- **How we found it.** A check of each year's unit, then a rebuild from the stored amounts.
- **What settled it.** The unit describes the stored lowest and highest amounts.
- **Rounds and evidence.** R03, R19, R20, R21, R23. Passages SD-0011, SD-0013. Rules US-R04. Changes SD-H136, SD-H137, SD-H138, SD-H139, SD-H140, SD-H141, SD-H142, SD-H143 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 4 changes, a standard note on how the value was checked for 5 changes, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1997 | blank | R03 multiplier | R20 na |
| `weight_unit` | 1998 | blank | R03 multiplier → R20 dollar_tier | R21 na |
| `weight_unit` | 1999 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2000, 2005, 2009-2013, 2015-2025 | blank | R03 multiplier → R19 dollar_tier → R20 na | R21 dollar_tier |
| `weight_unit` | 2001-2004, 2006-2008, 2014 | blank | R03 multiplier → R19 dollar_tier → R20 na | R23 dollar_tier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 2000, 2005, 2009-2013, 2015-2025 | blank | R03 multiplier → R19 dollar_tier → R20 na | R21 dollar_tier |
| `weight_unit` | 2001-2004, 2006-2008, 2014 | blank | R03 multiplier → R19 dollar_tier → R20 na | R23 dollar_tier |

## Other changes

29 of the 147 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 29. `value_history.csv` lists them.

## Still open

- The level one amount stands in the per pupil column although level one was paid on an assumed share of pupils. A public rule says the question for all years is still pending.
- No per pupil amount is stored for 2001 to 2004, 2006 to 2008 and 2014.
- No saved record says whether level six pupils were below school age from 2002 to 2019. We count the level in those years by inference.
- The paid share for 1995 and 1996 was not found and the share of 100 for 1996 rests on continuity.
- No high cost threshold or share is stored for any year.
- The release lists no known errors for this state.
