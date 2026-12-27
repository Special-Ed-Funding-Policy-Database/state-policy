# Louisiana: how the values were settled

Louisiana paid for special education through a weight of 150 percent in its Minimum Foundation Program, on a base amount set each year. From 2015 a High Cost Services allocation was added. Our first reading carried one recent base over all years and held wrong weights for 2025. A July 2026 review built a base series and later readers corrected single years from the printed amounts. The values for 1995-1996 were removed because no document supports them.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `LA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | Our search found documents that show general pupil weighting but no special education term. | `weight_unit` na |  |  |
| 1997 | The Minimum Foundation Program added a weight of 150 percent for each student with an exceptionality on a base amount per pupil. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 2602; `weight_unit` multiplier; `weight_basis` additional | LA-0001, LA-0002 |  |
| 1998-2006 | The same weight applied. The state shared the cost with districts in two levels and protected districts against loss of prior funding. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 8 values from 2929 to 3554; `weight_unit` multiplier; `weight_basis` additional | LA-0003, LA-0004, LA-0005, LA-0007, LA-0009, LA-0012, LA-0013 |  |
| 2007-2009 | The same weight applied on a base that grew each year. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 3 values from 3652 to 3855; `weight_unit` multiplier; `weight_basis` additional | LA-0022, LA-0024, LA-0025, LA-0028, LA-0030 |  |
| 2010-2014 | The base was held at $3,855. A court held the 2013 funding resolution invalid. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 3855; `weight_unit` multiplier; `weight_basis` additional | LA-0004, LA-0031, LA-0034, LA-0036, LA-0039 |  |
| 2015-2024 | The weight continued. A High Cost Services allocation was added for students whose cost passed three times the state average. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 3961 and 4015; `cost_threshold_multiplier` 3; `weight_unit` multiplier; `weight_basis` additional | LA-0043, LA-0044, LA-0045, LA-0046, LA-0048, LA-0051, LA-0054, LA-0058 | LA-R01 |
| 2025 | The same formula and high cost allocation continued. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 1.5; `n_weight_categories` 1; `primary_weight_value` 1.5; `base_perpupil_amount` 4015; `cost_threshold_multiplier` 3; `weight_unit` multiplier; `weight_basis` additional | LA-0044, LA-0052, LA-0061, LA-0062 | LA-R01 |

## What changed and why

### 1. Wrong number, `min_weight_value`, `primary_weight_value`, `max_weight_value`, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** The 2024-25 formula gives one weight of 150 percent for students with disabilities.
- **Rounds and evidence.** R02, R20. Passages LA-0052, LA-0061. Changes LA-H040, LA-H042, LA-H045, LA-H046.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 2.5 | none | R02 1.5 |
| `min_weight_value` | 2025 | 0.22 | none | R02 1.5 |
| `n_weight_categories` | 2025 | 5 | none | R20 1 |
| `primary_weight_value` | 2025 | 0.22 | none | R02 1.5 |

### 2. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was not plausible as an amount for each pupil.
- **How we found it.** A follow-up to a full audit blanked amounts outside a plausible range.
- **What settled it.** The change note blanks per pupil amounts below 1,000 dollars or above 50,000 dollars. Our reading is that the state pays through a weight and states no such amount.
- **Rounds and evidence.** R08. Changes LA-H048.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 883.3 | none | R08 blank |

### 3. Wrong year, `base_perpupil_amount`, fiscal 1995-2019

- **What was wrong or missing.** The base of 2020 and later had been carried back over all earlier years.
- **How we found it.** A review of what one more mild student brings a district.
- **What settled it.** The base was set for each year by legislative resolution.
- **Rounds and evidence.** R09. Passages LA-0012, LA-0030, LA-0045. Changes LA-H016, LA-H017, LA-H018, LA-H019, LA-H020, LA-H021, LA-H022, LA-H023 and 3 more.
- **What the change log holds.** Nothing for 11 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1996 | 4015 | R09 3020 | R20 blank |
| `base_perpupil_amount` | 1997-1998, 2005-2007 | 4015 | R09 4 values from 3020 to 3651 | R20 5 values from 2602 to 3652 |
| `base_perpupil_amount` | 1999-2004, 2008-2019 | 4015 | none | R09 8 values from 3020 to 3961 |

### 4. Wrong number, `base_perpupil_amount`, fiscal 1997-1998

- **What was wrong or missing.** The July 2026 series gave these years the 1999 figure.
- **How we found it.** Readers checked each year.
- **What settled it.** An agency table prints 2602 for 1997 and 2929 for 1998.
- **Rounds and evidence.** R20. Passages LA-0002, LA-0005. Changes LA-H028, LA-H029.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1997-1998 | 4015 | R09 3020 | R20 2602 and 2929 |

### 5. Wrong number, `base_perpupil_amount`, fiscal 2005-2007

- **What was wrong or missing.** The stored figures were one dollar below the printed amounts.
- **How we found it.** Not recorded
- **What settled it.** The documents print each base.
- **Rounds and evidence.** R20. Passages LA-0019, LA-0024. Changes LA-H030, LA-H031, LA-H032.
- **What the change log holds.** A reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2005-2007 | 4015 | R09 3 values from 3458 to 3651 | R20 3 values from 3459 to 3652 |

### 6. Unsupported value removed, `allocation_mechanism`, `base_perpupil_amount`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_unit`, fiscal 1995-1996

