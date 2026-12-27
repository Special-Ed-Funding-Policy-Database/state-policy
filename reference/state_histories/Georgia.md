# Georgia: how the values were settled

Georgia paid through its basic education formula for the whole period. Each special education category had a program weight that multiplied a base cost per pupil set in the yearly budget act, and small separate grants ran beside it. Our first reading held one base figure for all years and largely one set of weights that match those printed for 2014. A July 2026 review entered a base that changed by period, and October 2026 work read the acts and the department weight sheets year by year.

This account follows the stored values from the first version of March 2026 to the release. `value_history.csv` lists every change and `correction_rounds.csv` describes the rounds. A program prints the stored values in the tables below from those records. AI models wrote the causes from the change log, the project log, the law and the rules, and other models checked each one against them. Where no record states a cause, the text says that it is not recorded or that it is our reading. The passages (such as `GA-0001`) are rows of `data/law_text.csv` and the rules are rows of `coding_rules.csv`.

## What the state paid

| Fiscal years | How the state paid | Values in the release | Passages | Rules |
|---|---|---|---|---|
| 1995-2002 | Weights multiplied the base unit cost for each full-time equivalent pupil in a category. The budget act also named small grants such as tuition for pupils with several disabilities. There were four disability categories in 1995 and 1996 and five from 1997. | `formula_type` Formula; `max_weight_value` 5 values from 5.319 to 5.6338; `min_weight_value` 5 values from 2.27 to 2.3561; `n_weight_categories` 4 and 5; `primary_weight_value` 5 values from 3.307 to 3.4857; `base_perpupil_amount` 8 values from 1689.75 to 2285.76; `weight_unit` multiplier; `weight_basis` total | GA-0003, GA-0005, GA-0007, GA-0008, GA-0010, GA-0013, GA-0027 | GA-R02, US-R43, US-R10 |
| 2003-2005 | The same formula continued. | `formula_type` Formula; `max_weight_value` 5.6253; `min_weight_value` 2.3409; `n_weight_categories` 5; `primary_weight_value` 3.4778; `base_perpupil_amount` 3 values from 2334.03 to 2380.31; `weight_unit` multiplier; `weight_basis` total | GA-0046, GA-0049, GA-0053 | US-R10 |
| 2006-2014 | The weighted formula continued. The release also lists repayment of approved district costs beside it, for example for private residential placements. | `formula_type` Formula; `max_weight_value` 7 values from 5.7294 to 5.8308; `min_weight_value` 7 values from 2.3706 to 2.3975; `n_weight_categories` 5; `primary_weight_value` 7 values from 3.5356 to 3.5944; `base_perpupil_amount` 8 values from 2429.42 to 2744.8; `weight_unit` multiplier; `weight_basis` total | GA-0058, GA-0060, GA-0068, GA-0076, GA-0087, GA-0110, GA-0117, GA-0118 | GA-R01, US-R43 |
| 2015-2021 | The same structure continued. | `formula_type` Formula; `max_weight_value` 6 values from 5.7555 to 5.8658; `min_weight_value` 6 values from 2.381 to 2.4104; `n_weight_categories` 5; `primary_weight_value` 6 values from 3.552 to 3.6158; `base_perpupil_amount` 6 values from 2443.99 to 2815.26; `weight_unit` multiplier; `weight_basis` total | GA-0150, GA-0159, GA-0163 | US-R43, US-R07 |
| 2022-2024 | The same structure continued. | `formula_type` Formula; `max_weight_value` 3 values from 5.8684 to 5.9696; `min_weight_value` 3 values from 2.4111 to 2.4651; `n_weight_categories` 5; `primary_weight_value` 3 values from 3.6173 to 3.6913; `base_perpupil_amount` 3 values from 2789.65 to 3022.47; `weight_unit` multiplier; `weight_basis` total | GA-0170, GA-0172, GA-0178 | US-R43, US-R07 |
| 2025 | The same structure continued under the 2024 law. | `formula_type` Formula; `max_weight_value` 6.0106; `min_weight_value` 2.4763; `n_weight_categories` 5; `primary_weight_value` 3.7151; `base_perpupil_amount` 3191.66; `weight_unit` multiplier; `weight_basis` total | GA-0186, GA-0192 | US-R43 |

## What changed and why

### 1. Wrong year, `base_perpupil_amount`, fiscal 1995-2025

- **What was wrong or missing.** The base of one late year, 2024, stood in all 31 years although the law set a new base over time.
- **How we found it.** A July 2026 review of what a district collects for one more mild pupil.
- **What settled it.** The base unit cost in the budget acts. Some years were verified and the others carried the nearest verified figure forward.
- **Rounds and evidence.** R09. Changes GA-H014, GA-H015, GA-H016, GA-H017, GA-H018, GA-H019, GA-H020.
- **What the change log holds.** Nothing for 7 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2008, 2010-2014, 2016-2018, 2020-2021, 2023 | 3022 | R09 5 values from 2038.74 to 2789.65 | R20 23 values from 1689.75 to 2897.26 |
| `base_perpupil_amount` | 2009, 2015, 2019, 2022, 2024-2025 | 3022 | none | R09 6 values from 2443.99 to 3191.66 |

