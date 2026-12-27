# Tennessee: how the values were settled

Tennessee paid for special education inside its Basic Education Program through 2023, mainly by generating staff positions from counts of pupils in service options. From 2024 a student-based formula added a weight for each pupil with a disability. Our first readings stored grouped ratios of later years in early years and read percents as weights for 2025. Later rounds restored the yearly option tables, named the unit as a divisor and left the base blank through 2023.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `TN-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state was phasing in the Basic Education Program. The program costed 42 parts of schooling, special education among them, and no district received less than it had in 1990-91. No saved document prints how the special education part was computed. | `weight_unit` na | TN-0001, TN-0002 | TN-R04 |
| 1996 | The Basic Education Program funded special education teachers through caseload ratios, with other staff and supply costs beside them. The saved report prints no ratio. | `formula_type` Formula; `weight_unit` na | TN-0003 | TN-R05 |
| 1997-1998 | The program continued. From July 1997 the law counted identified and served special education pupils as an input. No saved document prints how the count became money. In 1998 the state also made fixed appropriations to its special schools. | `weight_unit` na | TN-0004, TN-0009, TN-0005, TN-0006, TN-0007 | TN-R05 |
| 1999-2003 | The program generated teacher positions from identified and served pupils in ten service options, from 91 pupils per teacher down to 2. It added assistants, supervisors, assessment staff and small amounts per pupil for supplies, travel and equipment. | `formula_type` Formula; `max_weight_value` 91; `min_weight_value` 2; `n_weight_categories` 10; `primary_weight_value` 91; `support_unit_divisor` 91; `weight_unit` divisor | TN-0016, TN-0017, TN-0018, TN-0020, TN-0024, TN-0164 | TN-R02, TN-R03 |
| 2004-2016 | The same ten option ratios applied. For 2006 to 2010 and 2012 we continued the schedule between records and mark it as inferred. A 2007 law made the 2006-07 money a base amount for later years. | `formula_type` Formula; `max_weight_value` 91; `min_weight_value` 2; `n_weight_categories` 10; `primary_weight_value` 91; `support_unit_divisor` 91; `weight_unit` divisor | TN-0033, TN-0040, TN-0043, TN-0049, TN-0062, TN-0170, TN-0172 | US-R53, TN-R06 |
| 2017-2023 | The booklets grouped the options into four ratios of 91, 58.5, 16.5 and 8.5 pupils per teacher. Money still followed generated positions. | `formula_type` Formula; `max_weight_value` 91; `min_weight_value` 8.5; `n_weight_categories` 4; `primary_weight_value` 91; `support_unit_divisor` 91; `weight_unit` divisor | TN-0068, TN-0069, TN-0070, TN-0093, TN-0094, TN-0101 | US-R28, TN-R06 |
| 2024-2025 | A new student-based formula replaced the older program. It added a weight from 15 percent to 150 percent of the base for each pupil with a disability, according to the level of need. Where the new amount was lower than the old funding level, it made up all of the gap in 2024 and 75 percent of it in 2025. | `formula_type` Formula; `max_weight_value` 1.5; `min_weight_value` 0.15; `n_weight_categories` 10; `primary_weight_value` 0.15; `base_perpupil_amount` 6860 and 7075; `weight_unit` multiplier; `weight_basis` additional | TN-0120, TN-0121, TN-0122, TN-0123, TN-0124, TN-0132, TN-0181, TN-0188 | TN-R01 |

## What changed and why

### 1. Wrong year, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `sped_perpupil_amount`, fiscal 2024

- **What was wrong or missing.** The 2024 row still held values of the old program after the new law had taken effect in July 2023.
- **How we found it.** A check of the years on either side of the new law.
- **What settled it.** The new formula applied from the 2023-24 school year, which is fiscal 2024.
- **Rounds and evidence.** R04. Passages TN-0121, TN-0122. Changes TN-H063, TN-H072, TN-H081, TN-H092, TN-H100.
- **What the change log holds.** Nothing for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2024 | 16.5 | none | R04 1.5 |
| `min_weight_value` | 2024 | 8.5 | none | R04 0.15 |
| `n_weight_categories` | 2024 | 10 | R04 8 | R20 10 |
| `primary_weight_value` | 2024 | 8.5 | none | R04 0.15 |
| `sped_perpupil_amount` | 2024 | blank | R04 10612.5 | R20 blank |

### 2. Wrong unit, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** A percent stood where a multiple belongs. The same figure also stood as both ends of the schedule.
- **How we found it.** Not recorded
- **What settled it.** The guide prints weights from 15 percent to 150 percent of the base.
- **Rounds and evidence.** R02. Passages TN-0121, TN-0122. Rules US-R48. Changes TN-H062, TN-H071, TN-H091.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 15 | none | R02 1.5 |
| `min_weight_value` | 2025 | 15 | none | R02 0.15 |
| `primary_weight_value` | 2025 | 15 | none | R02 0.15 |

### 3. Wrong number, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** The count did not reflect the levels of the new schedule.
- **How we found it.** A spot check of each state against its law.
- **What settled it.** The levels of need in the new law.
- **Rounds and evidence.** R03. Passages TN-0181. Changes TN-H080.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2025 | 1 | R03 8 | R20 10 |

### 4. Wrong number, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The amount was ten times the printed amount for the highest level.
- **How we found it.** Not recorded
- **What settled it.** The rate table prints $10,612.50 for the highest level.
- **Rounds and evidence.** R02. Passages TN-0188. Changes TN-H099.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 106125 | R02 10612.5 → R20 1061.25 | R21 blank |

### 5. Wrong number, `sped_perpupil_amount`, fiscal 2024-2025

- **What was wrong or missing.** The column held the amount for the highest level, not for the mildest one. For 2024 the record gives no reason. The figure equals 150 percent of the 2025 base, and the 2024 base is lower.
- **How we found it.** A later reading of the 2024-25 rate table.
- **What settled it.** The column holds the mildest entry of a dollar schedule.
- **Rounds and evidence.** R20. Passages TN-0188, TN-0124. Rules US-R09. Changes TN-H101, TN-H102.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2024 | blank | R04 10612.5 | R20 blank |
| `sped_perpupil_amount` | 2025 | 106125 | R02 10612.5 → R20 1061.25 | R21 blank |

### 6. Definition, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The amount matches the rate table. The change record files the step as a value error. The formula is a weight times a base, so the column for a set dollar amount does not apply.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The weight and the base carry the amount.
- **Rounds and evidence.** R21. Passages TN-0188. Rules US-R23, US-R09. Changes TN-H103.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 106125 | R02 10612.5 → R20 1061.25 | R21 blank |

### 7. Wrong year, `base_perpupil_amount`, fiscal 2024

- **What was wrong or missing.** 7,075 is the base for 2024-25. It stood in 2024.
- **How we found it.** A check of quoted passages against stored numbers.
- **What settled it.** The 2023-24 guide prints a base of $6,860.
- **Rounds and evidence.** R18. Passages TN-0124, TN-0132. Changes TN-H025.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2024 | 7075 | none | R18 6860 |

### 8. Unsupported value removed, `base_perpupil_amount`, fiscal 2015-2023

- **What was wrong or missing.** No saved document supported 7,075 as a base for these years. It is the amount the newer formula prints for 2024-25. For 2022 a salary figure per funded position replaced it.
- **How we found it.** An automated search found no record, and two model readings agreed.
- **What settled it.** An appropriations act prints $50,283 per instructional position for 2022. A later round removed that figure as well, and the release holds no base for these years.
- **Rounds and evidence.** R20. Passages TN-0101, TN-0132. Changes TN-H026, TN-H027.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2015-2021, 2023 | 7075 | R20 blank → R21 7 values from 40447 to 52294 | R27 blank |
| `base_perpupil_amount` | 2022 | 7075 | R20 50283 | R27 blank |

### 9. Missing value, `base_perpupil_amount`, fiscal 2005-2021, 2023

- **What was wrong or missing.** The base column was empty although the yearly booklets print a salary figure per funded position.
- **How we found it.** A search of the saved records.
- **What settled it.** The booklets and a 2007 law print the figure. This reading did not last.
- **Rounds and evidence.** R21. Passages TN-0203, TN-0204, TN-0114. Rules US-R08, US-R10. Changes TN-H028, TN-H029, TN-H030, TN-H031, TN-H032, TN-H033, TN-H034, TN-H035 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 13 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2005-2014 | blank | R21 7 values from 34680 to 40447 | R27 blank |
| `base_perpupil_amount` | 2015-2021, 2023 | 7075 | R20 blank → R21 7 values from 40447 to 52294 | R27 blank |

### 10. Definition, `base_perpupil_amount`, fiscal 2005-2023

- **What was wrong or missing.** The salary figure is one part of what a funded position costs. It is not one statewide amount that the whole entitlement multiplies. The figures themselves were not misread.
- **How we found it.** A later decision on what counts as a base.
- **What settled it.** The base varies by district, so the column is blank by rule.
- **Rounds and evidence.** R27. Passages TN-0203, TN-0114. Rules TN-R06, US-R65. Changes TN-H041, TN-H042, TN-H043, TN-H044, TN-H045, TN-H046, TN-H047, TN-H048 and 6 more.
- **What the change log holds.** A reference to a working file for 14 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2005-2014 | blank | R21 7 values from 34680 to 40447 | R27 blank |
| `base_perpupil_amount` | 2015-2021, 2023 | 7075 | R20 blank → R21 7 values from 40447 to 52294 | R27 blank |
| `base_perpupil_amount` | 2022 | 7075 | R20 50283 | R27 blank |

### 11. Wrong number, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 1995-2023

- **What was wrong or missing.** The booklets print 16.5 and 8.5 only as ratios of grouped options from 2017. In the first readings they stood in years from 1995. The ratio of 8.5 belongs to the most intensive group, so it was also wrong as the primary entry.
- **How we found it.** A check in August 2026 noted that 8.5 was the intensive group. The values changed after a later reading of the yearly booklets, confirmed by a second model.
- **What settled it.** The option table of each year gives 91 for the mildest option and the smallest positive ratio as the minimum.
- **Rounds and evidence.** R02, R20. Passages TN-0016, TN-0043, TN-0049, TN-0070. Rules US-R06, US-R43. Changes TN-H061, TN-H064, TN-H065, TN-H066, TN-H067, TN-H070, TN-H073, TN-H074 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a reference to a working file for 9 changes and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1998 | blank | R02 16.5 | R20 blank |
| `max_weight_value` | 1999-2003 | blank | R02 16.5 → R20 blank | R23 91 |
| `max_weight_value` | 2004-2005, 2011, 2013-2014 | blank | R02 16.5 | R20 91 |
| `max_weight_value` | 2006-2010, 2012 | blank | R02 16.5 → R20 blank | R21 91 |
| `max_weight_value` | 2015-2023 | 16.5 | none | R20 91 |
| `min_weight_value` | 1995-1998 | blank | R02 8.5 | R20 blank |
| `min_weight_value` | 1999-2003 | blank | R02 8.5 → R20 blank | R23 2 |
| `min_weight_value` | 2004-2005, 2011, 2013-2014 | blank | R02 8.5 | R20 2 |
| `min_weight_value` | 2006-2010, 2012 | blank | R02 8.5 → R20 blank | R21 2 |
| `min_weight_value` | 2015-2016 | 8.5 | none | R20 2 |
| `primary_weight_value` | 1995-1998 | blank | R02 8.5 | R20 blank |
| `primary_weight_value` | 1999-2003 | blank | R02 8.5 → R20 blank | R23 91 |
| `primary_weight_value` | 2004-2005, 2011, 2013-2014 | blank | R02 8.5 | R20 91 |
| `primary_weight_value` | 2006-2010, 2012 | blank | R02 8.5 → R20 blank | R21 91 |
| `primary_weight_value` | 2015-2023 | 8.5 | none | R20 91 |

### 12. Missing value, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, fiscal 1999-2010, 2012

- **What was wrong or missing.** The ratios were absent after the older figures had been taken out.
- **How we found it.** Later readings of the yearly booklets.
- **What settled it.** The booklets print the ten options. For 2006 to 2010 and 2012 the schedule is continued between records and marked as inferred.
- **Rounds and evidence.** R21, R23. Passages TN-0024, TN-0164, TN-0170, TN-0172. Rules US-R05, US-R28, US-R53. Changes TN-H068, TN-H069, TN-H077, TN-H078, TN-H086, TN-H089, TN-H097, TN-H098 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 5 changes and a standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2003 | blank | R02 16.5 → R20 blank | R23 91 |
| `max_weight_value` | 2006-2010, 2012 | blank | R02 16.5 → R20 blank | R21 91 |
| `min_weight_value` | 1999-2003 | blank | R02 8.5 → R20 blank | R23 2 |
| `min_weight_value` | 2006-2010, 2012 | blank | R02 8.5 → R20 blank | R21 2 |
| `n_weight_categories` | 1999-2003 | blank | none | R23 10 |
| `n_weight_categories` | 2004-2010, 2012 | blank | none | R21 10 |
| `primary_weight_value` | 1999-2003 | blank | R02 8.5 → R20 blank | R23 91 |
| `primary_weight_value` | 2006-2010, 2012 | blank | R02 8.5 → R20 blank | R21 91 |

### 13. Wrong number, `n_weight_categories`, fiscal 2011, 2013-2020, 2024-2025

- **What was wrong or missing.** The counts did not match the number of options in the tables. The record gives no reason for the earlier fall from 10 to 2 in 2019 and 2020.
- **How we found it.** A later comparison of two readings.
- **What settled it.** Each year's table lists ten options.
- **Rounds and evidence.** R02, R20. Passages TN-0049, TN-0062, TN-0181. Rules US-R05. Changes TN-H079, TN-H082, TN-H083, TN-H084.
- **What the change log holds.** A reference to a working file for 3 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2011, 2013-2014 | blank | none | R20 10 |
| `n_weight_categories` | 2015-2016 | 2 | none | R20 10 |
| `n_weight_categories` | 2017-2018 | 2 | R20 10 | R21 4 |
| `n_weight_categories` | 2019-2020 | 10 | R02 2 → R20 10 | R21 4 |
| `n_weight_categories` | 2024 | 10 | R04 8 | R20 10 |
| `n_weight_categories` | 2025 | 1 | R03 8 | R20 10 |

### 14. Definition, `n_weight_categories`, fiscal 2017-2023

- **What was wrong or missing.** The tables from 2017 print four grouped ratios. A printed entry now counts once.
- **How we found it.** A change of the counting rule applied to the schedules.
- **What settled it.** A single entry that names several options counts once.
- **Rounds and evidence.** R21. Passages TN-0069, TN-0070, TN-0094. Rules US-R28, US-R05. Changes TN-H087, TN-H088.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2017-2018 | 2 | R20 10 | R21 4 |
| `n_weight_categories` | 2019-2020 | 10 | R02 2 → R20 10 | R21 4 |
| `n_weight_categories` | 2021-2023 | 10 | none | R21 4 |

### 15. Wrong unit, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The numbers are pupils per teacher. A larger number means less money, so they are not multipliers. The unit was set to none while some years had no stored ratio.
- **How we found it.** A later check of the unit against the stored ratios.
- **What settled it.** The unit describes the stored minimum and maximum.
- **Rounds and evidence.** R03, R20, R21, R23. Passages TN-0016, TN-0164. Rules US-R04. Changes TN-H108, TN-H109, TN-H110, TN-H111, TN-H112, TN-H113.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 1 change, a reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-1998, 2004-2005, 2011, 2013-2023 | blank | R03 multiplier | R20 na and divisor |
| `weight_unit` | 1999-2003 | blank | R03 multiplier → R20 na | R23 divisor |
| `weight_unit` | 2006-2010, 2012 | blank | R03 multiplier → R20 na | R21 divisor |
| `weight_unit` | 2024-2025 | blank | none | R03 multiplier |

### 16. Missing value, `support_unit_divisor`, fiscal 1999-2023

- **What was wrong or missing.** The reference number of pupils per teacher was absent.
- **How we found it.** A later reading of the yearly tables.
- **What settled it.** The tables print 91 pupils per teacher for the mildest option.
- **Rounds and evidence.** R21, R23. Passages TN-0016, TN-0043, TN-0093. Rules US-R53. Changes TN-H104, TN-H105, TN-H106.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `support_unit_divisor` | 1999-2003 | blank | none | R23 91 |
| `support_unit_divisor` | 2004-2023 | blank | none | R21 91 |

### 17. Definition, `formula_type`, fiscal 2024-2025

- **What was wrong or missing.** Nothing was misread. One step named the new formula Weighted. A rule then merged that class into Formula.
- **How we found it.** A check of each cell and then the merging rule.
- **What settled it.** The classes Weighted and Formula are one class.
- **Rounds and evidence.** R19, R20. Passages TN-0123. Rules US-R01. Changes TN-H055, TN-H056.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2024-2025 | Formula | R19 Weighted | R20 Formula |

### 18. Unsupported value removed, `formula_type`, fiscal 1995-2000

- **What was wrong or missing.** No saved document of 1995 to 1997 showed how the special education part was computed, and none of 1998 to 2000 printed its class. The label for 1996, 1999 and 2000 was put back after documents were read, so it was not wrong for those years.
- **How we found it.** A search for a record of each year.
- **What settled it.** A 1996 report prints caseload ratios and the yearly component pages cover 1999 and 2000.
- **Rounds and evidence.** R21, R23, R24. Passages TN-0003, TN-0017. Rules US-R22, US-R26, TN-R03, TN-R05. Changes TN-H057, TN-H058, TN-H059, TN-H060.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995, 1997-1998 | Formula | none | R21 blank |
| `formula_type` | 1996 | Formula | R21 blank | R24 Formula |
| `formula_type` | 1999-2000 | Formula | R21 blank | R23 Formula |

### 19. New column, `weight_basis`, fiscal 2024-2025

- **What was wrong or missing.** The column that says whether a weight is added to the base did not yet exist.
- **How we found it.** The column was added for all states.
- **What settled it.** The guide says pupils with disabilities qualify for additional weighted funding.
- **Rounds and evidence.** R20. Passages TN-0123. Rules TN-R01. Changes TN-H107.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 2024-2025 | blank | none | R20 additional |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2019-2020 | 10 | R02 2 → R20 10 | R21 4 |
| `n_weight_categories` | 2024 | 10 | R04 8 | R20 10 |
| `formula_type` | 1996 | Formula | R21 blank | R24 Formula |
| `formula_type` | 1999-2000 | Formula | R21 blank | R23 Formula |
| `formula_type` | 2024-2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

24 of the 113 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 24. `value_history.csv` lists them.

## Still open

- The schedule for 2006 to 2010, 2012 and 2022 is continued between records and marked as inferred.
- No formula type is stored for 1995, 1997 and 1998.
- Two labels of schedule entries for 2011 are known to be wrong. One reads Academic exit exam where the law says Technical exit exam. The other reads Elementary guidance where it says Secondary guidance.
- Option 9 is printed with 0. It counts among the ten options but not in the minimum.

## Errors and open questions listed after the release

- `schedule_entries`, TN-MATERIALS, label of the entry 11.25, fiscal 2011. In the release: Academic exit exam. In the law: Technical exit exam.
- `schedule_entries`, TN-S1, label of the entry 350, fiscal 2011. In the release: Elementary guidance. In the law: Secondary guidance.
