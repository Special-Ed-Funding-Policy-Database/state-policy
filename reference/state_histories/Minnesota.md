# Minnesota: how the values were settled

Minnesota paid a share of special education costs with added aid for high unreimbursed cost, and from 2014 mixed this with dollar amounts by disability group. Our first reading stored a district size coefficient of 0.008 as a pupil weight, one rate of 62 in every year and a base of 900. A July 2026 review identified the coefficient, and later rounds removed these figures, entered the dollar tiers and added the excess cost shares and paid shares. The reading ended with tiers of 13,300 to 25,200 dollars in 2025 and no amount for a mild pupil.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MN-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2013 | The state paid a share of special education salaries, contracts and supplies, and added excess cost aid to districts with high unreimbursed cost. A state cap could prorate the regular aid. | `formula_type` Cost reimbursement; `secondary_rate_pct` 70 and 75, blank in other years; `realized_rate_pct` 8 values from 78.7 to 100, blank in other years; `weight_unit` na | MN-0001, MN-0002, MN-0015, MN-0030, MN-0049 | MN-R03, MN-R04, MN-R07, MN-R08 |
| 2014-2015 | Cost reimbursement continued and a cross subsidy reduction aid paid dollar amounts by disability group, enrollment and poverty. | `formula_type` Hybrid; `max_weight_value` 26000; `min_weight_value` 10100; `n_weight_categories` 3; `secondary_rate_pct` 75; `weight_unit` dollar_tier | MN-0030, MN-0054, MN-0056 | MN-R02, MN-R05 |
| 2016-2020 | Initial aid became the least of a share of old formula spending, a share of nonfederal spending and a share of a pupil based amount with dollar tiers by disability group. | `formula_type` Hybrid; `max_weight_value` 27000; `min_weight_value` 10400; `n_weight_categories` 3; `weight_unit` dollar_tier | MN-0062, MN-0063 | MN-R05, MN-R06 |
| 2021-2025 | The same choice of the least of three amounts continued with new dollar tiers. | `formula_type` Hybrid; `max_weight_value` 25200; `min_weight_value` 13300; `n_weight_categories` 3; `weight_unit` dollar_tier | MN-0068, MN-0069, MN-0072 | MN-R05, MN-R06 |

## What changed and why

### 1. Wrong column, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 1995-2025

- **What was wrong or missing.** The figure 0.008 is a coefficient in a term for small districts that depends on total enrollment. It is not a reward for identifying a pupil.
- **How we found it.** A July 2026 review found it. The values were then removed in three later steps.
- **What settled it.** The coefficient belongs to a district size term and is not a pupil weight.
- **Rounds and evidence.** R16, R20. Changes MN-H030, MN-H031, MN-H036, MN-H037, MN-H042, MN-H047, MN-H048, MN-H049.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 3 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2013 | 0.008 | none | R20 blank |
| `max_weight_value` | 2016-2020 | 0.008 | R16 blank | R21 27000 |
| `min_weight_value` | 1995-2013 | 0.008 | none | R20 blank |
| `min_weight_value` | 2016-2020 | 0.008 | R16 blank | R21 10400 |
| `n_weight_categories` | 1995-2013 | 3 | none | R20 blank |
| `primary_weight_value` | 1995-2015, 2021-2025 | 0.008 | none | R20 blank |
| `primary_weight_value` | 2016-2020 | 0.008 | none | R16 blank |

### 2. Wrong number, `max_weight_value`, `min_weight_value`, fiscal 2014-2015, 2021-2025

- **What was wrong or missing.** The columns held the size coefficient where the law prints dollar amounts per counted pupil by disability group.
- **How we found it.** A later reading against the statute.
- **What settled it.** The statute prints a dollar amount for each group of disability areas.
- **Rounds and evidence.** R20. Passages MN-0054, MN-0068. Rules MN-R02. Changes MN-H032, MN-H033, MN-H038, MN-H039.
- **What the change log holds.** A reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2014-2015, 2021-2025 | 0.008 | none | R20 26000 and 25200 |
| `min_weight_value` | 2014-2015, 2021-2025 | 0.008 | none | R20 10100 and 13300 |

