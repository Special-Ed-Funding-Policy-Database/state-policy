# Hawaii: how the values were settled

Hawaii is one statewide school district. It paid for special education through legislative appropriations, then a fixed sum shared by pupil counts in 2000 and 2001, then staff positions allocated from counts of identified pupils and from 2021 also a per pupil allocation. Our first reading stored factors of 0.1 as weights and typed every year as a formula. Later rounds removed the factors, tried several types and returned the staffing years to formula. The reading ended with no statewide weight or amount and with 1995-1999 untyped.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `HI-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state is one school district. Our search found no record that prints how the main special education money was divided. | `weight_unit` na | HI-0001 | HI-R02 |
| 1997-1999 | The legislature appropriated special education money and money for services under a court consent decree. The class of the main program is not printed. | `weight_unit` na | HI-0002, HI-0025, HI-0026, HI-0027 | HI-R02 |
| 2000-2001 | A fixed sum was shared pro rata among school districts by their counts of pupils under the federal disability law. A minimum amount per pupil also applied. | `formula_type` Categorical; `weight_unit` na | HI-0060, HI-0062 | HI-R01 |
| 2002-2020 | The department gave schools and areas teacher and assistant positions from counts of identified pupils. A weighted matrix was used first and a share of total enrollment in special education later. | `formula_type` Formula; `weight_unit` na | HI-0067, HI-0071, HI-0073, HI-0074, HI-0075, HI-0076, HI-0079, HI-0080, HI-0081 | HI-R02 |
| 2021-2025 | A special education allocation per pupil was added, with a base amount for each school and factors on identified pupils. Its factors are internal to the single district. | `formula_type` Formula; `weight_unit` na | HI-0082, HI-0083, HI-0084, HI-0086, HI-0087 | HI-R02 |

## What changed and why

### 1. Unsupported value removed, `min_weight_value`, `max_weight_value`, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** For 2021-2025 the factor is an internal allocation of one district and not a state weight. For 1995-2003 and 2005 no record settled the factor values. For 2004 and 2006-2020 the reason is not recorded.
- **How we found it.** A rule that a missing record never settles a value and a ruling on internal factors.
- **What settled it.** Factors used inside the single district are not statewide pupil weights.
- **Rounds and evidence.** R20. Passages HI-0083. Rules HI-R02, US-R16. Changes HI-H061, HI-H062, HI-H063, HI-H064, HI-H065, HI-H066, HI-H067, HI-H070 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 4 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2025 | 0.1 | none | R20 blank |
| `min_weight_value` | 1995-2025 | 0.1 | none | R20 blank |
| `n_weight_categories` | 2006-2014, 2021-2025 | 4 and 1 | none | R20 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 | R20 blank |

### 2. Not recorded, `n_weight_categories`, fiscal 1995-2005, 2015-2020

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes HI-H068, HI-H069.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2005, 2018-2020 | 0 | none | R02 blank |
| `n_weight_categories` | 2015-2017 | 0 | R02 1 | R20 blank |

### 3. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** With no stored weight the unit must be na.
- **How we found it.** Readers verified cells and a later check applied the column definition.
- **What settled it.** For 2021-2025 and 2002-2020 the weights are internal allocations of the single district and not statewide pupil weights (HI-R02). For 1995-1999 and 2005 no saved record shows a weight structure. For 2004, 2006-2012 and 2020 the change rows give only a ledger reference.
- **Rounds and evidence.** R03, R19, R20. Rules HI-R02. Changes HI-H073, HI-H074, HI-H075, HI-H076, HI-H077, HI-H078, HI-H079, HI-H080 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a standard note on how the value was checked for 5 changes, a reference to a working file for 4 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1999, 2005, 2020-2025 | blank | R03 multiplier | R20 na |
| `weight_unit` | 2000-2001, 2013-2019 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2002-2004, 2006-2012 | blank | R03 multiplier → R19 divisor and na_categorical | R20 na |

### 4. Label, `formula_type`, fiscal 2000-2001

- **What was wrong or missing.** The earlier label did not fit a fixed sum shared by pupil counts.
- **How we found it.** Two readers read the appropriation proviso.
- **What settled it.** A 1999 act shares fixed sums pro rata among school districts.
- **Rounds and evidence.** R19. Passages HI-0060, HI-0062. Rules HI-R01. Changes HI-H037.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2000-2001 | Formula | none | R19 Categorical |

### 5. Label, `formula_type`, fiscal 2004, 2007-2019

- **What was wrong or missing.** The interim types did not describe positions allocated from counts of identified pupils. We recorded the 2007-2009 types as errors.
- **How we found it.** We compared the years and applied one rule to the same staffing method.
- **What settled it.** Positions that follow identified counts inside the single district are a formula.
- **Rounds and evidence.** R19, R20, R21. Passages HI-0073, HI-0075, HI-0076, HI-0080. Rules HI-R02, US-R27. Changes HI-H038, HI-H039, HI-H040, HI-H041, HI-H042, HI-H043, HI-H044, HI-H046 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes, a standard note on how the value was checked for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2004, 2011-2012, 2016-2019 | Formula | R19 Weighted or Stipulated or Line-item budget | R20 Formula |
| `formula_type` | 2007-2009 | Formula | R19 Categorical | R21 Formula |
| `formula_type` | 2010, 2013-2015 | Formula | R19 Categorical or Stipulated or Line-item budget → R20 blank | R21 Formula |

### 6. Missing value, `formula_type`, fiscal 2010, 2013-2015, 2020

- **What was wrong or missing.** The types were taken out because no record for the year had settled the method. The removal itself did not show them to be wrong. The labels Categorical, Stipulated and Line-item budget were later replaced by Formula.
- **How we found it.** A search for an annual record, followed by the reading of record rows.
- **What settled it.** The staffing distribution was funded in each of these years.
- **Rounds and evidence.** R20, R21. Passages HI-0074, HI-0079, HI-0081. Rules HI-R02, US-R27. Changes HI-H045, HI-H048, HI-H049, HI-H051, HI-H056, HI-H057, HI-H058.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2010, 2013-2015 | Formula | R19 Categorical or Stipulated or Line-item budget → R20 blank | R21 Formula |
| `formula_type` | 2020 | Formula | R20 blank | R21 Formula |

### 7. Unsupported value removed, `formula_type`, fiscal 1995-1999, 2002-2003

- **What was wrong or missing.** No saved record printed the class of the main program. Records later settled 2002 and 2003.
- **How we found it.** A search of the saved documents and a later set of state records.
- **What settled it.** For 1995-1996 no saved record shows a main program. For 1997-1999 no saved record prints the class of the main program. For 2002 and 2003 the staffing method is the main program.
- **Rounds and evidence.** R21, R23. Passages HI-0065, HI-0067. Rules US-R26, HI-R02. Changes HI-H052, HI-H053, HI-H059, HI-H060.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1999 | Formula | none | R21 blank |
| `formula_type` | 2002-2003 | Formula | R21 blank | R23 Formula |

### 8. Wrong program, `allocation_mechanism`, fiscal 2002-2005

- **What was wrong or missing.** The descriptions did not match the record rows of the year. We recorded them as errors.
- **How we found it.** The descriptions were recomputed from the record rows.
- **What settled it.** The staffing method is the main program in these years.
- **Rounds and evidence.** R23, R25. Passages HI-0065, HI-0067, HI-0071. Rules HI-R02. Changes HI-H033, HI-H034, HI-H035, HI-H036.
- **What the change log holds.** A standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2002-2004 | Centralized state allocation (single district) | R21 other special-education programs or other special-education programs; overlays: Aid per approved staff position or program or Pupil weights on identified special-education pupils; overlays: Aid per approved staff position or program | R23 Funded units from identified pupil counts; overlays: other special-education programs and Funded units from identified pupil counts; overlays: other special-education programs, Aid per approved staff position or program |
| `allocation_mechanism` | 2005 | Centralized state allocation (single district) | R21 Funded units from identified pupil counts; overlays: Aid per approved staff position or program | R25 Funded units from identified pupil counts; overlays: other special-education programs, Aid per approved staff position or program |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2002-2003 | Formula | R21 blank | R23 Formula |
| `formula_type` | 2004, 2011-2012, 2016-2019 | Formula | R19 Weighted or Stipulated or Line-item budget | R20 Formula |
| `formula_type` | 2007-2009 | Formula | R19 Categorical | R21 Formula |
| `formula_type` | 2010, 2013-2015 | Formula | R19 Categorical or Stipulated or Line-item budget → R20 blank | R21 Formula |
| `formula_type` | 2020 | Formula | R20 blank | R21 Formula |

## Other changes

32 of the 85 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 32. `value_history.csv` lists them.

## Still open

- No record settles the type of the main program for 1995-1999.
- The first year of the proportional staffing method is not decided.
- Several types for 2003-2024 follow a convention for the year.
- A known fault remains. Capital items for special education classrooms are missing for 1996, 2000-2001, 2006-2007 and 2012-2013.
