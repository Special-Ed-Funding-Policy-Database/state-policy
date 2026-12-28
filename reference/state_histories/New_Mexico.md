# New Mexico: how the values were settled

New Mexico paid for special education through program units in its state equalization formula, with factors by class of program. Our first reading carried one 2025 unit value and the factors of the 1997 law over earlier years, and held a home school factor as the 2025 weight. Later rounds entered the annual unit values, read the older statute for 1995 to 1997 and changed how entries are counted. The reading ended with a mild factor of 0.7 on a unit value of 6,553.75 dollars in 2025 and of 1.9 for 1995 to 1997.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `NM-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-1997 | The state equalization formula added program units for special education. Class A and B programs earned 20 units for each approved program. Members in class C and D programs counted at factors of 1.9 and 3.5. | `formula_type` Formula; `max_weight_value` 3.5; `min_weight_value` 1.9; `n_weight_categories` 2; `primary_weight_value` 1.9; `base_perpupil_amount` 3 values from 2029 to 2149.11; `weight_unit` multiplier; `weight_basis` total | NM-0002, NM-0004, NM-0157 | US-R06 |
| 1998-2025 | A 1997 law added units for members in special education classes at factors of 0.7 for class A and B, 1.0 for class C and 2.0 for class D, on top of regular membership. Ancillary staff and young children earned further units. | `formula_type` Formula; `max_weight_value` 2; `min_weight_value` 0.7; `n_weight_categories` 3; `primary_weight_value` 0.7; `base_perpupil_amount` 28 values from 2175 to 6553.75; `weight_unit` multiplier; `weight_basis` additional | NM-0022, NM-0023, NM-0029, NM-0152 | US-R05, US-R28 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** One placeholder for 2025 stood in every year.
- **How we found it.** The change log records the replacement and not how the fault was found.
- **What settled it.** The official final program unit value of each year.
- **Rounds and evidence.** R12. Passages NM-0007, NM-0030, NM-0152. Changes NM-H011, NM-H012, NM-H013, NM-H014, NM-H015, NM-H016, NM-H017, NM-H018 and 23 more.
- **What the change log holds.** Nothing for 31 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2025 | 6553.73 | none | R12 31 values from 2029 to 6553.75 |

### 2. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** The stored 0.25 was not the factor for class A and B programs. A later note on a related amount calls 0.25 the home school factor.
- **How we found it.** A first cleaning round. The reason was recorded later with a related amount.
- **What settled it.** The law multiplies members in class A and B programs by 0.7.
- **Rounds and evidence.** R02. Passages NM-0022, NM-0140. Changes NM-H050, NM-H063.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2025 | 0.25 | none | R02 0.7 |
| `primary_weight_value` | 2025 | 0.25 | none | R02 0.7 |

### 3. Wrong unit, `max_weight_value`, `min_weight_value`, `primary_weight_value`, `weight_basis`, fiscal 1995-1997

- **What was wrong or missing.** The first figures came from a law that was not yet in force. The factor 20 for class A and B multiplied approved programs and not pupils. The mild weight was then left blank and later the factor of the class C programs was entered as the mild weight.
- **How we found it.** A historical compilation of the statute gave the older factors. A later review saw the unit of the factor 20.
- **What settled it.** The older statute multiplies class C membership by 1.9 and class D membership by 3.5, and counts class A and B by program.
- **Rounds and evidence.** R06, R12, R21. Passages NM-0002, NM-0004, NM-0157. Rules US-R06, US-R07. Changes NM-H047, NM-H048, NM-H049, NM-H051, NM-H052, NM-H064, NM-H065, NM-H066 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-1996 | 2 | R06 20 | R12 3.5 |
| `max_weight_value` | 1997 | 2 | none | R12 3.5 |
| `min_weight_value` | 1995-1996 | 0.7 | none | R06 1.9 |
| `min_weight_value` | 1997 | 0.7 | none | R12 1.9 |
| `primary_weight_value` | 1995-1996 | 0.7 | R06 20 → R12 blank | R21 1.9 |
| `primary_weight_value` | 1997 | 0.7 | R12 blank | R21 1.9 |
| `weight_basis` | 1995-1997 | blank | none | R21 total |

### 4. Definition, `n_weight_categories`, fiscal 1995-2025

- **What was wrong or missing.** One reading that we accepted counted classes A and B apart and added ancillary staff. The count now takes each printed factor once and leaves out children below school age. The record files the last step as a change of definition.
- **How we found it.** An intake of findings in May 2026 and later rules on counting.
- **What settled it.** One factor covers class A and B. Entries for children below school age are separate programs. The rule on pupil schedules does not count ancillary ratios, so the ancillary staff factor left the count. For 1995 to 1997 the class A and B factor counted approved programs and not pupils, so it does not count.
- **Rounds and evidence.** R06, R12, R21. Passages NM-0022, NM-0023, NM-0029. Rules US-R05, US-R28, US-R45, US-R44. Changes NM-H053, NM-H054, NM-H055, NM-H056, NM-H057, NM-H058, NM-H059, NM-H060 and 2 more.
- **What the change log holds.** A reason in words or a quotation for 6 changes and nothing for 4 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996, 1998-2025 | 3 and 4 | R06 5 and 6 | R21 2 and 3 |
| `n_weight_categories` | 1997 | 3 | R06 6 → R12 5 | R21 2 |

### 5. Unsupported value removed, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The figure was 0.25 times a wrong static unit value and no document prints it.
- **How we found it.** A review of the unit value series.
- **What settled it.** No amount for special education is published for the year.
- **Rounds and evidence.** R12. Changes NM-H068.
- **What the change log holds.** Nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `sped_perpupil_amount` | 2025 | 1638.4325 | none | R12 blank |

### 6. Definition, `formula_type`, fiscal 1995-2025

- **What was wrong or missing.** Nothing in the law was misread. One round tried two other labels and two later rounds returned to one name under a convention on program units.
- **How we found it.** A check of each cell and then a convention on channels.
- **What settled it.** The program counts and the membership factors are terms of one formula.
- **Rounds and evidence.** R19, R20, R21. Passages NM-0029. Rules US-R02, US-R39. Changes NM-H042, NM-H043, NM-H044, NM-H045, NM-H046.
- **What the change log holds.** A reason in words or a quotation for 1 change, a standard note on how the value was checked for 3 changes and a reference to a working file for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 1995-1997 | Formula | R19 Hybrid | R21 Formula |
| `formula_type` | 1998-2025 | Formula | R19 Weighted | R20 Formula |

## Values that were left and stored again

In these years a value was replaced and a later round stored it again.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1998-2018 | 3 | R06 6 | R21 3 |
| `formula_type` | 1995-1997 | Formula | R19 Hybrid | R21 Formula |
| `formula_type` | 1998-2025 | Formula | R19 Weighted | R20 Formula |

## Other changes

12 of the 71 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 10, `weight_basis` 1, `weight_unit` 1. `value_history.csv` lists them.

## Still open

- Release 1.2.10 also lists two program rows, for 2018 and 2025, flagged unclear or not funded although a saved line prints an amount.
- Whether ancillary staff units belong in the count of entries was once disputed between two readings.
- The 1995 to 1997 readings rest on a compilation of the older statute and on a convention for the year.

## Errors and open questions listed after the release

Open. The page shows the item struck out. Some of the seven models could not decide whether the item was funded in both years. The earlier fiscal 2008 and 2009 rows relied on a two-year spending window. The funding flag stays yes.

Open. The fiscal 2014 row cited the later payment order. The governor vetoed the 2014 order to pay without conditions. The 2013 act still authorized $10 million for fiscal 2014 if the department certified the need and obtained Board of Finance approval. We do not know whether the money was paid. The funding flag stays yes.
