# Kansas: how the values were settled

Kansas paid special education mainly by the number of full time equivalent special teachers, with 80 percent reimbursement of travel and transportation and a catastrophic aid for very costly pupils. Our first reading held base amounts, percentages and weight fields that did not fit this system, and labels of cost reimbursement or formula. Later rounds removed those figures, entered the travel and catastrophic shares and relabelled every year as hybrid.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `KS-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state reimbursed 80 percent of special teacher travel and of pupil transportation and distributed the rest of the appropriation by special teachers. A 1992 ratio clause limited the teachers counted by the number of exceptional children. | `formula_type` Hybrid; `secondary_rate_pct` 80; `weight_unit` na | KS-0001, KS-0005 | KS-R03 |
| 1996-1999 | The state reimbursed 80 percent of travel and transportation and distributed the remaining appropriation by full time equivalent special teachers. A catastrophic aid paid 75 percent of a pupil's cost above 25000 dollars, documented for 1997. | `formula_type` Hybrid; `high_cost_threshold` 25000, blank in other years; `secondary_rate_pct` 80; `high_cost_rate_pct` 75, blank in other years; `weight_unit` na | KS-0001, KS-0005, KS-0006 | KS-R01, KS-R03 |
| 2000-2011 | The same structure continued under the 1999 law, which added related services. A catastrophic aid ran in 2004-2009 but its terms are not found. | `formula_type` Hybrid; `secondary_rate_pct` 80; `weight_unit` na | KS-0002, KS-0008, KS-0009 | KS-R03 |
| 2012-2024 | Special teacher aid and travel reimbursements continued. Catastrophic aid paid 75 percent of cost above a threshold tied to the aid per special teacher. | `formula_type` Hybrid; `secondary_rate_pct` 80; `high_cost_rate_pct` 75; `weight_unit` na | KS-0009, KS-0016, KS-0022 | KS-R03 |
| 2025 | The same aid continued and a direct local contribution entitlement was added, based on a district's full time equivalent enrollment of exceptional children. | `formula_type` Hybrid; `secondary_rate_pct` 80; `high_cost_rate_pct` 75; `weight_unit` na | KS-0040, KS-0042, KS-0043, KS-0044 | KS-R03 |

## What changed and why

### 1. Unsupported value removed, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The figures were not a per pupil base that a weight multiplies. The state has no weights.
- **How we found it.** A review of units in the base column.
- **What settled it.** A rule removed base values below 1000 or above 25000 dollars and held that only weighted systems have a base.
- **Rounds and evidence.** R07. Changes KS-H016, KS-H017.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 28250 and 601 | none | R07 blank |

### 2. Wrong column, `census_pct`, fiscal 2018-2020

- **What was wrong or missing.** The figure was a reimbursement value placed in a share column that the state's system does not use.
- **How we found it.** A review of percent columns.
- **What settled it.** The state does not distribute special education aid by a census share.
- **Rounds and evidence.** R08. Changes KS-H018.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `census_pct` | 2018-2020 | 75 | none | R08 blank |

### 3. Unsupported value removed, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The record describes 92 percent as a funding target. The note of the change does not state why it was removed.
- **How we found it.** Not recorded
- **What settled it.** Our reading is that the main aid is distributed by special teachers and is not a rate of cost reimbursement.
- **Rounds and evidence.** R20. Passages KS-0009. Changes KS-H039.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-2025 | 92 | none | R20 blank |

### 4. Wrong number, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The state has no pupil schedule. A count of 1 appeared in three years and no other.
- **How we found it.** Later reviews of the counting rules.
- **What settled it.** The main aids are teacher aid and cost reimbursement.
- **Rounds and evidence.** R02, R20, R21. Rules US-R05, US-R23. Changes KS-H033, KS-H034, KS-H035, KS-H036.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2014, 2018-2025 | 0 | none | R02 blank |
| `n_weight_categories` | 2015 | 0 | R02 1 | R21 blank |
| `n_weight_categories` | 2016-2017 | 0 | R02 1 | R20 blank |

### 5. Missing value, `secondary_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The values were empty.
- **How we found it.** Later searches of the session laws and agency records.
- **What settled it.** The law reimburses 80 percent of pupil transportation cost.
- **Rounds and evidence.** R20, R21. Passages KS-0002, KS-0013, KS-0023, KS-0028, KS-0029. Rules KS-R01, KS-R03. Changes KS-H040, KS-H041, KS-H042, KS-H043.
- **What the change log holds.** A reason in words or a quotation for 2 changes and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-1997, 2007-2025 | blank | none | R20 80 |
| `secondary_rate_pct` | 1998-2006 | blank | none | R21 80 |

### 6. Missing value, `high_cost_rate_pct`, `high_cost_threshold`, fiscal 1997, 2012-2025

- **What was wrong or missing.** The values were empty.
- **How we found it.** Later searches of the statute, agency guides and an audit report.
- **What settled it.** The law and the agency pay 75 percent of cost above the threshold. An audit report of 1999 gives the 25000 dollar figure for 1997.
- **Rounds and evidence.** R21, R25. Passages KS-0006, KS-0016, KS-0022. Changes KS-H029, KS-H030, KS-H031, KS-H032.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 1997 | blank | none | R25 75 |
| `high_cost_rate_pct` | 2012-2025 | blank | none | R21 75 |
| `high_cost_threshold` | 1997 | blank | none | R25 25000 |

### 7. Unsupported value removed, `realized_rate_pct`, fiscal 2023

- **What was wrong or missing.** The record ties 80 percent to transportation and not to the program that the column covers. It was entered and then removed.
- **How we found it.** A later review of the evidence for the entry.
- **What settled it.** No saved record gives the paid share of the selected program.
- **Rounds and evidence.** R24, R26. Passages KS-0030, KS-0031. Rules KS-R02, KS-R04. Changes KS-H037, KS-H038.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2023 | blank | R24 80 | R26 blank |

### 8. Label, `formula_type`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** The labels did not describe teacher aid together with travel reimbursements and showed a weight unit where no weight exists. Some years passed through a categorical label.
- **How we found it.** Two readers checked the year cells and later reviews settled the labelling rules.
- **What settled it.** Teacher aid and travel reimbursements are both main parts in every year.
- **Rounds and evidence.** R19, R20, R21. Passages KS-0001, KS-0005, KS-0009, KS-0043. Rules US-R34. Changes KS-H019, KS-H020, KS-H021, KS-H022, KS-H023, KS-H024, KS-H025, KS-H026 and 10 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes, a standard note on how the value was checked for 12 changes and a reference to a working file for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Cost reimbursement | none | R21 Hybrid |
| `formula_type` | 1996-2013, 2018-2025 | Cost reimbursement and Formula | none | R19 Hybrid |
| `formula_type` | 2014, 2016 | Cost reimbursement and Formula | R19 Categorical | R21 Hybrid |
| `formula_type` | 2015, 2017 | Formula | R19 Categorical | R20 Hybrid |
| `weight_unit` | 1995 | blank | R03 multiplier | R20 na |
| `weight_unit` | 1996-2013, 2018-2025 | blank | R03 multiplier | R19 na |
| `weight_unit` | 2014-2017 | blank | R03 multiplier → R19 na_categorical | R20 na |

## Other changes

16 of the 52 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 15, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- The catastrophic aid terms for 2004-2009 are not found.
- No paid rate is found for any year.
