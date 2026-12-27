# Florida: how the values were settled

Florida paid for special education through program cost factors in its school finance formula. It used 18 disability factors through 1997 and five support levels from 1998. From 2001 the three lower levels moved into basic programs and a separate Guaranteed Allocation paid for them beside the factors for the two highest levels. Our first reading often carried one year's factor or base across many years and put severe factors in the slots for mild students. Later rounds put each year's figures in place, and the type ended as Hybrid from 2001.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `FL-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The Florida Education Finance Program weighted each student by a program cost factor. Exceptional student programs and mainstream programs had 18 factors by disability and placement. | `formula_type` Formula; `max_weight_value` 3 values from 16.168 to 17.069; `min_weight_value` 3 values from 1.675 to 1.966; `n_weight_categories` 18; `primary_weight_value` 3 values from 2.766 to 2.777; `base_perpupil_amount` 3 values from 2558.17 to 2912.14; `weight_unit` multiplier; `weight_basis` total | FL-0001, FL-0003, FL-0004, FL-0005, FL-0010, FL-0013 | FL-R02, FL-R03 |
| 1998-2000 | A matrix of five support levels replaced the disability programs. Each level had a cost factor on the base student allocation. | `formula_type` Formula; `max_weight_value` 6.86; `min_weight_value` 1.341; `n_weight_categories` 5; `primary_weight_value` 1.341; `base_perpupil_amount` 3 values from 3034.96 to 3227.74; `weight_unit` multiplier; `weight_basis` total | FL-0014, FL-0016, FL-0019 | FL-R02 |
| 2001 | Students at Support Levels I to III moved into the basic programs. A fixed Guaranteed Allocation for exceptional students was added. Levels IV and V kept their own cost factors. | `formula_type` Hybrid; `max_weight_value` 5.591; `min_weight_value` 1; `n_weight_categories` 5; `primary_weight_value` 1; `base_perpupil_amount` 3416.73; `weight_unit` multiplier; `weight_basis` total | FL-0022, FL-0025, FL-0026, FL-0027 | FL-R01, FL-R02 |
| 2002-2023 | The same two channels continued. Each district's Guaranteed Allocation came from legislative work papers or from the prior allocation with a capped workload adjustment. Factors for Levels IV and V were set each year. | `formula_type` Hybrid; `max_weight_value` 19 values from 4.854 to 5.642; `min_weight_value` 1 and 0.999; `n_weight_categories` 5; `primary_weight_value` 1; `base_perpupil_amount` 22 values from 3298.48 to 4587.4; `weight_unit` multiplier; `weight_basis` total | FL-0029, FL-0030, FL-0032, FL-0055, FL-0082, FL-0129, FL-0132 | FL-R01, FL-R02 |
| 2024-2025 | The Guaranteed Allocation became a factor for each eligible exceptional student. Levels IV and V kept their cost factors. | `formula_type` Hybrid; `max_weight_value` 5.707 and 5.992; `min_weight_value` 0.988 and 0.978; `n_weight_categories` 5; `primary_weight_value` 1; `sped_perpupil_amount` 1951.26 and 2056.31; `base_perpupil_amount` 5139.73 and 5330.98; `weight_unit` multiplier; `weight_basis` total | FL-0138, FL-0139, FL-0141, FL-0142, FL-0145, FL-0149, FL-0150, FL-0182, FL-0183 | FL-R01, FL-R02 |

## What changed and why

### 1. Wrong year, `min_weight_value`, `primary_weight_value`, `max_weight_value`, fiscal 2025

- **What was wrong or missing.** The stored figures did not match the final 2025 calculation. The Level IV figure matches the one printed for 2024.
- **How we found it.** An outside check of sampled quotes led to a reading of the department calculation.
- **What settled it.** The 2024-25 final calculation prints 3.697 for Level IV and 5.992 for Level V.
- **Rounds and evidence.** R04. Passages FL-0139, FL-0147. Changes FL-H048, FL-H075, FL-H097.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 5.707 | none | R04 5.992 |
| `min_weight_value` | 2025 | 3.706 | R04 3.697 → R09 1 | R20 0.978 |
| `primary_weight_value` | 2025 | 3.706 | R04 3.697 | R20 1 |

### 2. Wrong column, `min_weight_value`, fiscal 2000-2014, 2025

- **What was wrong or missing.** A severe support level factor stood in the minimum slot. Students without a matrix carry no extra factor and are funded as basic students.
- **How we found it.** A review of what one more mild student brings a district.
- **What settled it.** The 2000 law moved Support Levels I to III into the basic programs from 2001. This round also changed the 2000 figure. A later round replaced the 2000 figure with 1.341.
- **Rounds and evidence.** R09. Passages FL-0025. Rules FL-R02. Changes FL-H076, FL-H078.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2000 | 3.558 | R09 1 | R20 1.341 |
| `min_weight_value` | 2001-2014 | 3.558 | none | R09 1 |
| `min_weight_value` | 2025 | 3.706 | R04 3.697 → R09 1 | R20 0.978 |

### 3. Wrong number, `min_weight_value`, `primary_weight_value`, `max_weight_value`, fiscal 2021-2024

- **What was wrong or missing.** The stored figures were the 2022 support level factors minus one. They stood in all four years.
- **How we found it.** The same July 2026 review.
- **What settled it.** The review took 3.648 for Level IV and 5.340 for Level V and used them for all four years. These are the 2022 figures. A later round set the highest figure year by year at 5.462, 5.340, 5.401 and 5.707.
- **Rounds and evidence.** R09. Changes FL-H049, FL-H077, FL-H098.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2021, 2023-2024 | 4.34 | R09 5.34 | R20 3 values from 5.401 to 5.707 |
| `max_weight_value` | 2022 | 4.34 | none | R09 5.34 |
| `min_weight_value` | 2021-2022 | 2.648 | none | R09 1 |
| `min_weight_value` | 2023-2024 | 2.648 | R09 1 | R20 0.999 and 0.988 |
| `primary_weight_value` | 2021-2024 | 2.648 | R09 3.648 | R20 1 |

### 4. Unsupported value removed, `sped_perpupil_amount`, fiscal 1998-2025

- **What was wrong or missing.** The entries were our computed amounts or central estimates of what one more student brought, and not amounts printed as special education amounts. The note for 1999 and 2000 says no source settled them.
- **How we found it.** A rule on values without a document and a later review.
- **What settled it.** The column keeps the printed Guaranteed Allocation factor only.
- **Rounds and evidence.** R09, R20. Passages FL-0141, FL-0149. Changes FL-H114, FL-H115, FL-H116, FL-H117, FL-H118, FL-H119, FL-H120, FL-H121 and 6 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a reference to a working file for 4 changes and nothing for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 1998-2023 | blank | R09 6 values from 0 to 2200 | R20 blank |
| `sped_perpupil_amount` | 2024-2025 | blank | none | R09 1951.26 and 2056.31 |

### 5. Definition, `primary_weight_value`, fiscal 2001-2014, 2021-2025

- **What was wrong or missing.** The stored figure was the Support Level IV factor. The primary weight is now the factor at which a mild student is funded.
- **How we found it.** We applied one rule on which entry is primary.
- **What settled it.** Exceptional students without a matrix are funded at the basic level of their grade. The basic entry for grades 4 to 8 is the reference.
- **Rounds and evidence.** R20. Passages FL-0022, FL-0082, FL-0183. Rules FL-R02, US-R43. Changes FL-H104, FL-H105, FL-H106, FL-H107, FL-H108, FL-H109, FL-H110.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 2001-2014 | 3.558 | none | R20 1 |
| `primary_weight_value` | 2021-2024 | 2.648 | R09 3.648 | R20 1 |
| `primary_weight_value` | 2025 | 3.706 | R04 3.697 | R20 1 |

### 6. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 1998-2000

- **What was wrong or missing.** Before 2001 mild students had their own support level. The basic factor of 1.0 and the severe factor did not describe it.
- **How we found it.** Not recorded
- **What settled it.** The 1997-98 act and the later legislative reviews print 1.341 for Support Level 1.
- **Rounds and evidence.** R20. Passages FL-0014, FL-0019. Rules FL-R02. Changes FL-H082, FL-H083, FL-H102, FL-H103.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 1998-1999 | 1 | none | R20 1.341 |
| `min_weight_value` | 2000 | 3.558 | R09 1 | R20 1.341 |
| `primary_weight_value` | 1998-2000 | 3.558 | none | R20 1.341 |

### 7. Wrong number, `min_weight_value`, `primary_weight_value`, `max_weight_value`, fiscal 1995-1996

- **What was wrong or missing.** The stored figures did not come from the cost factor table of these years. An interim reading took the full-time learning disability factor and missed the mainstream programs.
- **How we found it.** We read an official table of the legislative office and then applied the entry rules.
- **What settled it.** The least intensive learning disability placement is part time. The smallest special education factor is Vocational Mainstream.
- **Rounds and evidence.** R20, R21. Passages FL-0003, FL-0004, FL-0005. Rules FL-R02, US-R06, US-R43. Changes FL-H050, FL-H051, FL-H079, FL-H080, FL-H087, FL-H088, FL-H099, FL-H100 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1996 | 5.526 | none | R20 16.168 and 16.687 |
| `min_weight_value` | 1995-1996 | 1 | R20 1.939 and 1.92 | R21 1.675 and 1.86 |
| `primary_weight_value` | 1995-1996 | 1 | R20 1.939 and 1.92 | R21 2.766 and 2.769 |

### 8. Wrong year, `max_weight_value`, fiscal 1998-2013, 2015-2017, 2019-2021, 2023-2024

- **What was wrong or missing.** The factor of one year had been carried across other years.
- **How we found it.** Two readers read the Level V factor year by year.
- **What settled it.** The acts and department calculations print a Level V factor for each year.
- **Rounds and evidence.** R20. Passages FL-0016, FL-0027. Changes FL-H053, FL-H054, FL-H055, FL-H056, FL-H057, FL-H058, FL-H059, FL-H060 and 13 more.
- **What the change log holds.** A reason in words or a quotation for 10 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1998-2013, 2015-2017, 2019-2020 | 5.089 and 5.526 | none | R20 15 values from 4.854 to 6.86 |
| `max_weight_value` | 2021, 2023-2024 | 4.34 | R09 5.34 | R20 3 values from 5.401 to 5.707 |

### 9. Wrong number, `min_weight_value`, fiscal 2023-2025

- **What was wrong or missing.** The entries for basic students with exceptional services include grades 9 to 12, whose factor fell below one.
- **How we found it.** Not recorded
- **What settled it.** The department calculations print the grades 9 to 12 factor as the smallest entry.
- **Rounds and evidence.** R20. Passages FL-0132, FL-0138, FL-0146. Rules FL-R02, US-R05. Changes FL-H084, FL-H085, FL-H086.
- **What the change log holds.** A reference to a working file for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2023-2024 | 2.648 | R09 1 | R20 0.999 and 0.988 |
| `min_weight_value` | 2025 | 3.706 | R04 3.697 → R09 1 | R20 0.978 |

### 10. Definition, `n_weight_categories`, fiscal 1995-1996, 2000-2025

- **What was wrong or missing.** From 2001 a count of 2 covered only Levels IV and V. The three basic entries with exceptional services also count. An interim reading had cut the 2015 to 2020 counts from 5 to 2. The 2000 count of 2 missed three of the five support levels of that year. The 1995-1996 counts were blank.
- **How we found it.** We applied one counting rule.
- **What settled it.** Programs 111 to 113 are separate printed entries for exceptional students.
- **Rounds and evidence.** R20, R21. Passages FL-0022, FL-0082. Rules FL-R02, US-R05, US-R28. Changes FL-H090, FL-H091, FL-H092, FL-H093, FL-H094, FL-H095.
- **What the change log holds.** A reason in words or a quotation for 4 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996 | blank | none | R21 18 |
| `n_weight_categories` | 2000 | 2 | none | R20 5 |
| `n_weight_categories` | 2001-2014, 2021-2025 | 2 | none | R21 5 |
| `n_weight_categories` | 2015-2020 | 5 | R20 2 | R21 5 |

### 11. Missing value, `allocation_mechanism`, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, `weight_unit`, fiscal 1997

- **What was wrong or missing.** The first figures had no document and were removed. The act prints the table only as page images.
- **How we found it.** We searched for a record and then transcribed the image pages.
- **What settled it.** The 1996-97 appropriations act prints the factors. A rule accepts the transcription as the record.
- **Rounds and evidence.** R20, R24. Passages FL-0010, FL-0011, FL-0012. Rules FL-R03. Changes FL-H010, FL-H052, FL-H081, FL-H101, FL-H131, FL-H074, FL-H089, FL-H096 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 4 changes and a standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 1997 | Weighted (disability-specific FEFP cost factors) | R21 Pupil weights on identified special-education pupils | R24 Multiple weights: 18 special-education entries on identified pupils; overlays: other special-education programs |
| `max_weight_value` | 1997 | 5.526 | R20 blank | R24 17.069 |
| `min_weight_value` | 1997 | 1 | R20 blank | R24 1.966 |
| `n_weight_categories` | 1997 | blank | none | R24 18 |
| `primary_weight_value` | 1997 | 1 | R20 blank | R24 2.777 |
| `weight_basis` | 1997 | blank | none | R24 total |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R24 multiplier |

### 12. Wrong year, `base_perpupil_amount`, fiscal 1996-2000

- **What was wrong or missing.** The years 1996 to 1998 each held the figure of the following year.
- **How we found it.** Not recorded
- **What settled it.** The base student allocation printed for each year.
- **Rounds and evidence.** R20. Passages FL-0006, FL-0008, FL-0017, FL-0021. Changes FL-H015, FL-H016, FL-H017, FL-H018, FL-H019.
- **What the change log holds.** A reference to a working file for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1996-1998 | 3 values from 2912.14 to 3223.06 | none | R20 3 values from 2854.26 to 3034.96 |
| `base_perpupil_amount` | 1999-2000 | blank | none | R20 3223.06 and 3227.74 |

### 13. Wrong year, `base_perpupil_amount`, fiscal 2015-2025

- **What was wrong or missing.** The rounded 2025 figure had been carried back over ten earlier years.
- **How we found it.** A check of the quotes against the department calculations.
- **What settled it.** The final calculation of each year prints its base student allocation.
- **Rounds and evidence.** R18, R20, R21. Passages FL-0092, FL-0123, FL-0145. Rules US-R08. Changes FL-H011, FL-H012, FL-H013, FL-H014, FL-H020, FL-H021, FL-H022, FL-H023 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2015-2020 | 5331 | none | R20 6 values from 4031.77 to 4279.49 |
| `base_perpupil_amount` | 2021-2024 | 5331 | none | R18 4 values from 4319.49 to 5139.73 |
| `base_perpupil_amount` | 2025 | 5331 | none | R21 5330.98 |

### 14. Missing value, `base_perpupil_amount`, fiscal 1995, 2001-2014

- **What was wrong or missing.** These years had no stored base.
- **How we found it.** A search for documents.
- **What settled it.** The printed base student allocation of each year.
- **Rounds and evidence.** R21. Passages FL-0002, FL-0023. Rules US-R08, US-R10. Changes FL-H026, FL-H027, FL-H028, FL-H029, FL-H030, FL-H031, FL-H032, FL-H033 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 15 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995, 2001-2014 | blank | none | R21 15 values from 2558.17 to 4079.74 |

### 15. Label, `formula_type`, fiscal 1995-2000, 2002-2014

- **What was wrong or missing.** The older label was replaced by the common type names.
- **How we found it.** We applied the same type rules to all states.
- **What settled it.** Weights inside a school finance formula are typed as formula.
- **Rounds and evidence.** R20. Rules US-R02. Changes FL-H044, FL-H045.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2000 | Weighted | none | R20 Formula |
| `formula_type` | 2002-2014 | Weighted | R20 Formula | R21 Hybrid |

### 16. Label, `formula_type`, `allocation_mechanism`, fiscal 2001-2025

- **What was wrong or missing.** The type did not show the second main channel. The Guaranteed Allocation paid exceptional students beside the weights in every year from 2001. We recorded the 2002-2023 changes as corrections of errors.
- **How we found it.** We read the final calculations and compared the years.
- **What settled it.** Two main channels of different kinds make the type Hybrid.
- **Rounds and evidence.** R19, R20, R21. Passages FL-0025, FL-0032, FL-0055. Rules FL-R01, US-R34. Changes FL-H001, FL-H002, FL-H042, FL-H043, FL-H046, FL-H047.
- **What the change log holds.** A reason in words or a quotation for 4 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `allocation_mechanism` | 2015-2023 | Multiple weights and Multiple weights (matrix-based) | R20 Support-levelIV/V weighted identified-pupil funding plus separate ESE guaranteed dollars from prior district allocations and current identified-FTE workload adjustments. | R21 Multiple weights: 5 special-education entries on identified pupils; Fixed district amounts (listing, appropriation or prior-year amount); overlays: other special-education programs |
| `formula_type` | 2001, 2024-2025 | Weighted and Formula | none | R19 Hybrid |
| `formula_type` | 2002-2014 | Weighted | R20 Formula | R21 Hybrid |
| `formula_type` | 2015-2023 | Formula | none | R20 Hybrid |

### 17. New column, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** An automated search did not find the record for the basis. The earlier value was restored.
- **How we found it.** Not recorded
- **What settled it.** The change row restores the earlier value and says the record was not yet located. Our reading is that the factors are total program cost factors.
- **Rounds and evidence.** R03, R20. Passages FL-0056. Changes FL-H128, FL-H130.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1995-1996, 1998-2025 | blank | none | R20 total |
| `weight_unit` | 1995-1996, 1998-2025 | blank | none | R03 multiplier |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R24 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2015-2020 | 5 | R20 2 | R21 5 |
| `weight_unit` | 1997 | blank | R03 multiplier → R20 na | R24 multiplier |

## Other changes

7 of the 132 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 7. `value_history.csv` lists them.

## Still open

- The 1997 factors rest on a transcription of page images.
- A known fault remains. The Florida School for the Deaf and the Blind is stored for 1997 only, although other acts print it.
- Several weight entries for 2002-2012 and 2024-2025 follow a convention or a document tied to the year indirectly.
- The limit on funded students is documented from 2008 and presumed for 2002-2007.
