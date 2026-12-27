# South Carolina: how the values were settled

South Carolina paid through the weighted pupil formula of its Education Finance Act from 1995 to 2022. From 2023 it divided State Aid to Classrooms by weighted pupils with one disability weight of 2.60. Our first reading held one base student cost of 2489 in every year and kept older weights in the last three years. Reading each year's provisos and manuals gave a base for each year, the single weight from 2023 and a count of four statute entries before that. The base is blank from 2023 because the acts state none.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `SC-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state paid through the Education Finance Act. Each district's pupils were weighted by grade and by program, and the weighted count set the district's program together with a base student cost. The statute listed four special education entries with weights of 1.74, 2.04, 2.57 and 1.90 for speech. Separate appropriations for some disabled pupils and for three and four year old children ran beside the formula. | `formula_type` Formula; `max_weight_value` 2.57; `min_weight_value` 1.74; `n_weight_categories` 4; `primary_weight_value` 1.74; `base_perpupil_amount` 1619 and 1684; `weight_unit` multiplier; `weight_basis` total | SC-0001, SC-0002, SC-0013, SC-0022, SC-0170, SC-0006, SC-0015 | SC-R02, US-R01, US-R28 |
| 1997-2019 | The same weighted formula applied. Pupils with autism joined the 2.57 entry by a 1996 act. The stored base student cost changed each year and fell after 2009. Aid per approved staff position and fixed district amounts ran beside it in several years. | `formula_type` Formula; `max_weight_value` 2.57; `min_weight_value` 1.74; `n_weight_categories` 4; `primary_weight_value` 1.74; `base_perpupil_amount` 22 values from 1701 to 2578; `weight_unit` multiplier; `weight_basis` total | SC-0001, SC-0032, SC-0046, SC-0099, SC-0100, SC-0033, SC-0078, SC-0090, SC-0134 | SC-R02, US-R01 |
| 2020-2022 | The weighted formula continued with the same statute entries as restated in the funding manuals. Brick and mortar charter schools under the statewide sponsors received $3,600 for three and four year old pupils with disabilities. | `formula_type` Formula; `max_weight_value` 2.57; `min_weight_value` 1.74; `n_weight_categories` 4; `primary_weight_value` 1.74; `base_perpupil_amount` 2489 and 2516; `weight_unit` multiplier; `weight_basis` total | SC-0099, SC-0100, SC-0140, SC-0143, SC-0138, SC-0149 | SC-R02, US-R35 |
| 2023-2025 | The state moved to State Aid to Classrooms. The provisos gave one weight of 2.60 for pupils with disabilities. Each district received its share of statewide weighted pupils times the total program, less a local share. The state share of the total was 75 percent. | `formula_type` Formula; `max_weight_value` 2.6; `min_weight_value` 2.6; `n_weight_categories` 1; `primary_weight_value` 2.6; `weight_unit` multiplier; `weight_basis` total | SC-0153, SC-0164, SC-0160, SC-0165, SC-0159, SC-0179, SC-0180 | SC-R01, SC-R03, US-R65 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2019, 2022

- **What was wrong or missing.** One figure, 2489, the base of 2020 and 2021, stood in every year from 1995 to 2019 and in 2022. How it came to stand there is not recorded.
- **How we found it.** A model read the annual provisos, a fiscal office history table and the funding manuals.
- **What settled it.** The base student cost printed for each year. In 2004, 2012 and some other years two official figures differed and we chose one.
- **Rounds and evidence.** R20. Passages SC-0013, SC-0022, SC-0033, SC-0066, SC-0090, SC-0149. Changes SC-H020, SC-H021, SC-H022, SC-H023, SC-H024, SC-H025, SC-H026, SC-H027 and 18 more.
- **What the change log holds.** A reason in words or a quotation for 20 changes and a standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2019, 2022 | 2489 | none | R20 25 values from 1619 to 2578 |

### 2. Unsupported value removed, `base_perpupil_amount`, fiscal 2023-2025

- **What was wrong or missing.** No saved record for these years printed 2489 or any other base student cost.
- **How we found it.** A search of the funding manuals, provisos, budget acts and fiscal files for each year.
- **What settled it.** The new aid program divided a total by weighted pupils and stated no base dollar. A later rule left the column blank for that reason.
- **Rounds and evidence.** R20. Passages SC-0159, SC-0160, SC-0165. Rules SC-R03, US-R65. Changes SC-H046, SC-H047, SC-H048.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2023-2025 | 2489 | none | R20 blank |

### 3. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 2015-2022

