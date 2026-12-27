# Alaska: how the values were settled

Alaska funded special education through instructional units until 1998, with a fixed number of units for each identified child by level of service. From 1999 it multiplied enrollment by a block factor of 1.20 and added a large factor for each child in intensive services. Our first reading held one late base amount and the block factor in years and columns where they did not belong. Later rounds entered each year's base amount, the intensive factor of each year and the combined formula label. The early base column ended blank because the stored figure was the value of a unit.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `AK-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | Each identified child generated a fraction of an instructional unit that depended on the level of service. The unit value was 61,000 dollars. | `formula_type` Formula; `n_weight_categories` 3; `weight_unit` na | AK-0003, AK-0004, AK-0005, AK-0033 | AK-R02, US-R05 |
| 1999-2008 | A factor of 1.20 on enrollment covered special, gifted, vocational and bilingual education. Each child in intensive services added a further count in the basic funding. | `formula_type` Hybrid; `max_weight_value` 5; `min_weight_value` 5; `n_weight_categories` 1; `primary_weight_value` 5; `base_perpupil_amount` 6 values from 3940 to 5380; `weight_unit` multiplier; `weight_basis` additional | AK-0006, AK-0007, AK-0009, AK-0016, AK-0018 | AK-R01, US-R34 |
| 2009-2010 | The same design applied while the state raised the intensive factor. | `formula_type` Hybrid; `max_weight_value` 9 and 11; `min_weight_value` 9 and 11; `n_weight_categories` 1; `primary_weight_value` 9 and 11; `base_perpupil_amount` 5480 and 5580; `weight_unit` multiplier; `weight_basis` additional | AK-0015, AK-0019, AK-0020, AK-0021, AK-0022 | AK-R01 |
| 2011-2025 | The same design applied with a higher intensive factor. The base amount rose in steps. | `formula_type` Hybrid; `max_weight_value` 13; `min_weight_value` 13; `n_weight_categories` 1; `primary_weight_value` 13; `base_perpupil_amount` 5 values from 5680 to 5960; `weight_unit` multiplier; `weight_basis` additional | AK-0015, AK-0023, AK-0024, AK-0025, AK-0026, AK-0027, AK-0028, AK-0029, AK-0030, AK-0031 | AK-R01 |

## What changed and why

### 1. Wrong number, `base_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The stored amount was not the base student allocation. The record says it apparently included a one-time supplement.
- **How we found it.** A check against the department's funding overview.
- **What settled it.** The department's overview prints 5,960 dollars for 2025.
- **Rounds and evidence.** R04. Passages AK-0031. Changes AK-H019.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 2025 | 6160 | none | R04 5960 |

### 2. Wrong year, `base_perpupil_amount`, fiscal 1999-2024

- **What was wrong or missing.** One figure, 6,160, stood in every year although the amount differs by year. The records do not say how it was entered.
- **How we found it.** Two readers read the law or report of each year.
- **What settled it.** Session laws print the amounts for the early years and the department's yearly reports print them for later years.
- **Rounds and evidence.** R20. Passages AK-0009, AK-0012, AK-0013, AK-0014, AK-0017, AK-0018, AK-0019, AK-0021, AK-0023, AK-0025, AK-0026, AK-0027, AK-0029. Rules US-R10. Changes AK-H021, AK-H022, AK-H023, AK-H024, AK-H025, AK-H026, AK-H027, AK-H028 and 11 more.
- **What the change log holds.** A standard note on how the value was checked for 19 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1999-2024 | 6160 | none | R20 13 values from 3940 to 5960 |

### 3. Wrong unit, `base_perpupil_amount`, fiscal 1995-1998

- **What was wrong or missing.** The figure was the value of one instructional unit. It was not an amount for one pupil. We removed it, filled it again and then removed it.
- **How we found it.** A cleaning of dollar amounts and the final review before release.
- **What settled it.** The statute sets 61,000 dollars for each unit, so the column stays blank with that reason.
- **Rounds and evidence.** R07, R21, R29. Passages AK-0004. Rules US-R08. Changes AK-H020, AK-H040, AK-H041, AK-H042.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1998 | 61000 | R07 blank → R21 61000 | R29 blank |

### 4. Label, `formula_type`, fiscal 1999-2025

