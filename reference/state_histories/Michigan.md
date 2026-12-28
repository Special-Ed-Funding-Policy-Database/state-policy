# Michigan: how the values were settled

Michigan repaid part of approved special education cost and equalized special education millages. From 1998 the repaid share was 28.6138 percent. Our first reading held the regular foundation allowance as a base in every year and a few percent values in the wrong columns. Later rounds removed them, set the share, added the full payment for certain placements and labelled every year Hybrid.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `MI-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state repaid part of approved special education cost. The share was set by the amount appropriated and could not exceed 75 percent. It paid all added cost for certain pupils placed by courts or state agencies and in institutions. It also equalized intermediate district special education millages by an amount per pupil in total membership. | `formula_type` Hybrid; `secondary_rate_pct` 100; `weight_unit` na | MI-0003, MI-0004, MI-0005, MI-0006, MI-0012, MI-0020 | MI-R01, US-R02 |
| 1998-2022 | The state repaid 28.6138 percent of approved special education cost and 70.4165 percent of transportation cost, with the foundation allowance credited first. The millage equalization and full payment for certain placements continued. | `formula_type` Hybrid; `reimbursement_rate_pct` 28.6138; `secondary_rate_pct` 100; `weight_unit` na | MI-0024, MI-0039, MI-0076, MI-0209, MI-0228, MI-0244 | MI-R01, US-R12 |
| 2023-2025 | The same share of approved cost applied. In 2023 the credit of the foundation allowance fell short in every local district with approved cost, and it ended from 2024. | `formula_type` Hybrid; `reimbursement_rate_pct` 28.6138; `secondary_rate_pct` 100; `weight_unit` na | MI-0258, MI-0270, MI-0283, MI-0228 | MI-R01 |

## What changed and why

### 1. Wrong column, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The regular per pupil foundation allowance stood as a special education base, and one figure was used for every year.
- **How we found it.** Model readers checked the stored base against the statute for 1998 to 2025. The 1995 to 1997 values were removed by a ledger entry that gives no reason.
- **What settled it.** The state paid a share of approved cost. No special education weight multiplied the foundation allowance.
- **Rounds and evidence.** R20. Passages MI-0024, MI-0270. Rules US-R08. Changes MI-H012, MI-H013, MI-H014, MI-H015, MI-H016.
- **What the change log holds.** A reason in words or a quotation for 3 changes, a standard note on how the value was checked for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 9608 | none | R20 blank |

### 2. Wrong column, `enrollment_cap_pct`, `high_cost_rate_pct`, fiscal 2021-2024

- **What was wrong or missing.** A reimbursement value stood in percent columns that the type of formula does not use.
- **How we found it.** A review of the percent columns.
- **What settled it.** The formula had no cap on the pupil share and no high cost share.
- **Rounds and evidence.** R08. Passages MI-0244. Changes MI-H017, MI-H028.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `enrollment_cap_pct` | 2021-2024 | 75 | none | R08 blank |
| `high_cost_rate_pct` | 2021-2024 | 75 | none | R08 blank |

### 3. Wrong number, `reimbursement_rate_pct`, fiscal 2021-2024

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** The statute pays 28.6138 percent of approved cost.
- **Rounds and evidence.** R02. Passages MI-0222, MI-0244, MI-0258, MI-0270. Changes MI-H030.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 2021-2024 | 75 | none | R02 28.6138 |

### 4. Wrong number, `reimbursement_rate_pct`, fiscal 1998-2017

- **What was wrong or missing.** The stored share was 28.6. The act prints 28.6138. The change rows do not say why 28.6 was stored.
- **How we found it.** A final audit compared the value with the act.
- **What settled it.** The 1997 act prints 28.6138 percent from 1998.
- **Rounds and evidence.** R20. Passages MI-0024. Changes MI-H032, MI-H033.
- **What the change log holds.** A reason in words or a quotation for 1 change and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1998-2017 | 28.6 | none | R20 28.6138 |

### 5. Unsupported value removed, `reimbursement_rate_pct`, fiscal 1995-1997

- **What was wrong or missing.** The record gives no reason. The acts of these years set a ceiling of 75 percent and tie the share to the appropriation.
- **How we found it.** A final audit.
- **What settled it.** Not recorded
- **Rounds and evidence.** R20. Passages MI-0006, MI-0012, MI-0020. Changes MI-H031.
- **What the change log holds.** A reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `reimbursement_rate_pct` | 1995-1997 | 28.6 | none | R20 blank |

### 6. Missing value, `secondary_rate_pct`, fiscal 1995-2025

- **What was wrong or missing.** The full state payment for certain placed pupils was not stored.
- **How we found it.** A search of the school aid acts.
- **What settled it.** Section 53 and later section 53a pay 100 percent of approved cost for these pupils. In later years the foundation allowance is subtracted first.
- **Rounds and evidence.** R21. Passages MI-0005, MI-0228. Rules US-R11, US-R12. Changes MI-H034.
- **What the change log holds.** A reason in words or a quotation for 1 change.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `secondary_rate_pct` | 1995-2025 | blank | none | R21 100 |

### 7. Unsupported value removed, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes MI-H029.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-2025 | 0 | none | R02 blank |

### 8. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** The label counted only the repayment of cost and left out the millage equalization, which is also part of the main program. For 2021 to 2024 the label had been Formula.
- **How we found it.** Model readers checked each year and a rule on main programs then settled 1995 to 1997.
- **What settled it.** A payment per pupil in total membership is a main program of its own class. With cost repayment this makes two classes.
- **Rounds and evidence.** R19, R20, R21. Passages MI-0003, MI-0006, MI-0024. Rules MI-R01, US-R27, US-R02. Changes MI-H018, MI-H019, MI-H020, MI-H021, MI-H022, MI-H023, MI-H024, MI-H025 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 8 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1997 | Reimbursement | R20 Cost reimbursement | R21 Hybrid |
| `formula_type` | 1998-2025 | Reimbursement or Cost reimbursement or Formula | none | R19 Hybrid |

## Other changes

18 of the 41 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 11, `weight_unit` 7. `value_history.csv` lists them.

## Still open

- District counts show that many districts fell short of the share in several of those years.
- The paid share of 1995 to 1997 is not confirmed.
- The paid rate is not found for any year.
- A known defect concerns a 2020 support program.

## Errors and open questions listed after the release

Open. The act of 2003 repeals the section effective October 1, 2003, the first day of fiscal 2004. Six of the seven models read the program as not funded and one could not decide. We change a value only when all seven agree, so the flag stays. The earlier row used a two-year appropriation for the autism center.
