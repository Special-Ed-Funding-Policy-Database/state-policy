# Iowa: how the values were settled

Iowa paid for special education through weighted enrollment in its school foundation plan in every year, with three levels of weights. Deficit aid ran beside it. Our first reading held no cost per pupil, stored some later weights too high and dated one weight change a year early. Later rounds added the cost per pupil and the paid shares of deficit aid. The weights of 1995 to 1997 have no record.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `IA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state school foundation plan counted special education pupils with added weights in weighted enrollment. A district with a special education deficit could be given extra spending authority. | `formula_type` Formula; `n_weight_categories` 3; `base_perpupil_amount` 3 values from 3503 to 3746; `weight_unit` na | IA-0001, IA-0002, IA-0004, IA-0005, IA-0006 | US-R07 |
| 1998-2003 | Three levels of special education weights applied in the foundation plan. In 1998 the record printed them as total weights of 1.68, 2.35 and 3.74. From 1999 they appear as 0.68, 1.35 and 2.74 added to the basic count. | `formula_type` Formula; `max_weight_value` 3.74 and 2.74; `min_weight_value` 1.68 and 0.68; `n_weight_categories` 3; `primary_weight_value` 1.68 and 0.68; `base_perpupil_amount` 6 values from 3877 to 4557; `weight_unit` multiplier; `weight_basis` total and additional | IA-0007, IA-0008, IA-0010, IA-0012, IA-0014 | IA-R01, IA-R02 |
| 2004-2025 | The same plan continued. The Level I weight rose to 0.72 and the Level II weight fell to 1.21 in 2004. The top weight stayed at 2.74. Districts with deficits could receive supplemental aid that covered a small share of the authority granted. | `formula_type` Formula; `max_weight_value` 2.74; `min_weight_value` 0.72; `n_weight_categories` 3; `primary_weight_value` 0.72; `base_perpupil_amount` 21 values from 4648 to 7826; `realized_rate_pct` 7 values from 2.10435 to 25.2, blank in other years; `weight_unit` multiplier; `weight_basis` additional | IA-0013, IA-0017, IA-0018, IA-0028, IA-0068, IA-0071, IA-0030, IA-0043 | IA-R03, IA-R04, IA-R05 |

## What changed and why

### 1. Missing value, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The amount that the weights multiply was not stored.
- **How we found it.** A final audit added it.
- **What settled it.** The state tables print the state cost per pupil for each year.
- **Rounds and evidence.** R20. Passages IA-0001, IA-0006, IA-0007, IA-0068, IA-0071. Changes IA-H016, IA-H017, IA-H018, IA-H019, IA-H020, IA-H021, IA-H022, IA-H023 and 22 more.
- **What the change log holds.** A reference to a working file for 30 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | blank | none | R20 30 values from 3503 to 7826 |

### 2. Wrong number, `min_weight_value`, `max_weight_value`, `primary_weight_value`, fiscal 2021-2024

- **What was wrong or missing.** The record gives no reason.
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Passages IA-0065, IA-0066. Changes IA-H052, IA-H056, IA-H061.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2021-2024 | 3.4 | none | R02 2.74 |
| `min_weight_value` | 2021-2024 | 0.8 | none | R02 0.72 |
| `primary_weight_value` | 2021-2024 | 0.8 | none | R02 0.72 |

### 3. Wrong year, `min_weight_value`, `primary_weight_value`, fiscal 2003

- **What was wrong or missing.** The higher Level I weight that began in 2004 had been entered a year early.
- **How we found it.** Model readers checked the year in which the weight changed.
- **What settled it.** A legislative review and a committee memo place the step from 0.68 to 0.72 in 2004.
- **Rounds and evidence.** R20. Passages IA-0013. Rules IA-R01. Changes IA-H058, IA-H063.
- **What the change log holds.** A reason in words or a quotation for 2 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2003 | 0.72 | none | R20 0.68 |
| `primary_weight_value` | 2003 | 0.72 | none | R20 0.68 |

### 4. Definition, `min_weight_value`, `max_weight_value`, `primary_weight_value`, `weight_basis`, fiscal 1998, 2000-2002

- **What was wrong or missing.** The values were taken out because no record of the year had printed them. For 2000 to 2002 the same figures were put back under a written rule. For 1998 a record was found that prints the weights as totals. The two forms describe the same weights, so the first figures were not wrong.
- **How we found it.** A search of the records for each year, then a ruling and a committee summary for 1997-98.
- **What settled it.** A department description and a legislative review bound 2000 to 2002, which are marked as inferred. The column holds the weight in the form printed and subtracts nothing.
- **Rounds and evidence.** R20, R21, R23. Passages IA-0008, IA-0012, IA-0013. Rules IA-R01, IA-R02, US-R53, US-R07, US-R43. Changes IA-H053, IA-H054, IA-H055, IA-H057, IA-H059, IA-H060, IA-H062, IA-H064 and 3 more.
- **What the change log holds.** A reason in words or a quotation for 7 changes and a standard note on how the value was checked for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1998 | 2.74 | R20 blank | R23 3.74 |
| `max_weight_value` | 2000-2002 | 2.74 | R20 blank | R21 2.74 |
| `min_weight_value` | 1998 | 0.68 | R20 blank | R23 1.68 |
| `min_weight_value` | 2000-2002 | 0.68 | R20 blank | R21 0.68 |
| `primary_weight_value` | 1998 | 0.68 | R20 blank | R23 1.68 |
| `primary_weight_value` | 2000-2002 | 0.68 | R20 blank | R21 0.68 |
| `weight_basis` | 1998 | blank | none | R23 total |
| `weight_basis` | 2000-2002 | blank | none | R21 additional |

### 5. Definition, `formula_type`, fiscal 1995-2001, 2003-2005, 2015-2019, 2025

- **What was wrong or missing.** One round wrote the label Weighted and the next returned it to Formula.
- **How we found it.** The labels were checked and a rule then merged the two classes.
- **What settled it.** The class Formula covers aid computed from pupil counts through weights.
- **Rounds and evidence.** R19, R20. Passages IA-0004, IA-0017. Rules US-R01. Changes IA-H046, IA-H047, IA-H048, IA-H049, IA-H050, IA-H051.
- **What the change log holds.** A standard note on how the value was checked for 5 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-2001, 2003-2005, 2015-2019, 2025 | Formula | R19 Weighted | R20 Formula |

### 6. Missing value, `realized_rate_pct`, fiscal 2007-2012, 2017

- **What was wrong or missing.** The share of special education deficits that state aid covered was not stored.
- **How we found it.** A legislative review table and a payment listing were read.
- **What settled it.** A 2007 legislative review prints the 2007 share, a 2013 review prints or implies the shares for 2008 to 2012 by totals, and the 2017 listing prints its proration factor. Some values are computed from rounded totals.
- **Rounds and evidence.** R21, R23, R24. Passages IA-0023, IA-0025, IA-0030, IA-0032, IA-0035, IA-0043. Rules IA-R03, IA-R04. Changes IA-H066, IA-H067, IA-H068, IA-H069, IA-H070, IA-H071, IA-H072.
- **What the change log holds.** A reason in words or a quotation for 7 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `realized_rate_pct` | 2007, 2009, 2011 | blank | none | R21 3 values from 7 to 25.2 |
| `realized_rate_pct` | 2008, 2010, 2012 | blank | none | R24 3 values from 6.3 to 10.2 |
| `realized_rate_pct` | 2017 | blank | none | R23 2.10435 |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2000-2002 | 2.74 | R20 blank | R21 2.74 |
| `min_weight_value` | 2000-2002 | 0.68 | R20 blank | R21 0.68 |
| `primary_weight_value` | 2000-2002 | 0.68 | R20 blank | R21 0.68 |
| `formula_type` | 1995-2001, 2003-2005, 2015-2019, 2025 | Formula | R19 Weighted | R20 Formula |
| `weight_unit` | 1998 | blank | R03 multiplier → R20 na | R23 multiplier |
| `weight_unit` | 2000-2002 | blank | R03 multiplier → R20 na | R21 multiplier |

## Other changes

21 of the 80 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 15, `weight_unit` 4, `weight_basis` 2. `value_history.csv` lists them.

## Still open

- No saved record prints the weights of 1995 to 1997. The count of three levels in those years follows a convention.
- The paid share of deficit aid is not found for most years.