### 2. Wrong year, `base_perpupil_amount`, fiscal 1995-2008, 2010-2014, 2016-2018, 2020-2021, 2023

- **What was wrong or missing.** A figure verified for one year stood in for neighbouring years.
- **How we found it.** Each year was read against its own budget act.
- **What settled it.** The act that governed payment for the year, with amending acts over original ones. For 2006 the saved text damaged the digits and the page image gave 2,429.42.
- **Rounds and evidence.** R20. Passages GA-0008, GA-0013, GA-0019, GA-0027, GA-0058, GA-0068, GA-0076. Rules GA-R01, US-R10. Changes GA-H021, GA-H022, GA-H023, GA-H024, GA-H025, GA-H026, GA-H027, GA-H028 and 17 more.
- **What the change log holds.** A reason in words or a quotation for 14 changes, a standard note on how the value was checked for 3 changes and a reference to a working file for 8 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `base_perpupil_amount` | 1995-2008, 2010-2014, 2016-2018, 2020-2021, 2023 | 3022 | R09 5 values from 2038.74 to 2789.65 | R20 23 values from 1689.75 to 2897.26 |

### 3. Wrong year, `max_weight_value`, fiscal 1995-2013, 2015-2024

- **What was wrong or missing.** One figure, equal to the weight printed for 2014, stood in years with other schedules.
- **How we found it.** Each year was read against its law or department weight sheet.
- **What settled it.** Department weight sheets where saved. Where none was saved we used the weights of the law in force, and for some of these years the tie to the year is inferred.
- **Rounds and evidence.** R20. Passages GA-0010, GA-0118, GA-0193, GA-0195, GA-0196. Rules GA-R02. Changes GA-H049, GA-H050, GA-H051, GA-H052, GA-H053, GA-H054, GA-H055, GA-H056 and 18 more.
- **What the change log holds.** A reason in words or a quotation for 16 changes and a standard note on how the value was checked for 10 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 1995-2013, 2015-2020 | 5.7509 | none | R20 16 values from 5.319 to 5.8658 |
| `max_weight_value` | 2021-2024 | 1.41 | R02 5.7509 | R20 4 values from 5.8644 to 5.9696 |

### 4. Wrong year, `min_weight_value`, fiscal 1995-2013, 2015-2020

- **What was wrong or missing.** One figure, equal to the weight printed for 2014, stood in years with other schedules.
- **How we found it.** Each year was read against its law or department weight sheet.
- **What settled it.** Department weight sheets where saved and the weights of the law in force elsewhere.
- **Rounds and evidence.** R20. Passages GA-0005, GA-0118, GA-0193, GA-0195, GA-0196. Rules GA-R02. Changes GA-H075, GA-H076, GA-H077, GA-H078, GA-H079, GA-H080, GA-H081, GA-H082 and 14 more.
- **What the change log holds.** A reason in words or a quotation for 16 changes and a standard note on how the value was checked for 6 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 1995-2013, 2015-2020 | 2.3798 | none | R20 16 values from 2.27 to 2.4104 |

### 5. Definition, `primary_weight_value`, fiscal 1995-2020, 2025

- **What was wrong or missing.** The earlier entry was the first category, which serves learning disabled pupils in self-contained settings. We now take the learning disabled pupil in the least intensive funded placement. Years from 1995 to 2013 and 2015 to 2020 also took the figure of their own year.
- **How we found it.** A disputed check of the reference weight led to one ruling applied to every year.
- **What settled it.** The department maps one to three daily segments of learning disability service to the third category. For some years that mapping is carried from other years.
- **Rounds and evidence.** R20. Passages GA-0003, GA-0010, GA-0118, GA-0172, GA-0192. Rules US-R43, US-R06. Changes GA-H107, GA-H108, GA-H109, GA-H110, GA-H111, GA-H112, GA-H113, GA-H114 and 16 more.
- **What the change log holds.** A reason in words or a quotation for 24 changes.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `primary_weight_value` | 1995-2020 | 2.3798 | none | R20 17 values from 3.307 to 3.6158 |
| `primary_weight_value` | 2025 | 1.679 | R02 2.3812 → R05 2.4763 | R20 3.7151 |

### 6. Wrong number, `max_weight_value`, `n_weight_categories`, fiscal 2021-2024

- **What was wrong or missing.** not recorded
- **How we found it.** Not recorded
- **What settled it.** Not recorded
- **Rounds and evidence.** R02. Changes GA-H047, GA-H102.
- **What the change log holds.** Nothing for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2021-2024 | 1.41 | R02 5.7509 | R20 4 values from 5.8644 to 5.9696 |
| `n_weight_categories` | 2021-2024 | 1 | none | R02 5 |

