# Idaho: how the values were settled

Idaho funded special education through exceptional education support units with a divisor of 14.5 pupils. In 1995 and 1996 the law counted approved pupils and from 1997 the rule used assumed shares of enrollment. Our first reading labelled every year as a formula and placed the divisor in the weight columns. Later rounds labelled the years from 1997 as census based, cleared the pupil columns there and entered the assumed share.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `ID-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1996 | The state funded exceptional education support units. The law divided the attendance of pupils approved for the exceptional child program by a divisor of 14.5. | `formula_type` Formula; `max_weight_value` 14.5; `min_weight_value` 14.5; `n_weight_categories` 1; `primary_weight_value` 14.5; `base_perpupil_amount` 1681.24, blank in other years; `support_unit_divisor` 14.5; `weight_unit` divisor | ID-0001, ID-0003, ID-0008, ID-0052 | ID-R02 |
| 1997-2006 | The rule applied the divisor to an assumed share of enrollment, 6 percent of kindergarten to grade 6 and 5.5 percent of grades 7 to 12. | `formula_type` Census-based; `census_pct` 6; `weight_unit` na | ID-0013, ID-0025 | ID-R01, ID-R02 |
| 2007-2014 | The same assumed shares applied. The printed rule showed .006 in figures and six one hundredths in words. | `formula_type` Census-based; `census_pct` 6; `weight_unit` na | ID-0027 | ID-R01 |
| 2015-2025 | The same assumed shares applied and the printed figure read .06 again. | `formula_type` Census-based; `census_pct` 6; `weight_unit` na | ID-0037 | ID-R01, ID-R02 |

## What changed and why

### 1. Missing value, `census_pct`, fiscal 1997-2025

- **What was wrong or missing.** The values were empty.
- **How we found it.** A later search of the administrative rules and session laws.
- **What settled it.** The rule multiplies kindergarten to grade 6 enrollment by .06. We store that share and not the 5.5 percent for the upper grades.
- **Rounds and evidence.** R21. Passages ID-0013, ID-0025, ID-0027, ID-0037. Rules ID-R01, US-R15. Changes ID-H011, ID-H012, ID-H013, ID-H014, ID-H015, ID-H016, ID-H017.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 1997-2025 | blank | none | R21 6 |

### 2. Missing value, `base_perpupil_amount`, fiscal 1996

- **What was wrong or missing.** The value was empty.
- **How we found it.** A later search of the session laws.
- **What settled it.** The 1996 law sets the distribution factor per support unit for 1995-96.
- **Rounds and evidence.** R21. Passages ID-0008. Rules US-R08. Changes ID-H010.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1996 | blank | none | R21 1681.24 |

### 3. Label, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** Years that use assumed shares of enrollment were labelled as a formula on pupils. One round also moved 1995-1996 to census based although the law of those years counts approved pupils.
- **How we found it.** Readers checked the year cells and a later review read the 1995 session law.
- **What settled it.** The 1995 law counts approved pupils. The later rule applies the divisor to an assumed share.
- **Rounds and evidence.** R19, R21. Passages ID-0001, ID-0013. Rules ID-R02. Changes ID-H018, ID-H019, ID-H020, ID-H021, ID-H022.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | R19 Census-based | R21 Formula |
| `formula_type` | 1997-2025 | Formula | none | R19 Census-based |

### 4. Definition, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `support_unit_divisor`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** In the census years the divisor applies to an assumed share and not to identified pupils. This was a change in what the columns cover.
- **How we found it.** A later review of which columns apply.
- **What settled it.** Pupil schedule columns apply only where the main program counts identified pupils.
- **Rounds and evidence.** R02, R03, R21. Passages ID-0003, ID-0013. Rules ID-R02, US-R23. Changes ID-H023, ID-H024, ID-H025, ID-H026, ID-H030, ID-H031, ID-H032, ID-H033 and 4 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes and nothing for 5 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1996 | blank | none | R02 14.5 |
| `max_weight_value` | 1997-2025 | blank | R02 14.5 | R21 blank |
| `min_weight_value` | 1995-1996 | blank | none | R02 14.5 |
| `min_weight_value` | 1997-2025 | blank | R02 14.5 | R21 blank |
| `primary_weight_value` | 1995-1996 | blank | none | R02 14.5 |
| `primary_weight_value` | 1997-2025 | blank | R02 14.5 | R21 blank |
| `support_unit_divisor` | 1995-1996 | blank | none | R03 14.5 |
| `support_unit_divisor` | 1997-2025 | blank | R03 14.5 | R21 blank |
| `weight_unit` | 1995-1996 | blank | none | R03 divisor |
| `weight_unit` | 1997-2025 | blank | R03 divisor | R21 na |

### 5. Wrong number, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason for removing the 0. A later review of the table counted one pupil entry for 1995 and 1996.
- **How we found it.** A later review of the support unit table.
- **What settled it.** The table holds one pupil entry. The smaller rows are size tiers.
- **Rounds and evidence.** R02, R21. Passages ID-0052. Rules ID-R02, US-R29. Changes ID-H027, ID-H028, ID-H029.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996 | 0 | R02 blank | R21 1 |
| `n_weight_categories` | 1997-2025 | 0 | none | R02 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1996 | Formula | R19 Census-based | R21 Formula |

## Other changes

9 of the 37 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 9. `value_history.csv` lists them.

## Still open

- No base amount is found for 1995.
- The records do not show which printed multiplier the state used in 2015.
- The continued use of the 1995 size table in 1996-2025 is not confirmed.
