# Connecticut: how the values were settled

Connecticut repaid district special education costs, and paid excess cost above a multiple of the district average. Until 2002, and again in 2006 and 2007, another cost grant with district rates was the main program. Our first reading called most years Formula and held 100 percent as the share of the main program. Later rounds relabelled the years, entered the threshold multiples, state shares and paid shares, and emptied that share.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `CT-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995 | The state reimbursed part of districts' special education costs on a sliding scale of 10 to 70 percent. It also paid the whole cost of a pupil above five times the district's average cost per pupil, and the excess cost of state agency placements. | `formula_type` Cost reimbursement; `cost_threshold_multiplier` 5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | CT-0002, CT-0003, CT-0004, CT-0006 | CT-R03, CT-R09, CT-R10 |
| 1996-2002 | A supplemental district grant for special education costs was the main program. It paid each town a share set by its base aid ratio, within an appropriation that was $11,500,000 in 1997 to 2000. Costs above five times the district average were paid as excess cost. | `formula_type` Cost reimbursement; `cost_threshold_multiplier` 5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | CT-0009, CT-0011, CT-0015, CT-0022, CT-0024 | CT-R03, CT-R04, US-R12 |
| 2003-2005 | The supplemental grant was not funded. The excess cost grant above five times the district average was the main program, and its payments were cut when the appropriation fell short. | `formula_type` High-cost reimbursement; `cost_threshold_multiplier` 5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `realized_rate_pct` 83.7, blank in other years; `weight_unit` na | CT-0016, CT-0024, CT-0025, CT-0027 | CT-R03, CT-R05 |
| 2006-2007 | The threshold fell to four and a half times the district average. The supplemental district grant was funded again and was treated as the main program. | `formula_type` Cost reimbursement; `cost_threshold_multiplier` 4.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | CT-0032, CT-0033, CT-0036 | CT-R03, CT-R04 |
| 2008-2022 | The excess cost grant paid costs above four and a half times the district average, reduced to fit the appropriation. | `formula_type` High-cost reimbursement; `cost_threshold_multiplier` 4.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `realized_rate_pct` 3 values from 71 to 100, blank in other years; `weight_unit` na | CT-0028, CT-0033, CT-0037, CT-0024, CT-0051, CT-0053, CT-0055 | CT-R05, CT-R06 |
| 2023-2025 | The excess cost grant continued. When the appropriation fell short, towns received 91, 88 or 85 percent of eligible excess cost by town rank, followed by a proportional cut. | `formula_type` High-cost reimbursement; `cost_threshold_multiplier` 4.5; `secondary_rate_pct` 100; `high_cost_rate_pct` 100; `weight_unit` na | CT-0057, CT-0011, CT-0061 | CT-R01, CT-R02 |

## What changed and why

### 1. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes CT-H050.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

### 2. Label, `formula_type`, fiscal 1996-2025

- **What was wrong or missing.** The label Formula did not describe aid that repaid cost above a threshold. An interim label of Hybrid was used for four years.
- **How we found it.** Model readers checked the label of each year.
- **What settled it.** The excess cost grant pays cost above a multiple of the district's average cost per pupil. Later rounds changed 1996 to 2002 and 2006 to 2007 to Cost reimbursement, because the district grant is the main program of those years.
- **Rounds and evidence.** R19, R20. Passages CT-0016, CT-0033. Rules US-R02. Changes CT-H035, CT-H036, CT-H037, CT-H038, CT-H039, CT-H040, CT-H041.
- **What the change log holds.** A standard note on how the value was checked for 6 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1996 | Formula | R19 Hybrid → R20 High-cost reimbursement | R24 Cost reimbursement |
| `formula_type` | 1997-2000 | Formula | R19 High-cost reimbursement | R21 Cost reimbursement |
| `formula_type` | 2001 | Formula | R19 High-cost reimbursement | R24 Cost reimbursement |
| `formula_type` | 2002 | Formula | R19 High-cost reimbursement | R25 Cost reimbursement |
| `formula_type` | 2003-2005, 2008, 2010-2025 | Formula and Cost reimbursement | none | R19 High-cost reimbursement |
| `formula_type` | 2006-2007 | Formula | R19 Hybrid → R20 High-cost reimbursement | R25 Cost reimbursement |
| `formula_type` | 2009 | Formula | R19 Hybrid | R20 High-cost reimbursement |

### 3. Wrong program, `formula_type`, fiscal 1995-2002, 2006-2007

- **What was wrong or missing.** For 1995 the label was Formula, although the main program repaid part of district costs on a sliding scale. For 1996 to 2002 and 2006 to 2007 the label was High-cost reimbursement. It rested on the excess cost grant and missed the main program of these years, which repaid district costs.
- **How we found it.** Funding records for the supplemental grant and the 1995 sliding scale were read in later passes.
- **What settled it.** In 1995 the sliding scale grant was the main program. In 1996 to 2002 and 2006 to 2007 the supplemental district grant was the main program and the excess cost grant was a side program.
- **Rounds and evidence.** R19, R21, R24, R25. Passages CT-0002, CT-0009, CT-0015. Rules CT-R03, CT-R04, US-R34, US-R02. Changes CT-H034, CT-H042, CT-H043, CT-H044.
- **What the change log holds.** A reason in words or a quotation for 1 change and a standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995 | Formula | none | R19 Cost reimbursement |
| `formula_type` | 1996 | Formula | R19 Hybrid → R20 High-cost reimbursement | R24 Cost reimbursement |
| `formula_type` | 1997-2000 | Formula | R19 High-cost reimbursement | R21 Cost reimbursement |
| `formula_type` | 2001 | Formula | R19 High-cost reimbursement | R24 Cost reimbursement |
| `formula_type` | 2002 | Formula | R19 High-cost reimbursement | R25 Cost reimbursement |
| `formula_type` | 2006-2007 | Formula | R19 Hybrid → R20 High-cost reimbursement | R25 Cost reimbursement |

### 4. Missing value, `cost_threshold_multiplier`, fiscal 1995-2025

- **What was wrong or missing.** The multiple of district average cost that starts excess cost aid was not stored. For 1995 the column was first ruled not to apply.
- **How we found it.** The statute was read, and an audit added 1995.
- **What settled it.** The statute prints the multiple in force in each year.
- **Rounds and evidence.** R20, R21, R26. Passages CT-0004, CT-0013, CT-0022, CT-0033, CT-0056. Rules CT-R09, US-R13, US-R55. Changes CT-H026, CT-H027, CT-H028, CT-H029, CT-H030, CT-H031, CT-H032, CT-H033.
- **What the change log holds.** A reason in words or a quotation for 7 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `cost_threshold_multiplier` | 1995 | blank | none | R26 5 |
| `cost_threshold_multiplier` | 1996-2017, 2021-2024 | blank | none | R21 5 and 4.5 |
| `cost_threshold_multiplier` | 2018-2020, 2025 | blank | none | R20 4.5 |

### 5. Missing value, `high_cost_rate_pct`, fiscal 1995-2017, 2021-2024

- **What was wrong or missing.** The nominal state share of cost above the threshold was not stored.
- **How we found it.** The statute was read, and an audit added 1995.
- **What settled it.** The state pays the whole excess within the appropriation. Cuts for a short appropriation are not put in this column.
- **Rounds and evidence.** R21, R26. Passages CT-0004, CT-0008, CT-0057. Rules CT-R01, CT-R10, US-R12. Changes CT-H045, CT-H046, CT-H047, CT-H048, CT-H049.
- **What the change log holds.** A reason in words or a quotation for 4 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `high_cost_rate_pct` | 1995 | blank | none | R26 100 |
| `high_cost_rate_pct` | 1996-2017, 2021-2024 | blank | none | R21 100 |

### 6. Missing value, `secondary_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The state share for placements made by state agencies was not stored in this column.
- **How we found it.** The statute and public acts were read.
- **What settled it.** The state pays the whole cost of such a placement above the district's basic contribution.
- **Rounds and evidence.** R21, R24, R25. Passages CT-0006, CT-0011, CT-0018. Rules CT-R07, CT-R08. Changes CT-H059, CT-H060, CT-H061, CT-H062, CT-H063, CT-H064, CT-H065.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995, 1999-2025 | blank | none | R21 100 |
| `secondary_rate_pct` | 1996 | blank | none | R24 100 |
| `secondary_rate_pct` | 1997-1998 | blank | none | R25 100 |