### 3. Missing value, `max_weight_value`, `min_weight_value`, fiscal 2016-2020

- **What was wrong or missing.** The dollar amounts of these years were absent.
- **How we found it.** A reading of the statute by two models.
- **What settled it.** The statute prints 10,400 and 27,000 dollars per counted pupil.
- **Rounds and evidence.** R21. Passages MN-0062, MN-0063. Rules MN-R01, US-R50. Changes MN-H034, MN-H035, MN-H040, MN-H041.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2016-2020 | 0.008 | R16 blank | R21 27000 |
| `min_weight_value` | 2016-2020 | 0.008 | R16 blank | R21 10400 |

### 4. Definition, `n_weight_categories`, fiscal 2014, 2021-2025

- **What was wrong or missing.** The count of 10 named disability areas. The table prints three dollar clauses.
- **How we found it.** A decision on how to count the entries of this table.
- **What settled it.** A printed entry counts once, whatever number of categories it names.
- **Rounds and evidence.** R20, R21. Passages MN-0076, MN-0078. Rules MN-R01, US-R28. Changes MN-H043, MN-H044, MN-H045, MN-H046.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2014, 2021-2025 | 3 and 1 | R20 10 | R21 3 |

### 5. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit followed the wrong weights. It was set to none in July 2026, set to dollar amounts for some years, set to none again while the weights were empty and set back when the amounts were entered. The record files the last step as a process fix.
- **How we found it.** A check of each cell and then a recalculation from the stored weights.
- **What settled it.** The unit describes the stored minimum and maximum.
- **Rounds and evidence.** R03, R09, R19, R20, R21. Passages MN-0054, MN-0062. Changes MN-H070, MN-H071, MN-H072, MN-H073, MN-H074, MN-H075, MN-H076, MN-H077.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a standard note on how the value was checked for 2 changes, a reference to a working file for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2013 | blank | R03 multiplier | R09 na |
| `weight_unit` | 2014-2015, 2021-2025 | blank | R03 multiplier → R09 na | R20 dollar_tier |
| `weight_unit` | 2016-2020 | blank | R03 multiplier → R09 na → R19 dollar_tier → R20 na | R21 dollar_tier |

### 6. Unsupported value removed, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** From 2016 aid is the least of three amounts plus other parts, so one share does not describe it. For 1995 to 2015 the change record gives no reason. The law of those years pays different shares of different cost items. The last step is filed as a value error.
- **How we found it.** For 2016 to 2020 a review of the statute against the stored formula. Otherwise not recorded.
- **What settled it.** The statute of each year and the rule that a rate which differs by district stays blank.
- **Rounds and evidence.** R16, R20, R21. Passages MN-0015, MN-0030, MN-0072. Rules MN-R06, US-R12. Changes MN-H058, MN-H059, MN-H060.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-2015 | 62 | none | R20 blank |
| `reimbursement_rate_pct` | 2016-2020 | 62 | none | R16 blank |
| `reimbursement_rate_pct` | 2021-2025 | 62 | none | R21 blank |

### 7. Wrong column, `census_pct`, `enrollment_cap_pct`, `high_cost_rate_pct`, fiscal 2018-2025

- **What was wrong or missing.** Each figure repeated a rate stored in another column.
- **How we found it.** A screen for values that equalled a rate column.
- **What settled it.** The formula has no census base, enrollment cap or high cost share for these figures to describe.
- **Rounds and evidence.** R08. Changes MN-H019, MN-H020, MN-H028, MN-H029.
- **What the change log holds.** Nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2020 | 62 | none | R08 blank |
| `enrollment_cap_pct` | 2021-2024 | 62 | none | R08 blank |
| `high_cost_rate_pct` | 2021-2025 | 62 and 44 | none | R08 blank |

### 8. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was implausible as an amount for one pupil.
- **How we found it.** A screen that blanked amounts below 1,000 or above 50,000 dollars.
- **What settled it.** The screen. No amount was entered, because no printed amount fits the mild group.
- **Rounds and evidence.** R08. Rules MN-R05. Changes MN-H069.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 7.2 | none | R08 blank |

