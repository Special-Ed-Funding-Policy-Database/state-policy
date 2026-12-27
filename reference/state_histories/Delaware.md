# Delaware: how the values were settled

Delaware funded special education through units, with a set number of pupils in each group earning one unit. Our first reading carried the 2012 schedule of three levels of need back over earlier years and labeled the pupils per unit as weight multipliers. Later reading of the divisor tables and code editions restored the older disability classes, changed the unit to divisor and applied rules on which entries count.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `DE-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state funded school districts by units of pupils. A set number of pupils in a disability group earned one unit. The annual act paid salaries and other costs for the units and added separate programs such as private placements and summer programs. | `formula_type` Formula; `max_weight_value` 15; `min_weight_value` 4; `n_weight_categories` 12; `primary_weight_value` 8; `support_unit_divisor` 8; `weight_unit` divisor | DE-0009, DE-0010, DE-0011, DE-0013 | DE-R04, DE-R06, DE-R07 |
| 1998-2002 | The same unit system applied. The state printed a divisor table with twelve special education entries. | `formula_type` Formula; `max_weight_value` 15; `min_weight_value` 4; `n_weight_categories` 12; `primary_weight_value` 8; `support_unit_divisor` 8; `weight_unit` divisor | DE-0033, DE-0062 | DE-R01, DE-R04 |
| 2003-2011 | The state code set the pupils per unit for each disability class. Related services units were assigned on top. A separate autism program had its own ratio. | `formula_type` Formula; `max_weight_value` 15; `min_weight_value` 4; `n_weight_categories` 13; `primary_weight_value` 8; `support_unit_divisor` 8; `weight_unit` divisor | DE-0036, DE-0037, DE-0035, DE-0044 | DE-R01, DE-R02, DE-R03 |
| 2012-2021 | A 2011 law replaced the disability classes with three levels of need, called basic, intensive and complex. | `formula_type` Formula; `max_weight_value` 8.4; `min_weight_value` 2.6; `n_weight_categories` 3; `primary_weight_value` 8.4; `support_unit_divisor` 8.4; `weight_unit` divisor | DE-0047, DE-0049, DE-0051 | DE-R02, DE-R05 |
| 2022-2023 | A basic special education level for kindergarten to grade 3 was added with its own ratio. | `formula_type` Formula; `max_weight_value` 12.2 and 10.2; `min_weight_value` 2.6; `n_weight_categories` 4; `primary_weight_value` 8.4; `support_unit_divisor` 8.4; `weight_unit` divisor | DE-0053, DE-0054, DE-0055, DE-0057 | DE-R02, DE-R05 |
| 2024-2025 | The basic level ran from kindergarten through grade 12 at one unit for 8.4 pupils. | `formula_type` Formula; `max_weight_value` 8.4; `min_weight_value` 2.6; `n_weight_categories` 3; `primary_weight_value` 8.4; `support_unit_divisor` 8.4; `weight_unit` divisor | DE-0058, DE-0059, DE-0060 | DE-R05 |

## What changed and why

### 1. Wrong year, `max_weight_value`, `min_weight_value`, fiscal 1995-2011

- **What was wrong or missing.** The numbers of the schedule that began in 2012 had been carried back over earlier years.
- **How we found it.** A review of which year each stored figure was tied to. The 1998 note says the stored value came from the later schedule.
- **What settled it.** The 1997-98 divisor table and the code editions of the later years.
- **Rounds and evidence.** R20, R21, R24. Passages DE-0009, DE-0010, DE-0036. Rules DE-R01, DE-R06. Changes DE-H016, DE-H017, DE-H018, DE-H019, DE-H020, DE-H021, DE-H022, DE-H024 and 12 more.
- **What the change log holds.** A reason in words or a quotation for 14 changes, a standard note on how the value was checked for 4 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1997 | 8.4 | R20 blank | R24 15 |
| `max_weight_value` | 1998, 2004-2011 | 8.4 | none | R20 15 |
| `max_weight_value` | 1999-2003 | 8.4 | R20 blank | R21 15 |
| `min_weight_value` | 1995-1997 | 2.6 | R20 blank | R24 4 |
| `min_weight_value` | 1998, 2004-2011 | 2.6 | none | R20 4 |
| `min_weight_value` | 1999-2003 | 2.6 | R20 blank | R21 4 |

### 2. Wrong year, `n_weight_categories`, fiscal 1995-2011

- **What was wrong or missing.** The three levels of the 2012 schedule had been carried back. The older law named each disability class.
- **How we found it.** The same review of years and a count of the printed classes.
- **What settled it.** The divisor table and the code list of classes.
- **Rounds and evidence.** R20, R21, R24. Passages DE-0033, DE-0044. Rules DE-R01. Changes DE-H043, DE-H044, DE-H045, DE-H046, DE-H047, DE-H053, DE-H054, DE-H055 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a standard note on how the value was checked for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1997 | 3 | R20 blank | R24 12 |
| `n_weight_categories` | 1998, 2006-2011 | 3 | R20 13 and 15 | R21 12 and 13 |
| `n_weight_categories` | 1999-2005 | 3 | R20 blank | R21 12 and 13 |

### 3. Definition, `n_weight_categories`, fiscal 1998, 2006-2011

- **What was wrong or missing.** The vocational units are a separate program, two classes printed as one count once and a class for children below school age does not count.
- **How we found it.** A second transcription of the schedules under the counting rules.
- **What settled it.** The rules on which printed entries count.
- **Rounds and evidence.** R21. Passages DE-0033, DE-0044. Rules DE-R01, US-R44, US-R45, US-R28. Changes DE-H052, DE-H056, DE-H057.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1998, 2006-2011 | 3 | R20 13 and 15 | R21 12 and 13 |

### 4. Definition, `max_weight_value`, `n_weight_categories`, fiscal 2012-2025

- **What was wrong or missing.** A review first raised the maximum to 12.8 and the counts to 4 and 5 by taking in every printed entry. A rule then removed entries for children below school age, summer programs and outside placements. The 8.4 maximum for 2012 to 2021 came back.
- **How we found it.** A review of the year tie of each figure and then a rule on which entries count.
- **What settled it.** The 2011 schedule and the later acts that add a level for the early grades.
- **Rounds and evidence.** R20, R21. Passages DE-0047, DE-0053, DE-0057, DE-0059. Rules US-R45, US-R05, US-R06. Changes DE-H023, DE-H026, DE-H027, DE-H028, DE-H029, DE-H048, DE-H049, DE-H050 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 8 changes and a reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2012-2023 | 8.4 | R20 12.8 | R21 3 values from 8.4 to 12.2 |
| `n_weight_categories` | 2012-2024 | 3 | R20 4 and 5 | R21 3 and 4 |
| `n_weight_categories` | 2025 | 1 | R02 3 → R20 4 | R21 3 |

### 5. Wrong number, `max_weight_value`, `min_weight_value`, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** The first 2025 row held placeholder like figures of 1. How they arose is not recorded.
- **How we found it.** A first cleaning pass.
- **What settled it.** The divisor schedule for the year.
- **Rounds and evidence.** R02. Passages DE-0059, DE-0058. Changes DE-H015, DE-H031, DE-H042.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 1 | none | R02 8.4 |
| `min_weight_value` | 2025 | 1 | none | R02 2.6 |
| `n_weight_categories` | 2025 | 1 | R02 3 → R20 4 | R21 3 |

### 6. Wrong number, `primary_weight_value`, fiscal 2018-2020

- **What was wrong or missing.** The 2.6 is the ratio for the complex level of need. The main entry is the basic level.
- **How we found it.** A review of the year tie of each figure.
- **What settled it.** The basic unit of one unit for 8.4 pupils.
- **Rounds and evidence.** R02, R20. Passages DE-0049, DE-0051. Changes DE-H063, DE-H066.
- **What the change log holds.** A reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 2018 | 2.6 | none | R20 8.4 |
| `primary_weight_value` | 2019-2020 | blank | R02 2.6 | R20 8.4 |

### 7. Missing value, `primary_weight_value`, fiscal 1995-2017, 2021-2025

- **What was wrong or missing.** The main divisor was not stored.
- **How we found it.** Later passes over the schedules of each year.
- **What settled it.** The learning disability ratio of one unit for 8 pupils and after 2011 the basic ratio of 8.4.
- **Rounds and evidence.** R05, R20, R21, R24. Passages DE-0011, DE-0037, DE-0051. Rules US-R43, DE-R01. Changes DE-H064, DE-H065, DE-H067, DE-H068, DE-H069, DE-H070, DE-H071, DE-H072.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 3 changes, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 1995-1997 | blank | none | R24 8 |
| `primary_weight_value` | 1998-2011 | blank | none | R21 8 |
| `primary_weight_value` | 2012-2017, 2021-2024 | blank | none | R20 8.4 |
| `primary_weight_value` | 2025 | blank | none | R05 8.4 |

### 8. Missing value, `support_unit_divisor`, fiscal 1995-2025

- **What was wrong or missing.** The column for pupils per unit was empty although the state funds by units.
- **How we found it.** An audit of the 2025 encoding in May 2026 and later passes.
- **What settled it.** The reference divisor printed by each schedule.
- **Rounds and evidence.** R05, R20, R21, R24. Passages DE-0033, DE-0059. Changes DE-H074, DE-H075, DE-H076, DE-H077, DE-H078, DE-H079, DE-H080, DE-H081 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a standard note on how the value was checked for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `support_unit_divisor` | 1995-1997 | blank | none | R24 8 |
| `support_unit_divisor` | 1998-2023 | blank | none | R21 8 and 8.4 |
| `support_unit_divisor` | 2024 | blank | none | R20 8.4 |
| `support_unit_divisor` | 2025 | blank | none | R05 8.4 |

### 9. Wrong unit, `weight_unit`, fiscal 1998, 2004-2025

- **What was wrong or missing.** The stored figures are pupils per unit and had been labeled weight multipliers.
- **How we found it.** An audit of the 2025 values and then a review of the other years.
- **What settled it.** The state code, which gives the number of pupils that earns one unit.
- **Rounds and evidence.** R05, R20. Passages DE-0037, DE-0060. Changes DE-H084, DE-H086, DE-H087, DE-H088, DE-H089, DE-H090, DE-H091.
- **What the change log holds.** A reason in words or a quotation for 5 changes, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1998, 2004-2024 | blank | R03 multiplier | R20 divisor |
| `weight_unit` | 2025 | blank | R03 multiplier | R05 divisor |

### 10. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** A figure of 65 is not a dollar amount per pupil.
- **How we found it.** A screen for implausible dollar amounts.
- **What settled it.** The value fell below the 1,000 dollar floor used to screen dollar amounts per pupil.
- **Rounds and evidence.** R08. Changes DE-H073.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 65 | none | R08 blank |

### 11. Missing value, `formula_type`, fiscal 1995-1997

- **What was wrong or missing.** The label was not wrong. It was taken out because no record of these years had been found and it came back after the annual acts were read.
- **How we found it.** A state by state reading of saved records.
- **What settled it.** The annual acts that fund units.
- **Rounds and evidence.** R21, R24. Passages DE-0013, DE-0015, DE-0027. Rules US-R53. Changes DE-H013, DE-H014.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1997 | Formula | R21 blank | R24 Formula |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2012-2021 | 8.4 | R20 12.8 | R21 8.4 |
| `n_weight_categories` | 2012-2021, 2024 | 3 | R20 4 | R21 3 |
| `n_weight_categories` | 2025 | 1 | R02 3 → R20 4 | R21 3 |
| `formula_type` | 1995-1997 | Formula | R21 blank | R24 Formula |

## Other changes

17 of the 94 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 12, `weight_unit` 5. `value_history.csv` lists them.

## Still open

- No dollar value of a unit is computed for any year.
- The entry count and the divisors of 1995 to 1997 and 1999 to 2002 are continued from the 1997-98 table and later acts.
- The 2011 program list still shows one program for children with disabilities with unclear funding. A 2010 law had replaced it.
- No single statewide base amount exists and the base column is blank by rule.

## Errors and open questions listed after the release

- `funded_channels`, DE-C4, Program for Children with Disabilities, fiscal 2011. In the release: listed, with funded = unclear. In the law: replaced by 77 Del. Laws ch. 363, approved July 12, 2010.