### 7. Wrong number, `min_weight_value`, `primary_weight_value`, fiscal 2021-2024

- **What was wrong or missing.** The stored 1.41 was a total weight less 1 and was not the printed figure of these years. The reference weight also moved to the third category.
- **How we found it.** The department weight tables for these years were read.
- **What settled it.** The department tables print total weights. We store the printed form.
- **Rounds and evidence.** R20. Passages GA-0163, GA-0170, GA-0172. Rules US-R07, US-R43. Changes GA-H097, GA-H098, GA-H099, GA-H100, GA-H130, GA-H131, GA-H132, GA-H133.
- **What the change log holds.** A reason in words or a quotation for 6 changes and a standard note on how the value was checked for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2021-2024 | 1.41 | none | R20 4 values from 2.41 to 2.4651 |
| `primary_weight_value` | 2021-2024 | 1.41 | none | R20 4 values from 3.615 to 3.6913 |

### 8. Wrong year, `max_weight_value`, `primary_weight_value`, fiscal 2025

- **What was wrong or missing.** The figures came from a compilation of 2022 values and had not been updated for 2025. The record gives no reason for the first step from 1.679 to 2.3812. A note elsewhere identifies 1.679 as the gifted weight.
- **How we found it.** A reading of the 2024 text of the law.
- **What settled it.** The 2024 law lists the five category weights.
- **Rounds and evidence.** R02, R05. Passages GA-0186, GA-0192. Changes GA-H048, GA-H105, GA-H106.
- **What the change log holds.** Nothing for 3 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `max_weight_value` | 2025 | 5.7695 | none | R05 6.0106 |
| `primary_weight_value` | 2025 | 1.679 | R02 2.3812 → R05 2.4763 | R20 3.7151 |

### 9. Wrong program, `min_weight_value`, `n_weight_categories`, `sped_perpupil_amount`, fiscal 2025

- **What was wrong or missing.** The gifted program was counted as a special education entry and a payment built on it was stored.
- **How we found it.** The October 2026 audit of the values.
- **What settled it.** The gifted weight does not pay for a pupil with a disability. The department sheet lists five special education weights.
- **Rounds and evidence.** R20. Passages GA-0192. Rules US-R05. Changes GA-H101, GA-H104, GA-H135.
- **What the change log holds.** A standard note on how the value was checked for 1 change and a reference to a working file for 2 changes. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `min_weight_value` | 2025 | 1.679 | none | R20 2.4763 |
| `n_weight_categories` | 2025 | 6 | none | R20 5 |
| `sped_perpupil_amount` | 2025 | 11292.954 | none | R20 blank |

### 10. Wrong number, `n_weight_categories`, fiscal 1995-1996

- **What was wrong or missing.** The stored count was five although the schedule of those years listed four disability categories.
- **How we found it.** The 1995 act was read.
- **What settled it.** The weight schedule in force in those years.
- **Rounds and evidence.** R20. Passages GA-0193, GA-0194. Rules US-R05. Changes GA-H103.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `n_weight_categories` | 1995-1996 | 5 | none | R20 4 |

### 11. Label, `formula_type`, fiscal 2021-2024

- **What was wrong or missing.** The stored label differed from the label used for the other Georgia years. The record treats Weighted and Formula as one class for this state.
- **How we found it.** A hostile audit of the label work.
- **What settled it.** The state keeps one label for its weighted formula in every year.
- **Rounds and evidence.** R19. Rules US-R01. Changes GA-H046.
- **What the change log holds.** A standard note on how the value was checked for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `formula_type` | 2021-2024 | Hybrid | none | R19 Formula |

### 12. Label, `weight_basis`, `weight_unit`, fiscal 1995-2025

- **What was wrong or missing.** Nothing was wrong. The two columns were new.
- **How we found it.** Not recorded
- **What settled it.** The law lists program weights that replace the regular weight.
- **Rounds and evidence.** R03, R20. Passages GA-0186. Rules US-R07, US-R04. Changes GA-H136, GA-H137, GA-H138.
- **What the change log holds.** A reason in words or a quotation for 2 changes and nothing for 1 change. The cause above is our reading for the changes without a reason in the log.

| Column | Fiscal years | First stored | Later rounds | Last change, as in the release |
|---|---|---|---|---|
| `weight_basis` | 1995-2025 | blank | none | R20 total |
| `weight_unit` | 1995-2025 | blank | none | R03 multiplier |

## Other changes

13 of the 138 changes of this state (runs of years with the same change) have no account above. By column they are `allocation_mechanism` 13. `value_history.csv` lists them.

## Still open

- The 2009 base of 2,698.46 is the original act figure. A working note says an amended act printed 2,599.15.
- Weights for years without a saved department sheet rest on the law in force.
- A release note lists three state schools for 1995 to 2004, special education at state institutions for 2001 to 2005 and residential treatment facilities for 2014 as defects not repaired.