- **What was wrong or missing.** The columns held 1 while the schedule for special education printed 1.74 as its lowest weight. The record does not say why 1 had been stored.
- **How we found it.** Two model readers each read the schedule for the year.
- **What settled it.** The funding manuals and the statute print 1.74 for educable mentally handicapped pupils and pupils with learning disabilities.
- **Rounds and evidence.** R20. Passages SC-0001, SC-0099, SC-0115. Rules SC-R02. Changes SC-H055, SC-H056, SC-H057, SC-H058, SC-H059, SC-H078, SC-H079, SC-H080 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2015-2022 | 1 | none | R20 1.74 |
| `primary_weight_value` | 2015-2022 | 1 | none | R20 1.74 |

### 4. Wrong number, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `n_weight_categories`, `weight_basis`, fiscal 2023-2025

- **What was wrong or missing.** The older disability categories were stored for years whose provisos print one weight. An interim reading then stored 2.60 less the base as 1.6 and counted a charter school weight of 1.25 that has no special education trigger.
- **How we found it.** A later pass through the provisos corrected an interim reading.
- **What settled it.** The provisos print one weight of 2.60 for pupils with a disability plan, and that weight replaces the base of 1.00.
- **Rounds and evidence.** R20, R21. Passages SC-0153, SC-0164, SC-0179, SC-0180. Rules SC-R01, US-R06, US-R07. Changes SC-H053, SC-H054, SC-H060, SC-H061, SC-H062, SC-H068, SC-H069, SC-H077 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 13 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2023-2025 | 2.57 | R20 1.6 | R21 2.6 |
| `min_weight_value` | 2023-2025 | 1 and 1.74 | R20 1.25 | R21 2.6 |
| `n_weight_categories` | 2023-2025 | 10 and 5 | R20 2 | R21 1 |
| `primary_weight_value` | 2023-2025 | 1 and 1.74 | R20 1.6 | R21 2.6 |
| `weight_basis` | 2023-2025 | blank | R20 additional | R21 total |

### 5. Not recorded, `n_weight_categories`, fiscal 2019-2020

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded. Later rounds changed the count again.
- **Rounds and evidence.** R02. Changes SC-H063.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2019-2020 | 10 | R02 5 → R20 9 and 10 | R21 4 |

### 6. Definition, `n_weight_categories`, fiscal 1995-2022

- **What was wrong or missing.** Nothing in the final step was a reading error. We first counted 5, then counted each named disability category and got 8, 9 or 10. The last rule counts the entries that the statute prints. For 1996 the count was taken out because the first funded year for autism was unknown, and it was filled again.
- **How we found it.** The schedules were recounted and a later counting rule replaced that count.
- **What settled it.** The statute prints four special education entries. A printed entry counts once however many categories it names.
- **Rounds and evidence.** R20, R21. Passages SC-0001, SC-0002, SC-0032, SC-0170, SC-0171. Rules SC-R02, US-R28, US-R05. Changes SC-H064, SC-H065, SC-H066, SC-H067, SC-H070, SC-H071, SC-H072, SC-H073 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 9 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995, 1997-2018 | 5 | R20 8 and 9 | R21 4 |
| `n_weight_categories` | 1996 | 5 | R20 blank | R21 4 |
| `n_weight_categories` | 2019-2020 | 10 | R02 5 → R20 9 and 10 | R21 4 |
| `n_weight_categories` | 2021-2022 | 10 | none | R21 4 |

### 7. Definition, `formula_type`, fiscal 2020-2022

- **What was wrong or missing.** An interim reading labelled these years Hybrid because of the separate $3,600 preschool grant. The label returned to Formula.
- **How we found it.** The labelling rules were applied in two passes.
- **What settled it.** The main channel is the weighted formula. The preschool grant is a side program.
- **Rounds and evidence.** R20, R21. Passages SC-0132, SC-0140, SC-0143. Rules US-R01, US-R35. Changes SC-H049, SC-H050, SC-H051, SC-H052.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2020-2022 | Formula | R20 Hybrid | R21 Formula |

### 8. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** No saved record printed the figure. It equals 1.74 times 2489.
- **How we found it.** A search of the records for the year.
- **What settled it.** A figure that no record prints does not settle a value.
- **Rounds and evidence.** R20. Passages SC-0164. Changes SC-H086.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 4330.86 | none | R20 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 2020 | 10 | R02 5 → R20 10 | R21 4 |
| `formula_type` | 2020-2022 | Formula | R20 Hybrid | R21 Formula |

## Other changes

22 of the 91 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 19, `weight_basis` 2, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The base of 2004, 2012 and some other years has two official figures, and readers split on which governs.
- For 2010 and 2011 the stored base comes from an agency table that includes federal recovery funds, and no act figure was saved.
- The records we were given do not explain 0.62.