### 7. Wrong column, `reimbursement_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The 100 percent share of excess cost had been stored as the share of the main program. The main program paid a district rate or paid only above a threshold.
- **How we found it.** A sweep of which columns apply.
- **What settled it.** The share of high cost aid belongs in the high cost column, and a share that differs by district leaves this column blank.
- **Rounds and evidence.** R20, R21. Passages CT-0002, CT-0057. Rules US-R11, US-R12, US-R24, CT-R04. Changes CT-H056, CT-H057, CT-H058.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995 | 100 | none | R20 blank |
| `reimbursement_rate_pct` | 1996-2025 | 100 | none | R21 blank |

### 8. Missing value, `realized_rate_pct`, fiscal 2002-2003, 2008-2009, 2020-2022

- **What was wrong or missing.** The share of excess cost that the state actually paid was not stored. The 2002 figure was then removed because another program with town rates was the main one that year.
- **How we found it.** The education department's table of grants and its 2024 fiscal update were read.
- **What settled it.** The table says the grant was fully funded in 2008 and 2009 and shows the cut in 2003. The update prints the shares of 2020 to 2022.
- **Rounds and evidence.** R23, R25. Passages CT-0024, CT-0051, CT-0053, CT-0055. Rules CT-R03, CT-R05, CT-R06. Changes CT-H051, CT-H052, CT-H053, CT-H054, CT-H055.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2002 | blank | R23 100 | R25 blank |
| `realized_rate_pct` | 2003, 2008-2009 | blank | none | R23 83.7 and 100 |
| `realized_rate_pct` | 2020-2022 | blank | none | R25 71 and 80 |

## Other changes

30 of the 70 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 25, `weight_unit` 5. `value_history.csv` lists them.

## Still open

- The paid share of excess cost is not found for 2004 to 2005 and 2010 to 2019.
- Funding of the supplemental district grant from 2008 is unknown.
- Known gaps concern aid for the school for the deaf in some years and aid for blind children in 2018 to 2020.
