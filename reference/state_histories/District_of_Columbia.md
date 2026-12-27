# District of Columbia: how the values were settled

The District of Columbia has paid through a uniform formula per student that adds weights to a foundation amount for special education. We have a formula for 1997 and for 1999 to 2025 and no record of one for 1995, 1996 and 1998. Our first reading carried one recent base over earlier years and put residential, severe or later weights in the mild columns. A July 2026 review corrected both, and later rounds replaced several base figures with printed ones and changed which add-ons count. The reading ended with a mild weight of 0.97, a base of 14,668 dollars and a maximum weight of 3.49 in 2025.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `DC-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | Our reading found no formula for special education. The release holds the agency appropriation as the description and no other value. | `weight_unit` na |  |  |
| 1997 | A council resolution set a uniform formula per student with four added weights for special education on a base of 4,437 dollars. We treat it as funded from the appropriation and a committee report. | `formula_type` Formula; `max_weight_value` 2.55; `min_weight_value` 0.22; `n_weight_categories` 4; `primary_weight_value` 0.22; `base_perpupil_amount` 4437; `weight_unit` multiplier; `weight_basis` additional | DC-0001, DC-0002, DC-0003, DC-0207 | DC-R04 |
| 1998 | The record shows budget lines for special education and transportation and no formula. | `weight_unit` na | DC-0004, DC-0005 |  |
| 1999-2002 | The uniform formula per student added weights to a foundation amount for each special education level. In 1999 it paid the charter schools, and no method is established for the public schools. A level of intensive residential care in charter schools was added in 2001. | `formula_type` Formula; `max_weight_value` 1.73 and 9.4; `min_weight_value` 0.22; `n_weight_categories` 4 and 5; `primary_weight_value` 0.22; `base_perpupil_amount` 3 values from 5500 to 5907, blank in other years; `weight_unit` multiplier; `weight_basis` additional | DC-0007, DC-0008, DC-0013, DC-0208, DC-0209 | DC-R05, DC-R01 |
| 2003-2011 | The formula added weights for four day levels and for residential levels. | `formula_type` Formula; `max_weight_value` 9.4 and 2.941; `min_weight_value` 0.374; `n_weight_categories` 9 and 8; `primary_weight_value` 3 values from 0.52 to 0.55; `base_perpupil_amount` 7 values from 6419 to 8770; `weight_unit` multiplier; `weight_basis` additional | DC-0017, DC-0030, DC-0041, DC-0052, DC-0060 | DC-R01, DC-R02 |
| 2012-2025 | The formula added level weights and residential weights, and also small supplements for every eligible student for capacity, compliance or attorney fees. | `formula_type` Formula; `max_weight_value` 3.1 and 3.49; `min_weight_value` 4 values from 0.069 to 0.374; `n_weight_categories` 10 and 9; `primary_weight_value` 0.58 and 0.97; `base_perpupil_amount` 13 values from 8945 to 14668; `weight_unit` multiplier; `weight_basis` additional | DC-0065, DC-0072, DC-0083, DC-0091, DC-0227, DC-0233 | DC-R01, DC-R03 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1999-2024

- **What was wrong or missing.** One recent base had been carried back over the earlier years. The record says one flat base stood where the law gives a different amount each year.
- **How we found it.** A July 2026 review of the pay for one more child with a mild disability.
- **What settled it.** The budget support acts that set the foundation level year by year.
- **Rounds and evidence.** R09. Passages DC-0006, DC-0010, DC-0045. Changes DC-H018, DC-H019, DC-H020, DC-H021, DC-H022, DC-H023, DC-H024, DC-H025 and 5 more.
- **What the change log holds.** Nothing for 13 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1999, 2008-2009, 2014-2016, 2018-2019 | 14668 | none | R09 7 values from 5500 to 10658 |
| `base_perpupil_amount` | 2000 | 14668 | R09 5500 | R20 blank |
| `base_perpupil_amount` | 2001-2007, 2010-2013, 2017, 2020-2024 | 14668 | R09 10 values from 5500 to 12561 | R20 16 values from 5728 to 13046 |

### 2. Wrong number, `max_weight_value`, `min_weight_value`, `primary_weight_value`, fiscal 1999-2024

- **What was wrong or missing.** The mild weight columns held a residential add-on in some years, a later weight dated too early in others and the most severe level in others. The minimum took the same figures. The new maximum was replaced again later.
- **How we found it.** The same July 2026 review.
- **What settled it.** The enacted budget support acts, which print the weight of each level.
- **Rounds and evidence.** R09. Passages DC-0007, DC-0019, DC-0040, DC-0091. Changes DC-H058, DC-H066, DC-H067, DC-H068, DC-H069, DC-H070, DC-H071, DC-H103 and 5 more.
- **What the change log holds.** Nothing for 13 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2006 | 2.941 | R09 3.49 | R20 1.73 and 9.4 |
| `min_weight_value` | 1999-2002 | 0.374 | none | R09 0.22 |
| `min_weight_value` | 2003-2004, 2006-2015, 2017-2020 | 3 values from 0.374 to 3.49 | R09 5 values from 0.52 to 0.97 | R21 4 values from 0.069 to 0.374 |
| `min_weight_value` | 2005, 2016, 2021-2024 | 0.374 and 3.49 | R09 0.55 and 0.97 → R20 3 values from 0.063 to 0.368 | R21 3 values from 0.069 to 0.374 |
| `primary_weight_value` | 1999-2024 | 3 values from 0.374 to 3.49 | none | R09 6 values from 0.22 to 0.97 |

### 3. Wrong number, `base_perpupil_amount`, fiscal 2001-2007, 2010-2013, 2017, 2020-2024

- **What was wrong or missing.** The stored figures were not the ones the records print for those years. Three years changed only from a rounded figure to the printed cents. The change record gives a new source for each year and does not call the old figures errors.
- **How we found it.** Two separate readings of the saved records, with a ruling where they differed.
- **What settled it.** The act or payment record for each year. For 2011 a later act of April 2011 replaced 8,945 with 8,770, and the last act of the year governs.
- **Rounds and evidence.** R20. Passages DC-0014, DC-0015, DC-0022, DC-0033, DC-0038, DC-0063. Changes DC-H032, DC-H033, DC-H034, DC-H035, DC-H036, DC-H037, DC-H038, DC-H039 and 9 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes, a standard note on how the value was checked for 8 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2001-2007, 2010-2013, 2017, 2020-2024 | 14668 | R09 10 values from 5500 to 12561 | R20 16 values from 5728 to 13046 |

### 4. Unsupported value removed, `base_perpupil_amount`, fiscal 2000

- **What was wrong or missing.** Not shown wrong. No saved record prints the foundation level for that year.
- **How we found it.** A rule that removes a figure no record keyed to the year prints.
- **What settled it.** The 1998 law gives 5,500 for 1999 and later years but lets it be revised.
- **Rounds and evidence.** R20. Passages DC-0006. Changes DC-H031.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2000 | 14668 | R09 5500 | R20 blank |

### 5. Wrong number, `max_weight_value`, fiscal 1999-2014

- **What was wrong or missing.** The stored maximum was not the largest weight the law of each year prints. The change record does not call it an error.
- **How we found it.** A later reading of the schedules of each year.
- **What settled it.** The printed schedule of each year, including the residential level of intensive care in a charter school from 2001 to 2010.
- **Rounds and evidence.** R20. Passages DC-0008, DC-0013, DC-0061, DC-0066. Rules DC-R01, DC-R03. Changes DC-H059, DC-H060, DC-H061, DC-H062, DC-H063, DC-H064.
- **What the change log holds.** A reference to a working file for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2006 | 2.941 | R09 3.49 | R20 1.73 and 9.4 |
| `max_weight_value` | 2007-2014 | 3.49 | none | R20 3 values from 2.941 to 9.4 |

### 6. Wrong number, `min_weight_value`, `n_weight_categories`, fiscal 2003, 2005, 2010, 2013, 2016, 2021-2025

- **What was wrong or missing.** The counts and minimums left out add-ons printed after the main table. The record files several of them as value errors.
- **How we found it.** A later listing of every special education entry in the printed schedules.
- **What settled it.** The schedule of each year read in full.
- **Rounds and evidence.** R20. Passages DC-0017, DC-0030. Rules US-R05, US-R06. Changes DC-H072, DC-H073, DC-H074, DC-H088, DC-H089, DC-H090, DC-H091, DC-H092 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 8 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2005, 2016, 2021-2024 | 0.374 and 3.49 | R09 0.55 and 0.97 → R20 3 values from 0.063 to 0.368 | R21 3 values from 0.069 to 0.374 |
| `min_weight_value` | 2025 | 0.97 | R20 0.063 | R21 0.089 |
| `n_weight_categories` | 2003, 2010 | 4 | none | R20 9 |
| `n_weight_categories` | 2005, 2013, 2021-2025 | 4 and 1 | R20 3 values from 8 to 15 | R21 9 and 10 |

### 7. Definition, `min_weight_value`, `n_weight_categories`, fiscal 2001-2025

- **What was wrong or missing.** Nothing was misread. The rule on which add-ons belong to the pupil schedule changed. Residential weights of the public and charter schools count and summer weights do not.
- **How we found it.** An audit read the text of the laws and replaced an earlier ruling that had left residential weights out.
- **What settled it.** The laws name a public or charter school of the District as the provider of room and board.
- **Rounds and evidence.** R21. Passages DC-0018, DC-0072, DC-0082, DC-0090, DC-0121. Rules DC-R01, US-R45, US-R05, US-R06, US-R50. Changes DC-H075, DC-H076, DC-H077, DC-H078, DC-H079, DC-H080, DC-H081, DC-H082 and 10 more.
- **What the change log holds.** A reason in words or a quotation for 18 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2003-2004, 2006-2015, 2017-2020 | 3 values from 0.374 to 3.49 | R09 5 values from 0.52 to 0.97 | R21 4 values from 0.069 to 0.374 |
| `min_weight_value` | 2005, 2016, 2021-2024 | 0.374 and 3.49 | R09 0.55 and 0.97 → R20 3 values from 0.063 to 0.368 | R21 3 values from 0.069 to 0.374 |
| `min_weight_value` | 2025 | 0.97 | R20 0.063 | R21 0.089 |
| `n_weight_categories` | 2001-2002, 2004, 2006-2009, 2011-2012, 2014 | 4 | none | R21 4 values from 5 to 10 |
| `n_weight_categories` | 2005, 2013, 2021-2025 | 4 and 1 | R20 3 values from 8 to 15 | R21 9 and 10 |
| `n_weight_categories` | 2015-2020 | 0 | R02 4 | R21 10 |

### 8. Definition, `sped_perpupil_amount`, fiscal 2005, 2025

- **What was wrong or missing.** The printed 14228 had replaced an unprinted product. Both amounts were later taken out because this column does not apply to a weighted year. The record files the removal as a value error. The printed supplements themselves were not shown wrong.
- **How we found it.** A sweep of which columns apply in each year.
- **What settled it.** The change rows cite general rules and give no reason in words. Our reading is that a dollar figure for one level of a weighted schedule is not stored as a flat special education amount.
- **Rounds and evidence.** R20, R21. Passages DC-0029, DC-0172. Rules US-R23, US-R09. Changes DC-H110, DC-H111, DC-H112, DC-H113.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2005 | blank | R20 3796.98 | R21 blank |
| `sped_perpupil_amount` | 2025 | 14227.96 | R20 14228 | R21 blank |

### 9. Missing value, `base_perpupil_amount`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `primary_weight_value`, `weight_basis`, `weight_unit`, fiscal 1997

- **What was wrong or missing.** The 1997 formula was absent from the values.
- **How we found it.** A further reading of saved records for cells without a record.
- **What settled it.** A council resolution of 1996, found in a court filing, together with the federal appropriation and a committee report.
- **Rounds and evidence.** R23. Passages DC-0001, DC-0002, DC-0003, DC-0207. Rules DC-R04, US-R08, US-R10. Changes DC-H049, DC-H065, DC-H085, DC-H102, DC-H109, DC-H115, DC-H119.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1997 | blank | none | R23 4437 |
| `max_weight_value` | 1997 | blank | none | R23 2.55 |
| `min_weight_value` | 1997 | blank | none | R23 0.22 |
| `n_weight_categories` | 1997 | 0 | R02 blank | R23 4 |
| `primary_weight_value` | 1997 | blank | none | R23 0.22 |
| `weight_basis` | 1997 | blank | none | R23 additional |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R23 multiplier |

### 10. Unsupported value removed, `formula_type`, fiscal 1995-1996, 1998

- **What was wrong or missing.** The later step did not find a saved record that supports any label for these years.
- **How we found it.** A search of the saved records.
- **What settled it.** No record was recovered, so the label stays blank.
- **Rounds and evidence.** R19, R20. Changes DC-H050, DC-H051, DC-H053.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996, 1998 | Line-item budget and Formula (interim) | R19 No separate SPED allocation | R20 blank |

### 11. Label, `formula_type`, fiscal 1997, 1999-2025

- **What was wrong or missing.** The wording of the label varied between years. One name for the formula is now used.
- **How we found it.** A check of each cell and then a convention on channels.
- **What settled it.** A single formula per pupil with multiplier weights takes the label Formula.
- **Rounds and evidence.** R19, R20. Passages DC-0001, DC-0007. Rules US-R02. Changes DC-H052, DC-H054, DC-H055.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1997, 2000-2014 | Formula (interim) and Weighted | none | R20 Formula |
| `formula_type` | 1999 | Weighted | R20 Formula → R21 Hybrid | R25 Formula |
| `formula_type` | 2015-2025 | Formula | R19 Weighted | R20 Formula |

### 12. Definition, `formula_type`, fiscal 1999

- **What was wrong or missing.** A round read the year as part formula and part fixed amount, because a federal report put a fixed special education sum of 41.0 million on the public schools. A later ruling did not accept that sum or any method for the public schools. The record files both steps as value errors.
- **How we found it.** A review of the funded programs of the year.
- **What settled it.** The charter formula is the only classed main program, so it sets the label.
- **Rounds and evidence.** R21, R25. Passages DC-0007, DC-0009. Rules DC-R05, US-R26, US-R34. Changes DC-H056, DC-H057.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999 | Weighted | R20 Formula → R21 Hybrid | R25 Formula |

### 13. Not recorded, `n_weight_categories`, fiscal 1995-1998, 2015-2020

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes DC-H086, DC-H087.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996, 1998 | 0 | none | R02 blank |
| `n_weight_categories` | 1997 | 0 | R02 blank | R23 4 |
| `n_weight_categories` | 2015-2020 | 0 | R02 4 | R21 10 |

### 14. Label, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit for 1997 and 1998 said multiplier while no weight was stored.
- **How we found it.** A check of the unit against the stored weights.
- **What settled it.** The unit describes the stored weights. The basis was restored to its earlier value after an automated search alone could not remove it.
- **Rounds and evidence.** R03, R20. Changes DC-H114, DC-H116, DC-H117, DC-H118.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1999-2025 | blank | none | R20 additional |
| `weight_unit` | 1995-1996, 1999-2025 | blank | none | R03 na and multiplier |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R23 multiplier |
| `weight_unit` | 1998 | blank | R03 multiplier | R20 na |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2003-2004, 2006 | 0.374 | R09 0.55 | R21 0.374 |
| `min_weight_value` | 2005 | 0.374 | R09 0.55 → R20 0.17 | R21 0.374 |
| `formula_type` | 1999 | Weighted | R20 Formula → R21 Hybrid | R25 Formula |
| `formula_type` | 2015-2025 | Formula | R19 Weighted | R20 Formula |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R23 multiplier |

## Other changes

17 of the 119 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 17. `value_history.csv` lists them.

## Still open

- No formula value has a record for 1995, 1996 and 1998.
- The 2000 to 2002 weights are continued from the 1998 law by convention, and the base for 2000 is blank.
- No method is established for how the public schools received special education money in 1999.
- The reading for 1997 joins three records and is tagged as inferred. No saved record prints the enrollment or an adjusted base.
- The text copy of the 2012 law shows a damaged digit in the compliance weight, and the value was read with the printed dollar amount.
- The release lists no known errors for this state.
