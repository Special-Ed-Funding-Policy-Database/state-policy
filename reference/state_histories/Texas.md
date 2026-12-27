# Texas: how the values were settled

Texas paid for special education through weights on the basic allotment in every year from 1995 to 2025. The mainstream weight was 1.1 until a 2019 law raised it to 1.15. Our first reading held the allotment of a 2025 law in every year. Later rounds entered the allotment of each year, moved the weight for 2020 to 2024 and counted the arrangements again.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `TX-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | A 1993 school finance law gave each district the adjusted basic allotment times a weight for each special education pupil. The mainstream weight was 1.1 and other instructional arrangements had weights up to 5.0. | `formula_type` Formula; `max_weight_value` 5; `min_weight_value` 1.1; `n_weight_categories` 13; `primary_weight_value` 1.1; `base_perpupil_amount` 2300; `weight_unit` multiplier; `weight_basis` additional | TX-0001, TX-0006, TX-0007, TX-0008, TX-0162 | US-R45 |
| 1996-2019 | A 1995 law recodified the same structure with a shorter list of arrangements. The basic allotment rose over the years from $2,387 to $5,140. | `formula_type` Formula; `max_weight_value` 5; `min_weight_value` 1.1; `n_weight_categories` 11; `primary_weight_value` 1.1; `base_perpupil_amount` 10 values from 2387 to 5140; `weight_unit` multiplier; `weight_basis` additional | TX-0015, TX-0018, TX-0032, TX-0068, TX-0073, TX-0163 | US-R45 |
| 2020-2025 | A 2019 law raised the mainstream weight to 1.15 and set the basic allotment at $6,160. | `formula_type` Formula; `max_weight_value` 5; `min_weight_value` 1.15; `n_weight_categories` 11; `primary_weight_value` 1.15; `base_perpupil_amount` 6160; `weight_unit` multiplier; `weight_basis` additional | TX-0124, TX-0125, TX-0129, TX-0156, TX-0160, TX-0164 |  |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** 6,215 is the allotment of a 2025 law that starts in the 2025-26 school year. It stood in all 31 years.
- **How we found it.** A check of the stored bases against records of each year.
- **What settled it.** State appropriation riders, a comptroller table and agency tables print the allotment of each year. The 1995 figure is a statutory floor used in place of an appropriation we did not recover.
- **Rounds and evidence.** R15. Passages TX-0007, TX-0032, TX-0068, TX-0073, TX-0124, TX-0160. Changes TX-H010, TX-H011, TX-H012, TX-H013, TX-H014, TX-H015, TX-H016, TX-H017 and 4 more.
- **What the change log holds.** Nothing for 12 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 6215 | none | R15 12 values from 2300 to 6160 |

### 2. Wrong year, `min_weight_value`, `primary_weight_value`, fiscal 2020-2024

- **What was wrong or missing.** The weight of the earlier law stood after the 2019 law had raised it.
- **How we found it.** A comparison of two model readings that both found the printed weight.
- **What settled it.** The 2019 law multiplies the basic allotment by 1.15 for mainstream pupils.
- **Rounds and evidence.** R20. Passages TX-0129, TX-0164. Changes TX-H026, TX-H027, TX-H028, TX-H035, TX-H036, TX-H037.
- **What the change log holds.** A standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2020-2024 | 1.1 | none | R20 1.15 |
| `primary_weight_value` | 2020-2024 | 1.1 | none | R20 1.15 |

### 3. Wrong number, `n_weight_categories`, fiscal 2025

- **What was wrong or missing.** The count did not match the weights listed in the detail file.
- **How we found it.** A spot check of the states.
- **What settled it.** The listed weights.
- **Rounds and evidence.** R03. Passages TX-0164. Changes TX-H029.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2025 | 7 | R03 12 | R21 11 |

### 4. Wrong number, `n_weight_categories`, fiscal 1995-2024

- **What was wrong or missing.** The count left out some listed arrangements. The record gives no further reason.
- **How we found it.** A later review of the counts.
- **What settled it.** The statutes list each instructional arrangement with its own weight.
- **Rounds and evidence.** R20. Passages TX-0162, TX-0163. Changes TX-H030, TX-H031.
- **What the change log holds.** A reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2024 | 10 | R20 14 and 12 | R21 13 and 11 |

### 5. Definition, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** Nothing was misread. One placement outside the district's own programs no longer counts.
- **How we found it.** A change of definition applied to all states.
- **What settled it.** Entries for placements outside district programs belong to smaller programs.
- **Rounds and evidence.** R21. Passages TX-0163, TX-0164. Rules US-R45, US-R44, US-R05. Changes TX-H032, TX-H033, TX-H034.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2024 | 10 | R20 14 and 12 | R21 13 and 11 |
| `n_weight_categories` | 2025 | 7 | R03 12 | R21 11 |

### 6. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The amount equals 1.15 times 6,215, which is the allotment from 2025-26. The change record states no reason of its own.
- **How we found it.** A later review of the cell. An earlier correction for our paper had already replaced a rounded form of the same product.
- **What settled it.** Our reading is that 7,147.25 is a product that no document prints, and such products are not stored. The 2024-25 allotment is $6,160.
- **Rounds and evidence.** R20. Passages TX-0160. Rules US-R09. Changes TX-H038.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 7147.25 | none | R20 blank |

### 7. Unsupported value removed, `census_pct`, fiscal 2025

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Rules US-R15. Changes TX-H022.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2025 | 8.5 | none | R20 blank |

### 8. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** Nothing was misread. Two classes that both fund counted pupils by weight were merged.
- **How we found it.** A check of each cell and then the merging rule.
- **What settled it.** The classes Weighted and Formula are one class.
- **Rounds and evidence.** R19, R20. Passages TX-0018. Rules US-R01. Changes TX-H023, TX-H024, TX-H025.
- **What the change log holds.** A standard note on how the value was checked for 2 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2018 | Weighted | none | R20 Formula |
| `formula_type` | 2019-2025 | Formula | R19 Weighted | R20 Formula |

### 9. New column, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** Both columns were added for all states.
- **How we found it.** The columns were added to the database.
- **What settled it.** For 2020-2025 the unit is a multiple of the basic allotment (TX-0164). For 1995-2019 the record was not located by the automated search.
- **Rounds and evidence.** R03, R20. Passages TX-0164. Changes TX-H039, TX-H040.
- **What the change log holds.** A reason in words or a quotation for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1995-2025 | blank | none | R20 additional |
| `weight_unit` | 1995-2025 | blank | none | R03 multiplier |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2019-2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

9 of the 40 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 9. `value_history.csv` lists them.

## Still open

- A district's actual amount differs.
- The 1995 base of $2,300 stands in for an appropriation we did not recover.
- Most weights and counts are tied to their year only indirectly.
- The release lists no known errors for this state.
