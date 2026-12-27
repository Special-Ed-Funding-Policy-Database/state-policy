# Colorado: how the values were settled

Colorado shared a state appropriation by counts of children with disabilities until 2005, at first only by growth in the count. From 2006 it paid a flat amount for every identified child and a second amount of up to 6,000 dollars for children with certain disabilities. High-cost grants were added from 2007. Our first reading held the 1,750 dollar amount of later law in the base column as far back as 2015. Later rounds moved the amount to the per-child column, chose the in-district high-cost threshold and filled the second tier and the paid share of the grants.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `CO-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | Each unit kept a base amount from earlier aid. Any further appropriation went to units that served more children than the year before. | `formula_type` Categorical; `weight_unit` na | CO-0001 | US-R38, US-R42 |
| 1996-2005 | The increase of the appropriation over the 1994-95 level was shared in proportion to each district's count of children with disabilities. | `formula_type` Categorical; `weight_unit` na | CO-0005, CO-0007, CO-0009, CO-0013, CO-0015 | US-R42 |
| 2006-2022 | Each unit received 1,250 dollars for every identified child. Units also received up to 6,000 dollars for children with certain disabilities, prorated to the money left. From 2007 a fund of 2 million dollars paid high-cost grants and from 2009 a second such sum served in-district pupils. | `formula_type` Categorical; `max_weight_value` 6000; `min_weight_value` 1250; `n_weight_categories` 2; `sped_perpupil_amount` 1250; `high_cost_threshold` 25000, blank in other years; `realized_rate_pct` 12 values from 12.96 to 42.25, blank in other years; `weight_unit` dollar_tier | CO-0018, CO-0020, CO-0023, CO-0024, CO-0030, CO-0072 | CO-R01, US-R09, US-R72 |
| 2023-2025 | The same two tiers applied with a higher first amount after a 2022 law. | `formula_type` Categorical; `max_weight_value` 6000; `min_weight_value` 1750 and 1840.26; `n_weight_categories` 2; `sped_perpupil_amount` 1750 and 1840.26; `high_cost_threshold` 25000; `realized_rate_pct` 3 values from 31.89 to 46.45; `weight_unit` dollar_tier | CO-0086, CO-0095, CO-0102, CO-0100 | CO-R02 |

## What changed and why

### 1. Wrong column, `base_perpupil_amount`, fiscal 2006-2025

- **What was wrong or missing.** The first tier is a dollar amount for each child. It is not a base that weights multiply. For 2015 to 2021 the base also differed from the amount in the per-child column.
- **How we found it.** A review of the coding rules across states.
- **What settled it.** The per-child amount is held only in the per-child column.
- **Rounds and evidence.** R18, R20. Passages CO-0018, CO-0023, CO-0072. Rules US-R08, US-R09. Changes CO-H021, CO-H022, CO-H023, CO-H024, CO-H025.
- **What the change log holds.** A reason in words or a quotation for 4 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2006-2024 | 1250 and 1750 | none | R20 blank |
| `base_perpupil_amount` | 2025 | 1750 | R18 1840.26 | R20 blank |

### 2. Wrong number, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The first figure had no stated basis. The next figure was the amount set for 2023 before the inflation adjustment of 2025.
- **How we found it.** The second error was found when a quotation was compared with the saved department report. How the first was found is not recorded.
- **What settled it.** The department's 2024-25 allocation sheet prints 1,840.26 dollars.
- **Rounds and evidence.** R02, R18. Passages CO-0102. Rules US-R09. Changes CO-H060, CO-H061.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 43750 | R02 1750 | R18 1840.26 |

### 3. Missing value, `sped_perpupil_amount`, fiscal 2006-2024

- **What was wrong or missing.** The amount for one more child was not in the per-child column.
- **How we found it.** Early cleaning and a later audit.
- **What settled it.** The 2006 act sets 1,250 dollars for each child and the department reports print the amount for later years.
- **Rounds and evidence.** R02, R20. Passages CO-0018, CO-0023, CO-0072, CO-0086, CO-0095. Rules US-R09. Changes CO-H058, CO-H059, CO-H062.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2006-2014 | blank | none | R20 1250 |
| `sped_perpupil_amount` | 2015-2021, 2023-2024 | blank | none | R02 1250 and 1750 |
| `sped_perpupil_amount` | 2022 | blank | R02 1750 | R20 1250 |

### 4. Wrong year, `sped_perpupil_amount`, fiscal 2022

- **What was wrong or missing.** The amount of the 2022 law had been carried back one year. That law first applies in 2023.
- **How we found it.** Two readers read the department's report for 2021-22.
- **What settled it.** The 2021-22 report prints 1,250 dollars.
- **Rounds and evidence.** R20. Passages CO-0072. Rules US-R18. Changes CO-H063.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2022 | blank | R02 1750 | R20 1250 |

### 5. Wrong unit, `high_cost_threshold`, fiscal 2021-2024

- **What was wrong or missing.** The figure was stored in thousands of dollars.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes CO-H031.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2021-2024 | 40 | R02 40000 | R20 25000 |

### 6. Wrong program, `high_cost_threshold`, fiscal 2021-2025

- **What was wrong or missing.** 40,000 dollars is the threshold for pupils placed out of district. The column holds the general in-district threshold.
- **How we found it.** A later audit of the whole data set.
- **What settled it.** The advisory committee reports print 25,000 dollars for in-district placements.
- **Rounds and evidence.** R20. Passages CO-0065, CO-0100. Rules US-R13. Changes CO-H032.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2021-2024 | 40 | R02 40000 | R20 25000 |
| `high_cost_threshold` | 2025 | 40000 | none | R20 25000 |

### 7. Missing value, `high_cost_threshold`, fiscal 2009-2020

- **What was wrong or missing.** The threshold was not stored for these years.
- **How we found it.** A search of the committee reports.
- **What settled it.** The reports print 25,000 dollars for in-district placements. A report paid in May or June belongs to the year of payment.
- **Rounds and evidence.** R21. Passages CO-0030, CO-0033, CO-0038, CO-0041, CO-0051. Rules US-R13, CO-R01. Changes CO-H033, CO-H034.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2009-2020 | blank | none | R21 25000 |

### 8. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, fiscal 2006-2025

- **What was wrong or missing.** The two-tier dollar schedule had not been entered.
- **How we found it.** A reading of each year's record.
- **What settled it.** The 2006 act and the department reports print both tiers. The second amount is a maximum and is paid prorated.
- **Rounds and evidence.** R21. Passages CO-0018, CO-0020, CO-0023, CO-0024, CO-0050, CO-0073. Rules US-R05, US-R06. Changes CO-H035, CO-H036, CO-H037, CO-H038, CO-H039, CO-H040, CO-H041, CO-H042.
- **What the change log holds.** A reason in words or a quotation for 8 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2006-2025 | blank | none | R21 6000 |
| `min_weight_value` | 2006-2025 | blank | none | R21 3 values from 1250 to 1840.26 |
| `n_weight_categories` | 2006-2025 | blank | none | R21 2 |

### 9. Missing value, `realized_rate_pct`, fiscal 2009-2013, 2015-2017, 2019-2025

- **What was wrong or missing.** The share of eligible cost that the in-district grant paid was not stored.
- **How we found it.** A later reading of the committee reports.
- **What settled it.** The share is the 2 million dollars funded over the eligible cost of the applications. It is computed from printed totals and marked as inferred.
- **Rounds and evidence.** R24. Passages CO-0032, CO-0036, CO-0040, CO-0044, CO-0045. Rules CO-R02, US-R67, US-R71. Changes CO-H043, CO-H044, CO-H045, CO-H046, CO-H047, CO-H048, CO-H049, CO-H050 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 15 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2009-2013, 2015-2017, 2019-2025 | blank | none | R24 15 values from 12.96 to 46.45 |

### 10. Definition, `formula_type`, fiscal 2006-2025

- **What was wrong or missing.** A flat amount per child and a capped second tier were first labelled a formula or a fixed sum. A pass then read two kinds of program together.
- **How we found it.** A verification pass and then a later audit.
- **What settled it.** The dollar schedule is the only main program, so the year takes its class. The high-cost grants are a smaller separate program.
- **Rounds and evidence.** R19, R20. Passages CO-0018, CO-0023. Rules US-R02, US-R27, US-R34. Changes CO-H026, CO-H027, CO-H028, CO-H029, CO-H030.
- **What the change log holds.** A standard note on how the value was checked for 4 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2006 | Formula | none | R19 Categorical |
| `formula_type` | 2007-2025 | Formula and Stipulated | R19 Hybrid | R20 Categorical |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 2006-2025 | blank | R03 multiplier → R19 dollar_tier → R20 na | R21 dollar_tier |

## Other changes

28 of the 71 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 20, `weight_unit` 8. `value_history.csv` lists them.

## Still open

- The paid share for 2014 and 2018 is blank because the lines of the report disagree.
- The high-cost share columns for 2009 to 2025 hold no number. The law sets a fixed sum for them, and a claim is paid whole until the money is spent.
- The paid share covers only the applications received. Fewer than half of the units applied from 2015.
- The computed amount of about 430 dollars for 2004 and 2005 is not a printed rate and carries medium confidence.
- No amount per child is stored for 1996 to 2003.
