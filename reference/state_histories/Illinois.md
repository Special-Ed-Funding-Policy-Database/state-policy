# Illinois: how the values were settled

Illinois paid mainly through amounts for approved special education staff, joined later by a block grant for Chicago and a grant shared by pupil counts, and from fiscal 2018 through its evidence based formula. It also repaid part of high pupil costs in some years and part of transportation costs. Our first reading called the funding a fixed appropriation in many years and held staff amounts as if they were amounts per pupil. September and October 2026 work relabelled the years, removed the per pupil and main reimbursement figures and entered high cost, transportation and paid share values.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `IL-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state paid fixed amounts for approved special education staff and programs. It also paid extraordinary cost aid for pupils whose cost passed one and a half per capita tuition charges, on costs above one charge and up to 2,000 dollars per child. It repaid 80 percent of transportation cost. | `formula_type` Categorical; `cost_threshold_multiplier` 1; `secondary_rate_pct` 80; `high_cost_rate_pct` 100; `realized_rate_pct` 77.6; `weight_unit` na | IL-0001, IL-0003, IL-0004, IL-0006, IL-0008 | IL-R01, IL-R02, IL-R04 |
| 1996-2004 | Staff reimbursement continued beside a block grant for Chicago. Extraordinary cost aid and transportation aid continued. | `formula_type` Hybrid; `cost_threshold_multiplier` 1; `secondary_rate_pct` 80; `high_cost_rate_pct` 100; `realized_rate_pct` 7 values from 72.4 to 100; `weight_unit` na | IL-0001, IL-0003, IL-0006, IL-0017, IL-0028, IL-0030 | IL-R01, IL-R02, IL-R03, US-R37 |
| 2005-2015 | A grant shared mainly by attendance and partly by low income counts joined staff reimbursement and the Chicago block grant. The release lists no high cost repayment for these years. | `formula_type` Hybrid; `secondary_rate_pct` 80; `weight_unit` na | IL-0001, IL-0034, IL-0058 | IL-R01, IL-R04 |
| 2016-2017 | The same programs continued and excess cost repayment above four per capita tuition charges was paid with proration. | `formula_type` Hybrid; `cost_threshold_multiplier` 4; `secondary_rate_pct` 80; `high_cost_rate_pct` 100; `realized_rate_pct` 39.5 and 13.9; `weight_unit` na | IL-0078, IL-0079 | IL-R01 |
| 2018-2020 | Evidence based funding replaced the staff grants and set special education positions from total enrollment. Excess cost and transportation repayment continued. | `formula_type` Census-based; `cost_threshold_multiplier` 4; `secondary_rate_pct` 80; `high_cost_rate_pct` 100; `realized_rate_pct` 3 values from 21.6 to 37.2; `weight_unit` na | IL-0079, IL-0081, IL-0082, IL-0085 | IL-R01 |
| 2021 | No new tier money was paid and districts received their base funding minimum. | `formula_type` Stipulated; `secondary_rate_pct` 80; `weight_unit` na | IL-0086 | IL-R01, US-R14 |
| 2022-2025 | Evidence based funding continued with special education positions set from total enrollment. | `formula_type` Census-based; `secondary_rate_pct` 80, blank in other years; `weight_unit` na | IL-0085, IL-0101 | IL-R01, IL-R04 |

## What changed and why

### 1. Wrong unit, `sped_perpupil_amount`, fiscal 1995-2014

- **What was wrong or missing.** The amounts were paid per professional worker and not per identified pupil.
- **How we found it.** Two readers checked the column against its definition in October 2026.
- **What settled it.** The law states an annual sum for each qualified professional in an approved program.
- **Rounds and evidence.** R02, R20, R21. Passages IL-0001. Rules US-R09, US-R23. Changes IL-H063, IL-H064, IL-H065, IL-H066, IL-H067.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 2 changes and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 1995-2002 | 8000 | none | R21 blank |
| `sped_perpupil_amount` | 2003-2009 | blank | R02 8000 | R20 blank |
| `sped_perpupil_amount` | 2010-2014 | blank | R02 9000 | R21 blank |

### 2. Wrong column, `reimbursement_rate_pct`, fiscal 1995-2017

- **What was wrong or missing.** The column holds the share of the main program only. The main staff program paid fixed amounts and not a share.
- **How we found it.** A review of which columns apply in each year.
- **What settled it.** A share of a smaller separate program does not fill the main reimbursement column.
- **Rounds and evidence.** R02, R21. Passages IL-0001. Rules US-R24, US-R11, IL-R01. Changes IL-H055, IL-H058, IL-H059.
- **What the change log holds.** A reference to a working file for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-2002, 2015-2017 | 50 and 100 | none | R21 blank |
| `reimbursement_rate_pct` | 2003-2014 | blank | R02 50 | R21 blank |

### 3. Wrong year, `reimbursement_rate_pct`, fiscal 2018-2025

- **What was wrong or missing.** The staff reimbursement section gave no funding after fiscal 2017, so the share had been carried into years without the program.
- **How we found it.** A check of quoted sources in September 2026.
- **What settled it.** The 2017 and later acts carried forward the fiscal 2017 limit on that section.
- **Rounds and evidence.** R18. Changes IL-H056, IL-H057.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2018-2025 | 100 | none | R18 blank |

### 4. Definition, `formula_type`, fiscal 2003-2020, 2025

- **What was wrong or missing.** The labels did not show the programs that were funded in each year.
- **How we found it.** A check of each year's label against the sources.
- **What settled it.** The label follows the programs funded in the year.
- **Rounds and evidence.** R19. Passages IL-0008, IL-0034. Rules US-R02. Changes IL-H022, IL-H023, IL-H024, IL-H025, IL-H026, IL-H027, IL-H028.
- **What the change log holds.** A standard note on how the value was checked for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2003-2004, 2017-2020, 2025 | Stipulated and Cost reimbursement | R19 Categorical or No separate SPED allocation or Hybrid | R21 Hybrid and Census-based |
| `formula_type` | 2005-2016 | Stipulated | none | R19 Hybrid |

### 5. Definition, `formula_type`, fiscal 1996-2004, 2017

- **What was wrong or missing.** The Chicago block grant is a main program and was not counted. Years with the same programs had carried different labels. The record files 1996 to 2004 as a definition change and 2017 as a value error.
- **How we found it.** A review of the funded programs across years.
- **What settled it.** Staff reimbursement with the block grant, and in 2017 the pupil share grant, give the same label as the other years with several main programs.
- **Rounds and evidence.** R21. Passages IL-0008, IL-0013. Rules IL-R01, US-R37, US-R27. Changes IL-H029, IL-H030.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996-2002 | Categorical | none | R21 Hybrid |
| `formula_type` | 2003-2004, 2017 | Stipulated | R19 Categorical | R21 Hybrid |

### 6. Definition, `formula_type`, fiscal 2018-2025

- **What was wrong or missing.** The evidence based formula counts special education positions from total enrollment in every year. The 2018 and 2025 labels missed it and the record files them as value errors. In 2021 the formula paid no new money.
- **How we found it.** A review of the funded programs across years.
- **What settled it.** The evidence based act, the department guide and the budget book on the 2021 freeze.
- **Rounds and evidence.** R21. Passages IL-0081, IL-0086, IL-0101. Rules IL-R01, US-R27, US-R02. Changes IL-H031, IL-H032, IL-H033.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2018-2020, 2025 | Stipulated and Cost reimbursement | R19 No separate SPED allocation and Hybrid | R21 Census-based |
| `formula_type` | 2021-2024 | Hybrid | none | R21 Stipulated and Census-based |

### 7. Unsupported value removed, `census_pct`, fiscal 2018-2020

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes IL-H013.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2020 | 80 | none | R02 blank |

### 8. Missing value, `cost_threshold_multiplier`, `high_cost_rate_pct`, fiscal 1995-2004, 2016-2020

- **What was wrong or missing.** The high cost test and share were absent.
- **How we found it.** Searches of the saved records in October 2026.
- **What settled it.** The department's financing digests and its excess cost instructions. The early share is read from the full excess formula and for 1995 and 1996 rests on continuity.
- **Rounds and evidence.** R21, R23, R25. Passages IL-0002, IL-0003, IL-0028, IL-0078, IL-0082. Rules IL-R02, US-R13, US-R55. Changes IL-H014, IL-H015, IL-H016, IL-H017, IL-H018, IL-H019, IL-H020, IL-H021 and 7 more.
- **What the change log holds.** A reason in words or a quotation for 9 changes and a standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995-1999, 2016-2020 | blank | none | R21 1 and 4 |
| `cost_threshold_multiplier` | 2000-2004 | blank | none | R23 1 |
| `high_cost_rate_pct` | 1995-1996 | blank | none | R25 100 |
| `high_cost_rate_pct` | 1997-1999, 2016-2020 | blank | none | R21 100 |
| `high_cost_rate_pct` | 2000-2004 | blank | none | R23 100 |

### 9. Missing value, `secondary_rate_pct`, fiscal 1995-2024

- **What was wrong or missing.** The transportation share was absent.
- **How we found it.** Searches of the saved records.
- **What settled it.** The law repays four fifths of allowable transportation cost.
- **Rounds and evidence.** R21. Passages IL-0004, IL-0017, IL-0058. Rules IL-R04, US-R12. Changes IL-H060, IL-H061, IL-H062.
- **What the change log holds.** A reason in words or a quotation for 3 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-2024 | blank | none | R21 80 |

### 10. Missing value, `realized_rate_pct`, fiscal 1995-2004, 2016-2020

- **What was wrong or missing.** The paid shares were absent.
- **How we found it.** Searches of the saved records.
- **What settled it.** A budget table prints the share for 1995 to 2004 and the excess cost claims table prints it for 2016 to 2020. For 2003 a later table was preferred over an earlier figure of 93.7.
- **Rounds and evidence.** R21. Passages IL-0006, IL-0079. Rules IL-R03, US-R60, US-R21. Changes IL-H042, IL-H043, IL-H044, IL-H045, IL-H046, IL-H047, IL-H048, IL-H049 and 5 more.
- **What the change log holds.** A reason in words or a quotation for 13 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 1995-2004, 2016-2020 | blank | none | R21 13 values from 13.9 to 100 |

### 11. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason. The state has no special education weight.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes IL-H041.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

### 12. Label, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The unit described weights that the state did not store.
- **How we found it.** A check of each year's unit and a later correction.
- **What settled it.** With no stored weights the unit is none.
- **Rounds and evidence.** R03, R19, R20. Rules US-R04. Changes IL-H068, IL-H069, IL-H070, IL-H071, IL-H072, IL-H073, IL-H074, IL-H075 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 6 changes, a reference to a working file for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_unit` | 1995-2002 | blank | R03 na_categorical | R20 na |
| `weight_unit` | 2003-2004, 2017-2025 | blank | R03 multiplier → R19 na_categorical and divisor | R20 na |
| `weight_unit` | 2005-2016 | blank | R03 multiplier | R19 na |

## Other changes

12 of the 77 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 12. `value_history.csv` lists them.

## Still open

- The department table prints the figures for 2016 to 2020 under the word proration. We read them as the share paid and the table as cited does not say so.
- No paid share is stored for 2005 to 2015 or after 2020.
- The high cost shares for 1995 and 1996 rest on continuity.
- A release note lists early intervention in 1997 as a defect not repaired.
- The release lists no known errors for this state.