- **What was wrong or missing.** No saved record for these years printed the values.
- **How we found it.** A rule that a missing record never settles a value, followed by a search.
- **What settled it.** No document was found.
- **Rounds and evidence.** R20. Changes LA-H001, LA-H027, LA-H041, LA-H043, LA-H044, LA-H047, LA-H051.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 1995-1996 | Single weight | none | R20 blank |
| `base_perpupil_amount` | 1995-1996 | 4015 | R09 3020 | R20 blank |
| `max_weight_value` | 1995-1996 | 1.5 | none | R20 blank |
| `min_weight_value` | 1995-1996 | 1.5 | none | R20 blank |
| `n_weight_categories` | 1995-1996 | 1 | none | R20 blank |
| `primary_weight_value` | 1995-1996 | 1.5 | none | R20 blank |
| `weight_unit` | 1995-1996 | blank | R03 multiplier | R20 na |

### 7. Unsupported value removed, `formula_type`, fiscal 1995-1996

- **What was wrong or missing.** The documents show general pupil weighting but print no special education count term.
- **How we found it.** A search of the saved sources.
- **What settled it.** No document settled the type.
- **Rounds and evidence.** R21. Rules US-R22, US-R26. Changes LA-H039.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | none | R21 blank |

### 8. Definition, `formula_type`, fiscal 2015-2025

- **What was wrong or missing.** Our reading is that Hybrid counted the high cost allocation as a second main channel, which the rule on funding types does not allow. The change rows give no reason.
- **How we found it.** Not recorded
- **What settled it.** The weight is the main channel.
- **Rounds and evidence.** R19, R20. Passages LA-0043, LA-0044. Rules US-R02. Changes LA-H035, LA-H036, LA-H037, LA-H038.
- **What the change log holds.** A standard note on how the value was checked for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2015-2025 | Formula | R19 Hybrid | R20 Formula |

### 9. Missing value, `cost_threshold_multiplier`, fiscal 2015-2025

- **What was wrong or missing.** The threshold of the high cost allocation had not been stored.
- **How we found it.** A reading of the yearly resolutions and agency documents.
- **What settled it.** The formula funds a student whose cost passes three times the state average expenditure per pupil.
- **Rounds and evidence.** R21. Passages LA-0044. Rules US-R13. Changes LA-H033, LA-H034.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 2015-2025 | blank | none | R21 3 |

### 10. New column, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** An automated search did not find the record for the basis. The earlier value was restored.
- **How we found it.** Not recorded
- **What settled it.** The formula adds the weight to the weight of one for every member.
- **Rounds and evidence.** R03, R20. Passages LA-0008, LA-0025. Changes LA-H049, LA-H050.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1997-2025 | blank | none | R20 additional |
| `weight_unit` | 1995-1996 | blank | R03 multiplier | R20 na |
| `weight_unit` | 1997-2025 | blank | none | R03 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2015-2025 | Formula | R19 Hybrid | R20 Formula |

## Other changes

14 of the 51 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 14. `value_history.csv` lists them.

## Still open

- The weight for 2013 remains unverified because a court held that year's funding resolution invalid.
- Many weight entries for 2013-2022 and some threshold years follow a convention.
- No document was found for 1995-1996.
- The share paid by the high cost allocation below the top tier is not printed.
- A later search for faults in the database did not cover Louisiana.