### 9. Not recorded, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes MN-H018.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 900 | none | R07 blank |

### 10. Definition, `secondary_rate_pct`, fiscal 2024-2025

- **What was wrong or missing.** The 44 is the share of the cross subsidy reduction aid, and the column was first added for Minnesota to hold that rate. A later ruling gave the column to the excess cost aid share only. An audit had found three different programs in the column across neighbouring years. The change record files the step as a definition change.
- **How we found it.** An audit.
- **What settled it.** The column holds the excess cost aid share and stays blank where two shares apply.
- **Rounds and evidence.** R03, R21. Passages MN-0072. Rules MN-R03, US-R12. Changes MN-H061, MN-H068.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 2024-2025 | blank | R03 44 | R21 blank |

### 11. Missing value, `secondary_rate_pct`, fiscal 1995-1999, 2008-2015

- **What was wrong or missing.** The excess cost aid share was absent.
- **How we found it.** A search of saved records.
- **What settled it.** The statute prints 70 percent from 1995 and 75 percent from 2008.
- **Rounds and evidence.** R20, R21. Passages MN-0001, MN-0023, MN-0049. Rules MN-R03. Changes MN-H062, MN-H063, MN-H064, MN-H065, MN-H066, MN-H067.
- **What the change log holds.** A standard note on how the value was checked for 5 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-1999, 2008-2014 | blank | none | R21 70 and 75 |
| `secondary_rate_pct` | 2015 | blank | none | R20 75 |

### 12. Missing value, `realized_rate_pct`, fiscal 1995-1997, 2004-2009

- **What was wrong or missing.** The paid share of the main program was absent.
- **How we found it.** Further readings of saved budget books and agency narratives.
- **What settled it.** Shares reported after a year closed, and for 1995 to 1997 the ratio of prorated to gross aid. Forecasts made before a year closed were not used.
- **Rounds and evidence.** R24, R25. Passages MN-0003, MN-0017, MN-0044, MN-0050, MN-0052. Rules MN-R07, MN-R08, US-R67. Changes MN-H050, MN-H051, MN-H052, MN-H053, MN-H054, MN-H055, MN-H056, MN-H057.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1995-1997 | blank | none | R25 100 and 99.99 |
| `realized_rate_pct` | 2004-2009 | blank | none | R24 6 values from 78.7 to 91.9 |

### 13. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** The labels did not follow one convention. From 2014 aid combined cost reimbursement with a dollar schedule by disability count and an enrollment block. The change record does not call the earlier labels errors.
- **How we found it.** A check of each cell against the sources.
- **What settled it.** Two main programs of different kinds give the label Hybrid.
- **Rounds and evidence.** R16, R19, R20. Passages MN-0030, MN-0055, MN-0061. Rules MN-R02, US-R02. Changes MN-H024, MN-H025, MN-H026, MN-H027, MN-H021, MN-H022, MN-H023.
- **What the change log holds.** A standard note on how the value was checked for 3 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2015 | Reimbursement and Formula | none | R20 Cost reimbursement and Hybrid |
| `formula_type` | 2016-2020 | Formula | none | R16 Hybrid |
| `formula_type` | 2021-2025 | Formula and Cost reimbursement | none | R19 Hybrid |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2014, 2021-2024 | 3 | R20 10 | R21 3 |
| `weight_unit` | 2016-2020 | blank | R03 multiplier → R09 na → R19 dollar_tier → R20 na | R21 dollar_tier |

## Other changes

17 of the 77 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 17. `value_history.csv` lists them.

## Still open

- No paid share is established for 1998 to 2003 and 2010 to 2015.
- No per pupil amount for the mild group is printed for 2014 to 2025.
- The excess cost share is blank for 2000 to 2007 and from 2016 because two shares apply.
- The paid shares of 1996 and 1997 rest on a choice of source and precision that the ruling marks as inferred.
- The release lists no known errors for this state.
