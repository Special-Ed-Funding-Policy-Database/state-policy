# West Virginia: how the values were settled

West Virginia paid for special education inside its school aid staffing formula, which counted each special education pupil two additional times through 2008. A 2008 act moved the staffing steps to net enrollment, with a comparison to the old computation through 2013. A county appropriation and a high acuity fund also paid for special education. Our first reading held a base of 224, no weights and mostly the label Stipulated. Later rounds added the weight, the county amounts per pupil and the high cost terms, and left the label blank where no record prints it.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `WV-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | The state paid counties through the Public School Support Program. Staff allowances were limited by ratios per 1000 pupils in adjusted enrollment, which added twice the number of special education pupils to net enrollment. Gifted pupils were in the same count. | `formula_type` Formula; `max_weight_value` 2; `min_weight_value` 2; `n_weight_categories` 1; `primary_weight_value` 2; `weight_unit` multiplier; `weight_basis` additional | WV-0001, WV-0002, WV-0079 | US-R05, US-R07 |
| 1999 | The staffing formula continued. The county profile also shows a special education allocation of $30,403 per district plus $62.27 per exceptional pupil from kindergarten to grade 12, with a separate preschool part. | `formula_type` Hybrid; `max_weight_value` 2; `min_weight_value` 2; `n_weight_categories` 1; `primary_weight_value` 2; `sped_perpupil_amount` 62.27; `weight_unit` multiplier; `weight_basis` additional | WV-0011, WV-0013, WV-0080 | WV-R06, US-R09 |
| 2000-2008 | Staff allowances used adjusted enrollment, with special education pupils weighted two additional times. | `formula_type` Formula; `max_weight_value` 2; `min_weight_value` 2; `n_weight_categories` 1; `primary_weight_value` 2; `weight_unit` multiplier; `weight_basis` additional | WV-0002, WV-0013, WV-0014, WV-0015, WV-0081 | US-R05, US-R07 |
| 2009-2011 | A 2008 act moved the staffing steps to net enrollment from 2009 but kept a comparison with the old computation through 2013. A county appropriation for exceptional children and a high acuity appropriation ran beside it. | `weight_unit` na | WV-0016, WV-0018 | WV-R02, WV-R04, WV-R06 |
| 2012-2016 | The county appropriation for special education was paid by a table with a base per county and a printed amount per school age exceptional pupil. High acuity requests were paid in part from an appropriation combined with federal funds. The staffing comparison with the old count ended after 2013. | `formula_type` Categorical; `max_weight_value` 3 values from 67.9997 to 68.9234, blank in other years; `min_weight_value` 3 values from 67.9997 to 68.9234, blank in other years; `n_weight_categories` 1; `sped_perpupil_amount` 3 values from 67.9997 to 68.9234, blank in other years; `high_cost_threshold` 3 values from 33400 to 33719, blank in other years; `cost_threshold_multiplier` 3, blank in other years; `realized_rate_pct` 46 and 33, blank in other years; `weight_unit` dollar_tier and na | WV-0032, WV-0036, WV-0042, WV-0037, WV-0039, WV-0043 | WV-R01, WV-R05, WV-R06 |
| 2017-2021 | The main staffing formula followed net enrollment. The county appropriation and the high acuity fund continued, but no county table was saved for these years. | `high_cost_threshold` 5 values from 33824 to 37920; `cost_threshold_multiplier` 3; `realized_rate_pct` 3 values from 28 to 33, blank in other years; `weight_unit` na | WV-0045, WV-0048, WV-0050, WV-0053, WV-0054, WV-0046, WV-0052, WV-0055 | WV-R02, WV-R06 |
| 2022-2025 | The county table paid a base per county plus an amount per school age exceptional pupil. The high acuity fund paid a share of requests above a cost criterion. | `formula_type` Categorical; `max_weight_value` 4 values from 73.7533 to 78.4892; `min_weight_value` 4 values from 73.7533 to 78.4892; `n_weight_categories` 1; `sped_perpupil_amount` 4 values from 73.7533 to 78.4892; `high_cost_threshold` 3 values from 39653 to 46839, blank in other years; `cost_threshold_multiplier` 3; `realized_rate_pct` 27 and 33, blank in other years; `weight_unit` dollar_tier | WV-0060, WV-0061, WV-0069, WV-0077, WV-0057, WV-0070, WV-0076, WV-0067, WV-0073 | WV-R01, WV-R03, WV-R06 |

## What changed and why

### 1. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R07. Changes WV-H022.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 224 | none | R07 blank |

### 2. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes WV-H076.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2008 | 0 | R02 blank | R21 1 |
| `n_weight_categories` | 2009-2011, 2017-2021 | 0 | none | R02 blank |
| `n_weight_categories` | 2012-2016, 2022-2025 | 0 | R02 blank | R23 1 |

### 3. Missing value, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, `weight_unit`, fiscal 1995-2013

- **What was wrong or missing.** The weight of two additional counts for each special education pupil was not stored. An interim step marked the unit as not applicable because the columns were empty, and the unit came back with the values.
- **How we found it.** The statute and the 1998-99 county profile were read.
- **What settled it.** Adjusted enrollment is net enrollment plus twice the number of pupils enrolled for special education.
- **Rounds and evidence.** R20, R21. Passages WV-0001, WV-0013, WV-0015, WV-0079. Rules US-R05, US-R06, US-R07. Changes WV-H056, WV-H057, WV-H058, WV-H066, WV-H067, WV-H068, WV-H077, WV-H078 and 11 more.
- **What the change log holds.** A reason in words or a quotation for 19 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2008 | blank | none | R21 2 |
| `min_weight_value` | 1995-2008 | blank | none | R21 2 |
| `n_weight_categories` | 1995-2008 | 0 | R02 blank | R21 1 |
| `primary_weight_value` | 1995-2008 | blank | none | R21 2 |
| `weight_basis` | 1995-2008 | blank | none | R21 additional |
| `weight_unit` | 1995-2008 | blank | R03 multiplier → R20 na | R21 multiplier |
| `weight_unit` | 2009-2011, 2013 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2012 | blank | R03 multiplier → R20 na | R23 dollar_tier |

### 4. Missing value, `sped_perpupil_amount`, `formula_type`, fiscal 1999

- **What was wrong or missing.** The county amount per exceptional pupil was missing, and the label left out that second channel.
- **How we found it.** The 1998-99 county profile was read.
- **What settled it.** The profile prints a base plus $62.27 per exceptional pupil for every district beside the weighted enrollment formula.
- **Rounds and evidence.** R21. Passages WV-0011, WV-0013. Rules WV-R06, US-R01, US-R02. Changes WV-H036, WV-H091.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999 | Stipulated | R20 Formula | R21 Hybrid |
| `sped_perpupil_amount` | 1999 | blank | none | R21 62.27 |

### 5. Label, `formula_type`, fiscal 1995-2008, 2011-2013

- **What was wrong or missing.** The record gives no reason beyond the change of label.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Passages WV-0002. Changes WV-H033.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1998, 2000-2008 | Stipulated | none | R20 Formula |
| `formula_type` | 1999 | Stipulated | R20 Formula | R21 Hybrid |
| `formula_type` | 2011 | Stipulated | R20 Formula | R21 blank |
| `formula_type` | 2012-2013 | Stipulated | R20 Formula → R21 blank | R23 Categorical |

### 6. Definition, `formula_type`, fiscal 2009-2025

- **What was wrong or missing.** The label was rewritten several times. Round R21 blanked it for 2009-2025 because no saved record printed the class of the funded main program. Round R23 then filled Categorical for 2012-2016 and 2022-2025 from the department tables. It stays blank for 2009-2011 and 2017-2021.
- **How we found it.** A search of the budget acts, the code and the saved agency files by a model.
- **What settled it.** A label stays blank when no record prints the class of the year's main programs. For 2009 to 2011 and 2017 to 2021 it is still blank.
- **Rounds and evidence.** R19, R20, R21. Passages WV-0018. Rules US-R26, WV-R06. Changes WV-H027, WV-H028, WV-H029, WV-H030, WV-H031, WV-H032, WV-H034, WV-H035 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes, a standard note on how the value was checked for 6 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2009, 2017, 2019 | Stipulated | R19 Line-item budget → R20 Stipulated | R21 blank |
| `formula_type` | 2010-2011 | Stipulated | R20 Hybrid and Formula | R21 blank |
| `formula_type` | 2012-2013 | Stipulated | R20 Formula → R21 blank | R23 Categorical |
| `formula_type` | 2014-2016, 2022-2025 | Stipulated and Formula | R19 No separate SPED allocation or Hybrid or High-cost reimbursement → R21 blank | R23 Categorical |
| `formula_type` | 2018, 2020-2021 | Stipulated and Formula | R19 Hybrid and High-cost reimbursement | R21 blank |

### 7. Missing value, `formula_type`, `min_weight_value`, `max_weight_value`, `n_weight_categories`, `sped_perpupil_amount`, `weight_unit`, fiscal 2012-2016, 2022-2025

- **What was wrong or missing.** The county amount per exceptional pupil was not stored. An earlier ruling had held that no saved record after 1999 printed it.
- **How we found it.** Saved county allocation tables were read. For 2013 and 2015 the label and the count rest on the years before and after, and no amount was stored.
- **What settled it.** The state tables print a dollar per school age exceptional pupil in every county row.
- **Rounds and evidence.** R23. Passages WV-0032, WV-0036, WV-0042, WV-0060, WV-0061, WV-0069, WV-0077. Rules WV-R05, WV-R06. Changes WV-H042, WV-H043, WV-H059, WV-H060, WV-H061, WV-H062, WV-H063, WV-H064 and 18 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes and a standard note on how the value was checked for 19 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2012-2013 | Stipulated | R20 Formula → R21 blank | R23 Categorical |
| `formula_type` | 2014-2016, 2022-2025 | Stipulated and Formula | R19 No separate SPED allocation or Hybrid or High-cost reimbursement → R21 blank | R23 Categorical |
| `max_weight_value` | 2012, 2014, 2016, 2022-2025 | blank | none | R23 7 values from 67.9997 to 78.4892 |
| `min_weight_value` | 2012, 2014, 2016, 2022-2025 | blank | none | R23 7 values from 67.9997 to 78.4892 |
| `n_weight_categories` | 2012-2016, 2022-2025 | 0 | R02 blank | R23 1 |
| `sped_perpupil_amount` | 2012, 2014, 2016, 2022-2025 | blank | none | R23 7 values from 67.9997 to 78.4892 |
| `weight_unit` | 2012 | blank | R03 multiplier → R20 na | R23 dollar_tier |
| `weight_unit` | 2014, 2022-2025 | blank | R03 multiplier → R19 na | R23 dollar_tier |
| `weight_unit` | 2016 | blank | R03 multiplier → R19 na_categorical → R20 na | R23 dollar_tier |

### 8. Missing value, `cost_threshold_multiplier`, fiscal 2013-2025

- **What was wrong or missing.** The multiple that defines a high acuity child was not stored.
- **How we found it.** The department's plans and the state policy definition were read.
- **What settled it.** A high acuity child is one whose cost is more than three times the average spending per pupil.
- **Rounds and evidence.** R21, R23. Passages WV-0034, WV-0040, WV-0076. Rules WV-R01, WV-R02. Changes WV-H023, WV-H024, WV-H025, WV-H026.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2013-2024 | blank | none | R23 3 |
| `cost_threshold_multiplier` | 2025 | blank | none | R21 3 |

### 9. Missing value, `high_cost_threshold`, fiscal 2014-2022, 2024-2025

- **What was wrong or missing.** The yearly dollar criterion of the high cost fund was not stored.
- **How we found it.** The department's high cost plans, memos and presentations were read year by year.
- **What settled it.** The department records print the minimum cost of a high cost pupil. For 2022 the first value of 39920 was later changed to 39653, which the 2022 memorandum prints.
- **Rounds and evidence.** R21, R23, R24, R25. Passages WV-0037, WV-0039, WV-0043, WV-0045, WV-0048, WV-0050, WV-0053, WV-0054, WV-0057, WV-0070, WV-0076. Rules WV-R01, WV-R02. Changes WV-H044, WV-H045, WV-H046, WV-H047, WV-H048, WV-H049, WV-H050, WV-H051 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 11 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2014, 2016, 2019-2020 | blank | none | R24 4 values from 33600 to 36734 |
| `high_cost_threshold` | 2015, 2017-2018, 2021 | blank | none | R23 4 values from 33400 to 37920 |
| `high_cost_threshold` | 2022 | blank | R23 39920 | R24 39653 |
| `high_cost_threshold` | 2024 | blank | none | R25 43668 |
| `high_cost_threshold` | 2025 | blank | none | R21 46839 |

### 10. Wrong number, `high_cost_threshold`, fiscal 2022

- **What was wrong or missing.** The agency packet printed two figures. The first one stored came from the funding paragraph, and the record filed the change as a value error.
- **How we found it.** A later reading of the same records.
- **What settled it.** The eligibility definition and the memo print $39,653. This is a limited choice between two printed figures and is marked as an inference.
- **Rounds and evidence.** R24. Passages WV-0057. Rules WV-R03, US-R68. Changes WV-H054.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_threshold` | 2022 | blank | R23 39920 | R24 39653 |

