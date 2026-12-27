# Indiana: how the values were settled

Indiana paid school corporations a dollar amount for each counted pupil, higher for severe disabilities and lower for mild and moderate disabilities and communication disorders. Our first reading had amounts in some years, carried one severe figure across many years and held stale 2025 values. Later rounds replaced these with statutory and state amounts, emptied the base column and counted only printed entries. A rule then tied calendar year amounts to fiscal years. The reading ended with amounts for 1996 to 2025 and none for 1995.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `IN-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The record holds budget appropriations for special education. No pupil formula is coded for the year. | `weight_unit` na | IN-0001, IN-0002 | IN-R03 |
| 1996-1999 | The state grant paid a dollar amount for each counted pupil in three groups. These were severe disabilities, mild and moderate disabilities and communication disorders. The law printed the amounts by calendar year. | `formula_type` Categorical; `max_weight_value` 4 values from 6000 to 7285; `min_weight_value` 4 values from 410 to 469; `n_weight_categories` 3; `sped_perpupil_amount` 4 values from 1850 to 1977; `weight_unit` dollar_tier | IN-0005, IN-0006, IN-0007, IN-0023, IN-0027 | IN-R01, IN-R02 |
| 2000-2009 | The same three amounts per pupil continued, printed by calendar year through 2003 and again for 2008 and 2009. We key calendar year N to fiscal year N. | `formula_type` Categorical; `max_weight_value` 6 values from 7561 to 8350; `min_weight_value` 5 values from 486 to 533; `n_weight_categories` 3; `sped_perpupil_amount` 6 values from 2052 to 2265; `weight_unit` dollar_tier | IN-0029, IN-0036, IN-0048, IN-0054, IN-0059 | IN-R01, IN-R02 |
| 2010-2015 | The amounts were held at the 2009 level. | `formula_type` Categorical; `max_weight_value` 8350; `min_weight_value` 533; `n_weight_categories` 3; `sped_perpupil_amount` 2265; `weight_unit` dollar_tier | IN-0062, IN-0063, IN-0128, IN-0069, IN-0070, IN-0071 | IN-R01 |
| 2016-2023 | The state kept three amounts per pupil and raised the severe and mild amounts in steps. The communication amount fell to 500 dollars. | `formula_type` Categorical; `max_weight_value` 5 values from 8800 to 10575; `min_weight_value` 500; `n_weight_categories` 3; `sped_perpupil_amount` 3 values from 2300 to 2657; `weight_unit` dollar_tier | IN-0081, IN-0084, IN-0087, IN-0090 | IN-R02, US-R45 |
| 2024-2025 | A 2023 law split the severe and the mild and moderate groups into two levels each, which gave five entries with the communication group. | `formula_type` Categorical; `max_weight_value` 11104 and 11659; `min_weight_value` 525 and 551; `n_weight_categories` 5; `sped_perpupil_amount` 2790 and 2930; `weight_unit` dollar_tier | IN-0095, IN-0096, IN-0099, IN-0100, IN-0121 | IN-R02 |

## What changed and why

### 1. Missing value, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2015-2024

- **What was wrong or missing.** The three dollar amounts were not stored for these years.
- **How we found it.** A first cleaning pass filled 2015 to 2023. A September research pass filled 2024 from the 2023 act.
- **What settled it.** The amounts printed by the state and in the 2023 act.
- **Rounds and evidence.** R02, R15. Passages IN-0069, IN-0081, IN-0095, IN-0096. Changes IN-H050, IN-H051, IN-H052, IN-H053, IN-H054, IN-H055, IN-H066, IN-H084 and 7 more.
- **What the change log holds.** Nothing for 15 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2015-2023 | blank | none | R02 6 values from 8350 to 10575 |
| `max_weight_value` | 2024 | blank | none | R15 11104 |
| `min_weight_value` | 2015-2023 | blank | none | R02 533 and 500 |
| `min_weight_value` | 2024 | blank | none | R15 525 |
| `sped_perpupil_amount` | 2015-2023 | blank | none | R02 4 values from 2265 to 2657 |
| `sped_perpupil_amount` | 2024 | blank | none | R15 2790 |

### 2. Wrong number, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2000-2003, 2008-2009

- **What was wrong or missing.** The 1999 amounts had been carried into 2000 to 2003 and the 2008 amounts did not match the state document. A cleaning step then entered other figures. All were emptied because a calendar year amount spans two fiscal years and no rule joined them.
- **How we found it.** A September research pass. Later a sweep for empty amounts.
- **What settled it.** A rule that fiscal year N takes the amount printed for calendar year N.
- **Rounds and evidence.** R02, R15, R21. Passages IN-0029, IN-0036, IN-0059. Rules US-R18, IN-R01. Changes IN-H042, IN-H043, IN-H044, IN-H045, IN-H049, IN-H057, IN-H058, IN-H059 and 41 more.
- **What the change log holds.** A reason in words or a quotation for 17 changes and nothing for 32 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2000-2003, 2008 | 7285 and 8246 | R02 5 values from 7477 to 8329 → R15 blank | R21 5 values from 7561 to 8300 |
| `max_weight_value` | 2009 | 8350 | R15 blank | R21 8350 |
| `min_weight_value` | 2000-2003 | 469 | R02 4 values from 481 to 519 → R15 blank | R21 4 values from 486 to 531 |
| `min_weight_value` | 2008 | 531 | R02 533 | R15 531 |
| `min_weight_value` | 2009 | 533 | R15 blank | R21 533 |
| `sped_perpupil_amount` | 2000-2003, 2008 | 1977 and 2238 | R02 5 values from 2029 to 2260 → R15 blank | R21 5 values from 2052 to 2250 |
| `sped_perpupil_amount` | 2009 | 2265 | R15 blank | R21 2265 |

### 3. Wrong number, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2005-2008

- **What was wrong or missing.** The law held one set of severe and mild amounts from 2005 to 2007. The stored yearly increases in those years were not in the confirmed schedule. For 2008 only the communication amount changed, from 533 to 531 dollars. How the earlier figures were made is not recorded.
- **How we found it.** A September research pass over the acts.
- **What settled it.** The statute prints flat amounts.
- **Rounds and evidence.** R02, R15. Passages IN-0048, IN-0054. Changes IN-H046, IN-H047, IN-H048, IN-H061, IN-H062, IN-H063, IN-H082, IN-H091 and 7 more.
- **What the change log holds.** Nothing for 15 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2005-2007 | 8246 | R02 3 values from 8267 to 8308 | R15 8246 |
| `min_weight_value` | 2006-2008 | 531 | R02 532 and 533 | R15 531 |
| `sped_perpupil_amount` | 2005-2007 | 2238 | R02 3 values from 2243 to 2254 | R15 2238 |

### 4. Missing value, `formula_type`, `max_weight_value`, `min_weight_value`, `n_weight_categories`, `sped_perpupil_amount`, `weight_unit`, fiscal 1995-1999

- **What was wrong or missing.** The label and count rested only on secondary sources and were taken out. They came back with the same values after the law was read, so they were not wrong. The 1999 amounts were also removed and later restored unchanged.
- **How we found it.** A rule against secondary sources and then a state by state reading of the saved law.
- **What settled it.** The statute prints the amounts for calendar years 1996 to 1999.
- **Rounds and evidence.** R15, R20, R23. Passages IN-0005, IN-0006, IN-0007, IN-0023, IN-0027. Rules IN-R01, IN-R02. Changes IN-H039, IN-H040, IN-H041, IN-H056, IN-H074, IN-H075, IN-H076, IN-H077 and 15 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes, a standard note on how the value was checked for 14 changes and nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Categorical | none | R20 blank |
| `formula_type` | 1996-1999 | Categorical | R20 blank | R23 Categorical |
| `max_weight_value` | 1996-1998 | blank | none | R23 3 values from 6000 to 7205 |
| `max_weight_value` | 1999 | 7285 | R15 blank | R23 7285 |
| `min_weight_value` | 1996-1998 | blank | none | R23 3 values from 410 to 462 |
| `min_weight_value` | 1999 | 469 | R15 blank | R23 469 |
| `n_weight_categories` | 1995 | 3 | none | R20 blank |
| `n_weight_categories` | 1996-1999 | 3 | R20 blank | R23 3 |
| `sped_perpupil_amount` | 1996-1998 | blank | none | R23 3 values from 1850 to 1954 |
| `sped_perpupil_amount` | 1999 | 1977 | R15 blank | R23 1977 |
| `weight_unit` | 1996-1998 | blank | R03 na_categorical → R20 na | R23 dollar_tier |
| `weight_unit` | 1999 | blank | R03 dollar_tier → R15 na_categorical → R20 na | R23 dollar_tier |

### 5. Wrong year, `base_perpupil_amount`, `max_weight_value`, `min_weight_value`, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The 2025 row held an amount from about ten years earlier. The record says the first values came from a project compilation and did not match the state document.
- **How we found it.** A model audit of the 2025 values in May.
- **What settled it.** The state funding document and the 2023 act for the year that began in July 2024.
- **Rounds and evidence.** R05, R21. Passages IN-0099, IN-0100, IN-0098. Changes IN-H017, IN-H073, IN-H100, IN-H129.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 8350 | R05 11659 | R20 blank |
| `max_weight_value` | 2025 | blank | none | R21 11659 |
| `min_weight_value` | 2025 | blank | none | R21 551 |
| `sped_perpupil_amount` | 2025 | blank | none | R05 2930 |

### 6. Wrong year, `base_perpupil_amount`, fiscal 2009-2021, 2023-2024

- **What was wrong or missing.** The 9614 is the severe amount of 2022. It stood in the other years.
- **How we found it.** A September research pass over the stored base amounts.
- **What settled it.** The yearly statutory schedules.
- **Rounds and evidence.** R15. Changes IN-H019, IN-H020, IN-H021, IN-H022, IN-H023, IN-H024, IN-H025.
- **What the change log holds.** Nothing for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2009 | 9614 | none | R15 blank |
| `base_perpupil_amount` | 2010-2013 | 9614 | R15 8350 | R20 blank |
| `base_perpupil_amount` | 2014-2021, 2023-2024 | 9614 | R15 6 values from 8350 to 11104 | R21 blank |

### 7. Wrong column, `base_perpupil_amount`, fiscal 2004-2007, 2010-2025

- **What was wrong or missing.** The base column had held the severe tier amount. The 2004 to 2007 cells were even filled that way before they were emptied. A severe amount is not a base that weights multiply.
- **How we found it.** A review of which programs use the column in each year.
- **What settled it.** The rule that a base is only an amount that special education weights or units multiply.
- **Rounds and evidence.** R15, R20, R21. Rules US-R08, US-R23. Changes IN-H018, IN-H026, IN-H027, IN-H028, IN-H029, IN-H030, IN-H031, IN-H032 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 9 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2004-2007 | blank | R15 8246 | R21 blank |
| `base_perpupil_amount` | 2010-2013 | 9614 | R15 8350 | R20 blank |
| `base_perpupil_amount` | 2014-2021, 2023-2024 | 9614 | R15 6 values from 8350 to 11104 | R21 blank |
| `base_perpupil_amount` | 2022 | 9614 | none | R21 blank |
| `base_perpupil_amount` | 2025 | 8350 | R05 11659 | R20 blank |

### 8. Label, `formula_type`, fiscal 2015-2025

- **What was wrong or missing.** A dollar amount for each pupil had been labeled a weighted formula.
- **How we found it.** Not recorded
- **What settled it.** The state pays a printed dollar amount per pupil.
- **Rounds and evidence.** R02, R15, R19. Passages IN-0069, IN-0121. Changes IN-H036, IN-H037, IN-H038.
- **What the change log holds.** A standard note on how the value was checked for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2015-2023 | Formula | none | R02 Categorical |
| `formula_type` | 2024 | Formula | none | R15 Categorical |
| `formula_type` | 2025 | Formula | none | R19 Categorical |

### 9. Definition, `n_weight_categories`, fiscal 2009-2025

- **What was wrong or missing.** The count had taken in homebound and preschool entries and in 2025 each named disability. The record marks 2010 to 2024 as value errors because the law asks no disability for homebound pupils. It marks 2009 and 2025 as changes of definition.
- **How we found it.** A later review of the entry counts against the grant section.
- **What settled it.** Each printed clause with its own amount is one entry and homebound and preschool do not count. The Indiana rule gives 3 entries to 2023 and 5 for 2024 and 2025. An earlier note in the project log kept 18 for 2025.
- **Rounds and evidence.** R15, R20, R21. Passages IN-0121, IN-0084. Rules IN-R02, US-R05, US-R45. Changes IN-H105, IN-H107, IN-H108, IN-H109, IN-H110, IN-H111, IN-H112, IN-H113 and 1 more.
- **What the change log holds.** A reason in words or a quotation for 8 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2009-2023 | 5 | none | R21 3 |
| `n_weight_categories` | 2024 | 5 | R15 7 | R21 5 |
| `n_weight_categories` | 2025 | 5 | R20 18 | R21 5 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999 | 7285 | R15 blank | R23 7285 |
| `max_weight_value` | 2005-2007 | 8246 | R02 3 values from 8267 to 8308 | R15 8246 |
| `max_weight_value` | 2009 | 8350 | R15 blank | R21 8350 |
| `min_weight_value` | 1999 | 469 | R15 blank | R23 469 |
| `min_weight_value` | 2006-2008 | 531 | R02 532 and 533 | R15 531 |
| `min_weight_value` | 2009 | 533 | R15 blank | R21 533 |
| `n_weight_categories` | 1996-1999 | 3 | R20 blank | R23 3 |
| `n_weight_categories` | 2024 | 5 | R15 7 | R21 5 |
| `n_weight_categories` | 2025 | 5 | R20 18 | R21 5 |
| `sped_perpupil_amount` | 1999 | 1977 | R15 blank | R23 1977 |
| `sped_perpupil_amount` | 2005-2007 | 2238 | R02 3 values from 2243 to 2254 | R15 2238 |
| `sped_perpupil_amount` | 2009 | 2265 | R15 blank | R21 2265 |
| `formula_type` | 1996-1999 | Categorical | R20 blank | R23 Categorical |
| `weight_unit` | 1999 | blank | R03 dollar_tier → R15 na_categorical → R20 na | R23 dollar_tier |
| `weight_unit` | 2000-2003, 2009 | blank | R03 dollar_tier → R15 na_categorical → R19 dollar_tier → R20 na | R21 dollar_tier |
| `weight_unit` | 2025 | blank | R03 multiplier → R05 dollar_tier → R20 na | R21 dollar_tier |

## Other changes

27 of the 163 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 16, `weight_unit` 11. `value_history.csv` lists them.

## Still open

- No record codes the formula or the amounts for 1995.
- Fiscal year N takes the amount of calendar year N. This is our mapping and not a statement of the law.
- The grant of July to December 1995 fell under an earlier law that the 1996 value does not show.
- The release lists no known errors for this state.
