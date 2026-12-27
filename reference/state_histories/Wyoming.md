# Wyoming: how the values were settled

Wyoming repaid a share of the money each district spent on special education in the previous year. The share was 85 percent through 1998 and 100 percent from 2000, with a transition year in 1999 and limits in 2020 and 2021. Our first reading carried 100 percent back over the whole period. Later reading of the law changed 1995 to 1998 to 85 percent. The 1998 special session act made 1999 a fixed amount.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `WY-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1998 | The state reimbursed a share of what a district spent on special education in the previous school year. The share was 85 percent for in-state programs. In 1997-98 districts that combined programs could receive 100 percent for the combined part. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 85; `weight_unit` na | WY-0001, WY-0003, WY-0004, WY-0005 | WY-R04, WY-R05 |
| 1999 | A block grant transition law built the grant from each district total special education and transportation spending of 1996-97, divided by the 1998-99 pupil count. | `formula_type` Stipulated; `weight_unit` na | WY-0006 |  |
| 2000-2019 | The state added to the block grant 100 percent of each district special education spending of the previous year. Early in the period the law could reduce the sum when the spending share grew and added a reward for cutting spending. Separate per child payments to preschool providers appear from 2009. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `realized_rate_pct` 100, blank in other years; `weight_unit` na | WY-0007, WY-0008, WY-0009, WY-0010, WY-0011, WY-0013, WY-0014, WY-0016 | WY-R01, WY-R03 |
| 2020-2021 | The statutory rate stayed at 100 percent. The statewide total was limited to the 2019 total and districts faced their own limits. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `weight_unit` na | WY-0018, WY-0019 | WY-R02 |
| 2022-2025 | The state again paid 100 percent of the previous year spending. From 2023 the law paid it outside the block grant amount. | `formula_type` Cost reimbursement; `reimbursement_rate_pct` 100; `realized_rate_pct` 100, blank in other years; `weight_unit` na | WY-0020, WY-0021, WY-0022 | WY-R01 |

## What changed and why

### 1. Wrong number, `reimbursement_rate_pct`, fiscal 1995-1998

- **What was wrong or missing.** The 100 percent belonged to later law. For 1998 the record states that 85 percent bound through 1997-98. The 1995 to 1997 cells were first blanked because no complete chain of acts was saved, and that note did not call the earlier value false.
- **How we found it.** A later reading of the 1993 act and the 1997 act. A late review filled the three earlier years.
- **What settled it.** The 1993 act sets 85 percent of spending of the previous year and the later law kept it through 1997-98.
- **Rounds and evidence.** R20, R28. Passages WY-0001, WY-0003, WY-0005. Rules WY-R04, WY-R05. Changes WY-H039, WY-H040, WY-H046.
- **What the change log holds.** A reason in words or a quotation for 1 change, a reference to a working file for 1 change and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-1997 | 100 | R20 blank | R28 85 |
| `reimbursement_rate_pct` | 1998 | 100 | none | R20 85 |

### 2. Wrong program, `formula_type`, `reimbursement_rate_pct`, fiscal 1999

- **What was wrong or missing.** 1999 was a transition year in which the grant rested on 1996-97 spending and not on the previous year.
- **How we found it.** Two readers of the saved law and a later review.
- **What settled it.** The 1998 special session act that computes the grant from 1996-97 spending.
- **Rounds and evidence.** R19, R20. Passages WY-0006. Changes WY-H029, WY-H033, WY-H041.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1999 | Cost reimbursement | R19 Hybrid | R20 Stipulated |
| `reimbursement_rate_pct` | 1999 | 100 | none | R20 blank |

### 3. Label, `formula_type`, fiscal 2021-2024

- **What was wrong or missing.** A repayment of actual spending had been labeled a formula.
- **How we found it.** Readers of the saved law checked each year.
- **What settled it.** The law pays 100 percent of the previous year spending. In 2021 a statewide limit on the total also applied.
- **Rounds and evidence.** R19. Passages WY-0018, WY-0020, WY-0021. Changes WY-H030, WY-H031, WY-H032.
- **What the change log holds.** A standard note on how the value was checked for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2021-2024 | Formula | none | R19 Cost reimbursement |

### 4. Missing value, `reimbursement_rate_pct`, fiscal 2004-2006

- **What was wrong or missing.** The value was not wrong. It was taken out because no complete chain of session laws was saved, and it came back after a further search, under a continuity rule.
- **How we found it.** A rule that each year needs its own support and a later search.
- **What settled it.** The statute editions of 2003 and 2004 print 100 percent.
- **Rounds and evidence.** R20, R21. Passages WY-0009, WY-0010. Rules US-R11, US-R12. Changes WY-H042, WY-H043, WY-H044, WY-H045.
- **What the change log holds.** A reason in words or a quotation for 4 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2004-2006 | 100 | R20 blank | R21 100 |

### 5. Wrong column, `enrollment_cap_pct`, fiscal 2018-2020

- **What was wrong or missing.** The 100 percent repayment rate had leaked into the enrollment limit column.
- **How we found it.** A check for rates that equaled the reimbursement rate in states with no enrollment limit.
- **What settled it.** The figure was a repayment rate and not a limit on enrollment.
- **Rounds and evidence.** R08. Changes WY-H028.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2018-2020 | 100 | none | R08 blank |

### 6. Missing value, `realized_rate_pct`, fiscal 2009-2011, 2013-2019, 2023-2024

- **What was wrong or missing.** The paid share was not stored.
- **How we found it.** Searches of department guidebooks, memoranda and payment tables.
- **What settled it.** Department statements and totals that show full payment. Some years are filled between years with printed statements.
- **Rounds and evidence.** R21, R23. Passages WY-0012, WY-0016, WY-0022. Rules WY-R01, US-R53. Changes WY-H035, WY-H036, WY-H037, WY-H038.
- **What the change log holds.** A reason in words or a quotation for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2009-2011, 2013-2019 | blank | none | R23 100 |
| `realized_rate_pct` | 2023-2024 | blank | none | R21 100 |

### 7. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** A state that repays spending has no weight categories. The reason for the change is not recorded.
- **How we found it.** Not recorded
- **What settled it.** Not recorded. Our reading is that no pupil schedule exists under repayment of spending.
- **Rounds and evidence.** R02. Changes WY-H034.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2004-2006 | 100 | R20 blank | R21 100 |

## Other changes

39 of the 58 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 27, `weight_unit` 12. `value_history.csv` lists them.

## Still open

- No paid share is stored for 1995 to 1998, 2000 to 2008, 2012, 2022 and 2025.
- The paid shares of 2009 to 2011 and 2013 to 2016 are filled between years with printed statements and not from an annual record for each year.
- No paid share is stored for 2020 and 2021 because it differed by district.
- The 1996 and 1997 rates rest on documents on both sides of those years.
- The release lists no known errors for this state.