- **What was wrong or missing.** The label counted the intensive factor and left out the block factor on total enrollment. Some years had already been read as combined.
- **How we found it.** Later readings of each year's law and reports.
- **What settled it.** The law applies the block factor to all pupils and adds the intensive count, which gives a combined design.
- **Rounds and evidence.** R19, R20. Passages AK-0006, AK-0007, AK-0015. Rules AK-R01, US-R34. Changes AK-H044, AK-H045, AK-H046, AK-H047, AK-H048.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999, 2001-2025 | Formula | none | R19 Hybrid |
| `formula_type` | 2000 | Formula | none | R20 Hybrid |

### 5. Wrong year, `max_weight_value`, fiscal 1999-2010

- **What was wrong or missing.** The factor of later years had been carried back.
- **How we found it.** Two readers read the law or report of each year.
- **What settled it.** The 1998 act prints a factor of five and later reports print 9 and 11.
- **Rounds and evidence.** R20. Passages AK-0007, AK-0016, AK-0020, AK-0022. Changes AK-H049, AK-H050, AK-H051, AK-H052, AK-H053.
- **What the change log holds.** A standard note on how the value was checked for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1999-2010 | 13 | none | R20 3 values from 5 to 11 |

### 6. Wrong program, `min_weight_value`, `primary_weight_value`, fiscal 1999-2025

- **What was wrong or missing.** The block factor applies to total enrollment. It is not a factor for one identified child.
- **How we found it.** A review of the stored factors under a common coding rule.
- **What settled it.** The intensive factor is the only factor that identified children trigger, so it is the lowest, highest and primary value.
- **Rounds and evidence.** R20. Passages AK-0007, AK-0016, AK-0020, AK-0022, AK-0024, AK-0028, AK-0030, AK-0032. Rules AK-R01, US-R06. Changes AK-H054, AK-H055, AK-H056, AK-H057, AK-H058, AK-H066, AK-H067, AK-H068 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 10 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 1999-2025 | 1.2 | none | R20 4 values from 5 to 13 |
| `primary_weight_value` | 1999-2025 | 1.2 | none | R20 4 values from 5 to 13 |

### 7. Wrong number, `n_weight_categories`, fiscal 1999-2025

- **What was wrong or missing.** The block on total enrollment is not a special education entry, so only the intensive factor counts.
- **How we found it.** A review of the stored factors under a common coding rule.
- **What settled it.** The intensive factor is the single special education entry.
- **Rounds and evidence.** R02, R20. Passages AK-0034, AK-0035, AK-0036, AK-0043. Rules AK-R01, US-R05. Changes AK-H059, AK-H060, AK-H061, AK-H062, AK-H063.
- **What the change log holds.** A reason in words or a quotation for 3 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1999-2017, 2021-2024 | 0 | R02 2 | R20 1 |
| `n_weight_categories` | 2018-2020 | 0 | R02 blank | R20 1 |
| `n_weight_categories` | 2025 | 2 | none | R20 1 |

### 8. Missing value, `n_weight_categories`, `weight_unit`, fiscal 1995-1998

- **What was wrong or missing.** The three levels of service had not been counted. The unit fractions multiply a unit value and not a pupil base, so they are not multipliers.
- **How we found it.** A later pass over blank cells and a review of units.
- **What settled it.** The statute prints three special education entries. The gifted entry is not counted.
- **Rounds and evidence.** R20, R21. Passages AK-0033, AK-0005. Rules AK-R02, US-R05. Changes AK-H064, AK-H065, AK-H075.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1998 | blank | none | R21 3 |
| `weight_unit` | 1995-1998 | blank | R03 multiplier | R20 na |

### 9. Unsupported value removed, `census_pct`, fiscal 2018-2020

- **What was wrong or missing.** The column holds an assumed share of pupils with disabilities. The law prints none.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** The coding rule limits the column to a printed assumed share.
- **Rounds and evidence.** R21. Passages AK-0015. Rules US-R15, US-R23. Changes AK-H043.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2020 | 20 | none | R21 blank |

### 10. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure equals 1.2 times 6160. Alaska paid no flat amount for an identified child.
- **How we found it.** Not recorded
- **What settled it.** The rule for this column. The 1.20 factor applies to all pupils in average daily membership, so Alaska made no payment per identified pupil.
- **Rounds and evidence.** R20. Rules US-R09. Changes AK-H071.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 7392 | none | R20 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-1998 | 61000 | R07 blank → R21 61000 | R29 blank |

## Other changes

21 of the 75 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 18, `weight_basis` 2, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The amounts for 2000, 2001 and 2003 rest on the law continuing from an earlier year.
- The factor for 2000 to 2004 rests on yearly code editions and is marked as resting on a convention.
- The records we read do not say why the 2025 amount for one child was removed.