### 11. Missing value, `realized_rate_pct`, fiscal 2014, 2016-2017, 2020-2021, 2024-2025

- **What was wrong or missing.** The share of high acuity requests that the fund paid was not stored.
- **How we found it.** The department's application guidelines and plans were read.
- **What settled it.** The documents print the share of requests paid. Shares printed as approximate were stored as such.
- **Rounds and evidence.** R21, R23. Passages WV-0035, WV-0041, WV-0046, WV-0052, WV-0055, WV-0067, WV-0073. Rules WV-R02, US-R60, US-R67. Changes WV-H085, WV-H086, WV-H087, WV-H088, WV-H089, WV-H090.
- **What the change log holds.** A reason in words or a quotation for 6 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2014, 2016-2017, 2020-2021, 2025 | blank | none | R23 4 values from 28 to 46 |
| `realized_rate_pct` | 2024 | blank | none | R21 27 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2009, 2017, 2019 | Stipulated | R19 Line-item budget → R20 Stipulated | R21 blank |
| `weight_unit` | 1995-2008 | blank | R03 multiplier → R20 na | R21 multiplier |

## Other changes

27 of the 112 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 21, `weight_unit` 6. `value_history.csv` lists them.

## Still open

- For 1995 to 2008, except 1999, no decision says how the county appropriation for exceptional children paid.
- No saved record shows how the county appropriation was divided in 2009 to 2011 and 2017 to 2021. The formula label and weights are blank there.
- No county table was saved for 2013 and 2015.
- The 2022 cost criterion rests on a choice between two printed figures.
- The funded status of two smaller programs is not clear in 2022, 2023 and 2025 although a saved line prints an amount.
