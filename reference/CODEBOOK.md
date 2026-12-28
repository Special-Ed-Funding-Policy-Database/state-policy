# State Special-Education Funding Policy Database Codebook v1.1.0

This codebook covers the tables and columns of the state special-education funding policy database, published in the GitHub repository Special-Ed-Funding-Policy-Database/state-policy. The data cover 51 jurisdictions: the 50 states and the District of Columbia. Four tables have one row for each jurisdiction and fiscal year from 1995 to 2025, 1,581 rows each: sped_formula_parameters_panel, sped_formula_parameters_provenance, sped_master_panel and sped_state_finance_reconciled. The other tables cover fewer state-years or use another row unit. The known limits of the release are in `reference/KNOWN_LIMITS.md`. Fiscal year N is the school year that runs from N-1 to N. For example, fiscal year 2020 is the 2019-20 school year. The CSV files store every value as text. The Type line of each column says whether its values are read as text or as numbers. Allowed values are listed only for columns that have a fixed set of values. Confidence labels and source-type labels do not prove a policy fact on their own.

## Tables

### annual_applicability
Rows: 26,758. One row is one state, one fiscal year and one policy value column.

### bls_oes_sped_teachers_state_year
Rows: 1,058. One row is one state in one year, with BLS OES figures for special-education teachers.

### bls_qcew_k12_state_year
Rows: 490. One row is one state, identified by state_fips, in one year, with BLS QCEW figures for K-12 schools.

### cell_verification
Rows: 30,039. One row is one policy value cell: one state, one fiscal year and one of the 19 policy value columns of sped_formula_parameters_panel.

### funded_channels
Rows: 7,659. One row is one funding channel of one state over a span of fiscal years, keyed by state, channel_id and fy_start. The table records the state payments for special education that were found and tied to a fiscal year in a saved record. It also holds 324 rows marked unclear and 58 rows marked no in `funded`. Five rows with component none_found name no payment and no source. They are Alaska AK-C3, District of Columbia DC-NR, Louisiana LA-C0, Mississippi MS-NR and Virginia VA-NONE. LA-C0 is marked yes in `funded`. In 58 of 1,581 state-years no row is marked main, is marked yes in `funded` and names a payment. These are Connecticut 2003-2005 and 2008-2025, District of Columbia 1995-1996, Hawaii 1995-1996, Indiana 1995, Louisiana 1995-1996, Mississippi 1995-1996, New Hampshire 2005, Rhode Island 1999-2006 and 2008-2025, and Virginia 1995. Some payments are known to be missing. See [KNOWN_LIMITS.md](KNOWN_LIMITS.md#payments-printed-in-saved-records-and-not-stored). The Alabama special-education teacher stipend is stored for fiscal 2024 and 2025. It is a second main channel so both years are Hybrid. The table is not a complete census of small state appropriations. Named schools for deaf or blind pupils, preschool and early-intervention programs, capital projects, training grants and similar items are stored for some states and years and not for others. Their absence from a year does not show that the state paid nothing. `formula_type` is computed from the rows of this table that are marked yes in `funded` and name a payment. A qualifying main row sets the class. Where none exists, a funded high-cost overlay sets High-cost reimbursement. In the 58 state-years listed above, `formula_type` is High-cost reimbursement in 35 (each has a funded high-cost overlay), No separate SPED allocation in 13 and blank in 10.

### npefs_state_finance_panel
Rows: 1,173. One row is one state in one year, with state school finance totals from the NCES NPEFS state files.

### reforms_statutory
Rows: 14. One row is one statutory reform record for one state.

### schedule_entries
Rows: 10,280. One row is one entry in a state funding schedule over a span of fiscal years, keyed by state, schedule_id, entry_id and fy_start.

### sped_district_with_policy
Rows: 408,745. One row is one school district in one fiscal year, with district finance and enrollment data and its state's funding policy values. Join on `state_fips` and `fiscal_year`. In the master, the year field is `year`. Use `district_row_id` for row identity. It is unique in every row. `leaid` needs validation before a link to another file. In 432 rows `leaid_valid_nces` is False. They form two groups. In 115 rows, 74 in fiscal year 2003 and 41 in fiscal year 2004, `leaid` is the placeholder 000000N and `district_row_id` begins with CENSUS. These are the only rows that share a leaid and fiscal_year with another row, and the only rows whose district_row_id does not contain leaid. In the other 317 rows, all with `district_row_id` beginning with F33, `leaid` has a letter D in the third position (for example 06D0001). The `state_policy_*` columns of this table repeat state values of sped_formula_parameters_panel or sped_master_panel for the state and year. They equal their source columns as numbers, but the text can differ, for example 8.0 in place of 8.

### sped_formula_parameters_panel
Rows: 1,581. One row is one state in one fiscal year (51 jurisdictions × 31 years, 1995-2025), with the parameters of the state special-education funding formula in effect that year.

### sped_formula_parameters_provenance
Rows: 1,581. One row is one state in one fiscal year, with a provenance label for each of 13 formula parameters. The labels do not track the final value of every cell. Across the 13 parameters, 1,419 filled cells carry the label na and 397 blank cells carry another label. `cell_verification` gives the evidence class of each final value.

### sped_master_clean
Rows: 1,544. In v1.1.0, clean contains the 1,544 rows of sped_master_panel with `param_confidence` high or medium. Gold contains the 920 of those rows with `param_source_type` statute. The selection uses only these two columns, which describe the formula parameters. It does not check the enrollment, finance or outcome columns. Rows keep the order and columns of sped_master_panel. Values equal those of sped_master_panel, except that in sped_grad_rate, sped_dropout_rate and sped_transfer_rate some stored values differ in the last digits, by less than 2e-16.

### sped_master_gold
Rows: 920. The rows of sped_master_clean with `param_source_type` statute. Row order, columns and values are as described for sped_master_clean.

### sped_master_panel
Rows: 1,581. One row is one state in one year (51 jurisdictions × 31 years, 1995-2025), keyed by state and year, and joins formula parameters with enrollment, finance, personnel, outcome and other state measures.

### sped_policy_panels_long
Rows: 1,315. One row is one state in one year, with litigation, maintenance-of-effort and voucher measures.

### sped_reforms_long
Rows: 145. One row is one state funding reform, identified by reform_id.

### sped_state_finance_reconciled
Rows: 1,581. One row is one state in one year, with F-33 and NPEFS finance totals side by side and a preferred total.

### statute_quotes_panel
Rows: 5,804. One row is one quote record for one state, one fiscal year and one formula parameter.

### treatment_statutory
Rows: 116. One row is one state over a span of fiscal years, from fy_start to fy_end. The spans cover 978 distinct state-years.

### law_text
Rows: 6,731. One row is one passage of law or of an agency document in one state. The text is printed once, with the fiscal years the database uses it for. See `reference/LAW_TEXT.md`.

### law_text_index
Rows: 39,214. One row is one link between a database entry (a state, a fiscal year and a value, program, rule or schedule) and a passage of law_text. See `reference/LAW_TEXT.md`.

## Columns

### `state`
- **Tables:** annual_applicability, bls_oes_sped_teachers_state_year, cell_verification, funded_channels, npefs_state_finance_panel, reforms_statutory, schedule_entries, sped_formula_parameters_panel, sped_formula_parameters_provenance, sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long, sped_reforms_long, sped_state_finance_reconciled, statute_quotes_panel, treatment_statutory, law_text, law_text_index
- **Type:** text
- **Meaning:** Full name of the state or jurisdiction, for example "Alabama" or "District of Columbia". There are 51 jurisdictions.
- **Blank:** Never blank.

### `fiscal_year`
- **Tables:** annual_applicability, cell_verification, sped_district_with_policy, sped_formula_parameters_panel, sped_formula_parameters_provenance, statute_quotes_panel, law_text_index
- **Type:** number
- **Meaning:** Fiscal year. Fiscal year N is the school year from N-1 to N. It is the end year of the school year.
- **Unit:** year
- **Blank:** Never blank.

### `column`
- **Tables:** annual_applicability, cell_verification, law_text_index
- **Type:** text
- **Meaning:** The name of the policy value column the row is about, for the state and fiscal year in the same row. The names are column names of sped_formula_parameters_panel, such as base_perpupil_amount or census_pct.
- **Blank:** Never blank.

### `applies`
- **Tables:** annual_applicability
- **Type:** number
- **Meaning:** Whether the policy parameter named in the `column` field applies to the state in that fiscal year. 1 means a funded special-education channel that year uses the parameter. 0 means no funded channel uses it.
- **Note:** Applicability covers 17 policy fields. It omits `formula_type` and `allocation_mechanism`. Seven state-years have no applicability records. Absence, a blank value, and zero have different meanings.
- **Blank:** Applicability is unknown. `blank_reason` gives the reason. It is `class_not_printed`, or `applicability_not_established` in three New York cells.

### `source_ids`
- **Tables:** annual_applicability, cell_verification, statute_quotes_panel, law_text
- **Type:** text
- **Meaning:** The documents that support this row, as source_id values from sources/SOURCES.csv, separated by semicolons.
- **Note:** Each source_id is a 16-character code. Every source_id in these tables appears in sources/SOURCES.csv, which holds 2,539 source registry entries (2,416 distinct files).
- **Blank:** Never blank in annual_applicability. In cell_verification, 750 cells cite no document. In statute_quotes_panel, the value is blank exactly in the 62 rows with quote_type not_located.

### `source_locations`
- **Tables:** annual_applicability, cell_verification, statute_quotes_panel, law_text
- **Type:** text
- **Meaning:** Where in each document the support is, in the same order as source_ids and separated by semicolons. A location is a line or a line range of a saved text copy of the document (for example 40 or 29-34), or a worksheet and cell of a workbook (for example Detailed SFPR!D2). A few locations list several line ranges separated by commas (for example 13-24,124-171,224-234). Five positions give a printed page instead. They hold one of two strings, " page 2, row School Year 06" (New Hampshire, fiscal year 2007, in all three tables) and " printed page 220 (image 237), sections 16 and 23" (South Dakota, fiscal year 1996, in annual_applicability and cell_verification). Both begin with a space in the data. Citations of the Alabama teacher stipend for fiscal 2024 use the line numbers printed in the act.
- **Note:** The lists have matching positions. An empty position means no location is available for that source.
- **Blank:** Blank exactly where source_ids is blank.

### `blank_reason`
- **Tables:** annual_applicability
- **Type:** text
- **Meaning:** Why the row's parameter does not have an applies value of 1:
  - not_applicable: applies is 0. No funded special-education channel uses the parameter that year.
  - class_not_printed: applies is blank. The records do not print the class of the year's main funding channel, so whether the parameter applies is not settled.
  - applicability_not_established: applies is blank. The funded overlays of the year are not all typed, so whether the column applies is not established. It holds in three cells, New York secondary_rate_pct in fiscal years 1995-1997.
- **Blank:** Blank exactly when applies is 1.
- **Allowed values:** `applicability_not_established`, `class_not_printed`, `not_applicable`

### `year`
- **Tables:** bls_oes_sped_teachers_state_year, bls_qcew_k12_state_year, npefs_state_finance_panel, sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Fiscal year. In sped_master_panel the range is 1995 to 2025, and each state appears in all 31 years. The CRDC columns and five IDEA outcome columns (sped_grad_rate, sped_dropout_rate, sped_transfer_rate, discipline_total_removals, discipline_oss_gt10) use a different year convention. Their entries give it. The BLS OES and BLS QCEW rows carry the year of the BLS file. A QCEW annual average is for a calendar year, not for a fiscal year.
- **Unit:** year
- **Blank:** Never blank.

### `state_fips`
- **Tables:** bls_oes_sped_teachers_state_year, bls_qcew_k12_state_year, npefs_state_finance_panel, reforms_statutory, sped_district_with_policy, sped_formula_parameters_panel, sped_formula_parameters_provenance, sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long, sped_reforms_long, sped_state_finance_reconciled, statute_quotes_panel, treatment_statutory
- **Type:** text
- **Meaning:** The Federal Information Processing Standard (FIPS) state code. FIPS fields are stored as text. The code has no leading zero here, for example 1 for Alabama. Codes run from 1 to 56, with gaps. Use `crosswalks/state_codes.csv` to obtain a padded state code.
- **Blank:** Never blank.

### `emp_sped_teachers`
- **Tables:** bls_oes_sped_teachers_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Employment of special-education teachers in the state, from BLS OES.
- **Unit:** workers
- **Blank:** Never blank in bls_oes_sped_teachers_state_year. In the master tables, a blank means no BLS OES value exists for the year. BLS OES data cover 2001-2023, without 2007 and 2009.

### `annual_mean_wage_sped`
- **Tables:** bls_oes_sped_teachers_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** BLS OES annual mean wage for special-education teachers in the state.
- **Unit:** US dollars per year
- **Blank:** Never blank in bls_oes_sped_teachers_state_year. In the master tables, a blank means no BLS OES value exists for the year. BLS OES data cover 2001-2023, without 2007 and 2009.

### `qcew_k12_estabs`
- **Tables:** bls_qcew_k12_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The annual average number of establishments in elementary and secondary schools (NAICS 6111) under local-government ownership in the state, from the BLS Quarterly Census of Employment and Wages (QCEW).
- **Unit:** establishments
- **Blank:** Never blank in bls_qcew_k12_state_year. In the master tables, a blank means no QCEW value exists for the state-year. QCEW data cover 2014-2023 and have no rows for the District of Columbia or Hawaii.

### `qcew_k12_employment`
- **Tables:** bls_qcew_k12_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** K-12 (NAICS 6111) local-government employment in the state, from BLS QCEW.
- **Unit:** workers
- **Blank:** Blank in the 44 rows of bls_qcew_k12_state_year with disclosure_code N, where BLS withholds the value. In the master tables, a blank means the value is withheld or no QCEW value exists for the year. QCEW data cover 2014-2023.

### `qcew_k12_total_wages`
- **Tables:** bls_qcew_k12_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Total annual wages paid in elementary and secondary schools (NAICS 6111) under local-government ownership in the state, from BLS QCEW.
- **Unit:** US dollars, nominal
- **Blank:** Blank in the 44 rows of bls_qcew_k12_state_year with disclosure_code N, where BLS withholds the value. In the master tables, a blank means the value is withheld or no QCEW value exists for the state-year. QCEW data cover 2014-2023 and have no rows for the District of Columbia or Hawaii.

### `qcew_k12_avg_weekly_wage`
- **Tables:** bls_qcew_k12_state_year
- **Type:** number
- **Meaning:** The average weekly wage in K-12 schools (QCEW industry NAICS 6111) for the state and year, from the BLS Quarterly Census of Employment and Wages.
- **Unit:** current (nominal) dollars per week
- **Blank:** Blank in the 44 rows of bls_qcew_k12_state_year with disclosure_code N, where BLS withholds the value.

### `qcew_k12_avg_annual_pay`
- **Tables:** bls_qcew_k12_state_year, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** BLS QCEW K-12 average annual pay in the state.
- **Unit:** US dollars per year
- **Blank:** Blank in the 44 rows of bls_qcew_k12_state_year with disclosure_code N, where BLS withholds the value. In the master tables, a blank means the value is withheld or no QCEW value exists for the year. QCEW data cover 2014-2023.

### `disclosure_code`
- **Tables:** bls_qcew_k12_state_year
- **Type:** text
- **Meaning:** The disclosure code of the BLS QCEW file for the row. N means that BLS does not disclose employment and wages for the row. Those values are blank here. The BLS file prints them as 0. The number of establishments is disclosed.
- **Blank:** BLS gives no code, and the values are disclosed.
- **Allowed values:** `N`

### `status`
- **Tables:** cell_verification, law_text_index
- **Type:** text
- **Meaning:** The verification status of one policy value cell: the state, fiscal year and column in the same row.
  - audit_verified: the cell is filled, its evidence class is VERIFIED_PRIMARY or DERIVED, and its value was not changed when the cell was checked against the column definitions of this release.
  - corrected_by_rule: the cell is filled, and its value was changed to meet the column definitions of this release.
  - convention_applied: the cell's evidence class is CONVENTION. In this release 5,038 such cells are filled and 10 are blank.
  - blank_by_rule: the cell is blank, and its evidence class is BLANK_OK, or CONVENTION for a rate column where the law sets a sum of money and no rate.
  - blank_gap_listed: the cell is blank, and its evidence class is NO_RECORD or DEFINITION_QUESTION.
  - In one cell the status and the evidence class describe the recorded amount of an instructional unit, and the policy value is blank: Alaska base_perpupil_amount in fiscal year 1998. `note` marks it.
  - A status describes how the cell was checked. It does not prove a value.
- **Blank:** Never blank.
- **Allowed values:** `audit_verified`, `blank_by_rule`, `blank_gap_listed`, `convention_applied`, `corrected_by_rule`

### `note`
- **Tables:** cell_verification, funded_channels, law_text_index
- **Type:** text
- **Meaning:** A known limit of the row. In funded_channels a note can give a source limit, a reason for the funding flag or an open question. In cell_verification the Alaska base_perpupil_amount notes for fiscal 1995 to 1998 contain `instructional_unit_value`.
- **Blank:** No note is recorded. A blank does not show that the row has no limit. `reference/KNOWN_LIMITS.md` lists the known limits.

### `evidence_class`
- **Tables:** cell_verification, law_text_index
- **Type:** text
- **Meaning:** The evidence class of one policy value cell.
  - VERIFIED_PRIMARY: the value is printed in a saved record that ties it directly to the fiscal year. The record names the year, is a later official table keyed to the year, or is an effective-date clause for the first year it governs.
  - DERIVED: the value is computed from numbers printed in such a record, for example as a count, sum, product or quotient.
  - CONVENTION: the value rests on a named coding convention, or on a record that ties it to the year only indirectly: an edition of a law in force, two records on either side of the year that print the same value, or a law in force with later acts checked. A blank rate cell is CONVENTION when the law sets a sum of money and no rate.
  - NO_RECORD: the cell is blank, and no saved record prints the value. In this release every NO_RECORD cell is blank.
  - BLANK_OK: the cell is blank by definition. The parameter does not apply that year, or the record prints a structure for which the definition allows no single statewide number.
  - DEFINITION_QUESTION: the cell is blank because the column cannot hold the record's printed form as one value. In this release all 10 such cells are weight_basis cells for Pennsylvania.
- **Blank:** Never blank.
- **Allowed values:** `BLANK_OK`, `CONVENTION`, `DEFINITION_QUESTION`, `DERIVED`, `NO_RECORD`, `VERIFIED_PRIMARY`

### `fy_start`
- **Tables:** funded_channels, schedule_entries, treatment_statutory
- **Type:** number
- **Meaning:** The first fiscal year of the range of consecutive years the row covers.
- **Unit:** fiscal year
- **Note:** It is part of the row key in funded_channels (with state and channel_id) and in schedule_entries (with state, schedule_id and entry_id).
- **Blank:** Never blank.

### `fy_end`
- **Tables:** funded_channels, schedule_entries, treatment_statutory
- **Type:** number
- **Meaning:** The last fiscal year of the range of consecutive years the row covers.
- **Unit:** fiscal year
- **Blank:** Never blank.

### `channel_id`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** The identifier of a funded special-education channel within its state (for example, AL-C1). Together, state, `channel_id` and `fy_start` identify a row.
- **Note:** It is part of the row key, with state and fy_start.
- **Blank:** Never blank.

### `channel_name`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** The name of the funded special-education channel, copied word for word from the record.
- **Note:** Names keep the line breaks, runs of spaces and character errors of the saved text copy. For example, one name, Nebraska NE-C7 for FY2024, contains the replacement character “�” ("Extraordinary Increase in Special Educa�on Expenditures").
- **Blank:** Blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `component`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** The type of funding mechanism the channel represents.
  - identified_count_weights: weights applied to counts of identified pupils.
  - identified_count_units: funded units computed from counts of identified pupils.
  - dollar_schedule: printed dollars per identified pupil.
  - identified_count_pool: a fixed appropriation shared by identified counts, with no printed dollars per pupil.
  - staff_or_program_units: funded staff positions or program units.
  - assumed_prevalence: aid computed from an assumed share of pupils rather than the identified count.
  - total_enrollment_block: aid computed from total enrollment.
  - main_cost_reimbursement: reimbursement of a share of special-education costs.
  - high_cost_overlay: aid limited to pupils whose cost exceeds a threshold.
  - enrollment_cap: a cap on the count of pupils that the formula funds.
  - minimum_state_share: a printed minimum state share of the main channel's computed costs.
  - stipulated_or_freeze: a stipulated amount, or an amount frozen at an earlier year's level.
  - none_found: no saved record of a funding channel exists for that state and year.
  - other: a channel of another type.
- **Allowed values:** `assumed_prevalence`, `dollar_schedule`, `enrollment_cap`, `high_cost_overlay`, `identified_count_pool`, `identified_count_units`, `identified_count_weights`, `main_cost_reimbursement`, `minimum_state_share`, `none_found`, `other`, `staff_or_program_units`, `stipulated_or_freeze`, `total_enrollment_block`
- **Blank:** Never blank.

### `funded`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** Whether the record shows the channel as funded in the row's years: yes, no or unclear. A row marked unclear does not set the formula type and does not make a parameter apply.
- **Blank:** Never blank.
- **Allowed values:** `no`, `unclear`, `yes`

### `driver`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** The quantity by which the channel distributes aid. The values are `identified_counts` (identified special-education pupil counts), `total_enrollment`, `staff_positions`, `approved_costs`, `fixed_amounts` and `other`.
- **Blank:** Never blank.
- **Allowed values:** `approved_costs`, `fixed_amounts`, `identified_counts`, `other`, `staff_positions`, `total_enrollment`

### `distribution`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** Where the channel's aid is distributed. `districts` means among school districts. `internal_units` means among named internal allocation units, such as those of a single statewide district. `statewide_pool` means into a statewide pool.
- **Blank:** Never blank.
- **Allowed values:** `districts`, `internal_units`, `statewide_pool`

### `main_or_overlay`
- **Tables:** funded_channels
- **Type:** text
- **Meaning:** Whether the channel is a main channel or an overlay. A channel is an overlay when its aid is limited to one of these:
  - pupils whose cost exceeds a per-pupil threshold.
  - pupils placed outside the district's own programs (private, state-operated, residential or agency placements, or tuition for another district's or a regional program).
  - summer or extended-year programs.
  - pupils below school age.
  - a guarantee, floor, save-harmless or hold-harmless amount computed from another channel's earlier amounts, or a set-aside of another channel's aid.
  - payments to entities other than school districts.
  - grants paid only on application and approval, or amounts or positions assigned by name to a school, area, program or project.
  - pupil transportation aid.
  Every other funded channel is a main channel. A district amount carried from earlier allocations is an overlay in a year when another main channel distributes current money, and the main channel in a year when no other main channel is funded.
- **Blank:** Never blank.
- **Allowed values:** `main`, `overlay`

### `source_id`
- **Tables:** funded_channels, schedule_entries
- **Type:** text
- **Meaning:** The document that sets out this channel or schedule entry, as a source_id from sources/SOURCES.csv. line_start and line_end give the lines of a saved text copy of that document. For the Alabama teacher stipend in fiscal 2024 they give the line numbers printed in the act.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `line_start`
- **Tables:** funded_channels, schedule_entries
- **Type:** number
- **Meaning:** The first line of the cited passage in the source record identified by `source_id`. Lines are counted from 1, and each newline character starts a new line.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `line_end`
- **Tables:** funded_channels, schedule_entries
- **Type:** number
- **Meaning:** The last line of the cited passage in the source record identified by `source_id`. Lines are counted from 1, and each newline character starts a new line.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `quote`
- **Tables:** funded_channels, schedule_entries
- **Type:** text
- **Meaning:** The literal text of the cited lines in the source record. When a quote is matched to its source, runs of whitespace count as one space. Any omission is marked "[...]".
- **Note:** The text is copied from a saved text copy of the source, with the line breaks, runs of spaces and errors of that copy. In funded_channels, 147 quotes contain at least one of these characters: the replacement character “�”, a numeric HTML character code such as `&#8194;`, a soft hyphen, or a control character other than tab, line feed and carriage return (for example a page break, or a character in the range U+0080 to U+009F). In schedule_entries, 54 quotes do. In 13 rows of `schedule_entries` (Alabama fiscal 2009 and Arizona fiscal 1995 to 1998) the text copy is damaged. `value` holds the number on the page image and `quote` keeps the damaged line.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `year_words`
- **Tables:** funded_channels, schedule_entries
- **Type:** text
- **Meaning:** The words in the cited record that tie the value to a year, copied as printed (for example, "FY 1994-95" or "Supp. 12/31/93").
- **Note:** 7 funded_channels rows and 49 schedule_entries rows contain a page-break character.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.

### `year_basis`
- **Tables:** funded_channels, schedule_entries
- **Type:** text
- **Meaning:** How the cited record ties the value to its fiscal year:
  - stated_in_record: the cited text names the fiscal or school year.
  - retrospective_table: a later official table is keyed to the year.
  - effective_clause: an effective-date clause ties the value to the first year it governs. Later years of the row are carried by continuity.
  - law_in_force_edition: the record is an edition of a law in force in the year.
  - bracketed: the year lies between two records that print the same value, and no record shows a change.
  - continuity: the law was in force in the year, and later acts were checked for changes.
- **Blank:** Never blank in schedule_entries. In funded_channels, blank only in the 5 rows with component none_found. A none_found row means no saved record was found for those years.
- **Allowed values:** `bracketed`, `continuity`, `effective_clause`, `law_in_force_edition`, `retrospective_table`, `stated_in_record`

### `row_fy_start`
- **Tables:** funded_channels, schedule_entries
- **Type:** number
- **Meaning:** The first fiscal year of the row as originally transcribed. A decision that covers only some of a row's years splits the row into pieces, and every piece keeps this original first year.
- **Unit:** fiscal year
- **Blank:** Never blank.

### `state_abbr`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy
- **Type:** text
- **Meaning:** The state's two-letter postal abbreviation (for example, AL).
- **Note:** Values are two-letter codes such as AL, AK and AZ.
- **Blank:** Never blank.

### `total_revenue`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Total K-12 revenue. In npefs_state_finance_panel the figure is from the NPEFS state files. In the master tables and sped_state_finance_reconciled it is the F-33 series, which adds district figures up to the state. The NPEFS figure for the same state-year is in total_revenue_npefs. In sped_district_with_policy the figure is for one district.
- **Unit:** US dollars, nominal
- **Blank:** Never blank in npefs_state_finance_panel. In the master tables and sped_state_finance_reconciled, a blank means no F-33 value exists for the state-year. F-33 covers fiscal years 2000-2022, and the District of Columbia is also blank in 2007-2009. In sped_district_with_policy, a blank means F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing. These district blanks fall in fiscal years 2010-2022.

### `total_fed_revenue`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Federal K-12 revenue. In sped_district_with_policy, the master tables and sped_state_finance_reconciled it is F-33 item TFEDREV, summed to the state in the state tables. In npefs_state_finance_panel it is NPEFS item STR4, the federal revenue subtotal. The series follows the same pattern as total_revenue.
- **Unit:** US dollars, nominal
- **Blank:** Same as total_revenue.

### `total_state_revenue`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** State K-12 revenue. The series follows the same pattern as total_revenue.
- **Unit:** US dollars, nominal
- **Blank:** In npefs_state_finance_panel, only the District of Columbia is blank, in every year except 2003-2005, when its value is 0. In the master tables and sped_state_finance_reconciled, a blank means no F-33 value exists for the state-year. F-33 covers fiscal years 2000-2022, and the District of Columbia is also blank in 2007-2009. In sped_district_with_policy, a blank means F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing. These district blanks fall in fiscal years 2010-2022.

### `total_local_revenue`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Local K-12 revenue. In sped_district_with_policy, the master tables and sped_state_finance_reconciled it is F-33 item TLOCREV, summed to the state in the state tables. In npefs_state_finance_panel it is NPEFS item STR1, the local revenue subtotal. The series follows the same pattern as total_revenue.
- **Unit:** US dollars, nominal
- **Blank:** Same as total_revenue.

### `total_expenditure`
- **Tables:** npefs_state_finance_panel, sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Total K-12 expenditure. The series follows the same pattern as total_revenue. In sped_state_finance_reconciled, 1,119 state-years have both an F-33 and an NPEFS expenditure total. In 627 of them the two totals differ by more than 3 percent of the NPEFS total, and in 1,001 the F-33 total is the larger. Compare states and years within one source, not an F-33 figure with an NPEFS figure. In total_expenditure_preferred, fiscal year 2000 holds the F-33 total and fiscal years 2001-2023 hold the NPEFS total.
- **Unit:** US dollars, nominal
- **Blank:** Same as total_revenue.

### `direction`
- **Tables:** reforms_statutory
- **Type:** number
- **Meaning:** The sign of the reform's change in the payment for a pupil with a mild disability label. 1 means an increase, -1 a decrease and 0 no change. It is not the sign of the change in total appropriations.
- **Note:** The values in the data are -1 (2 rows) and 1 (12 rows).
- **Blank:** Never blank.

### `scope`
- **Tables:** reforms_statutory
- **Type:** text
- **Meaning:** The type of reform:
  - full: the reform changes the main funding mechanism.
  - new_money: the reform changes only the pool of new money, and the inherited base remains.
  - cap_intensity: the reform changes the level of a cap on funded enrollment.
  - multiplier_intensity: the reform changes a weight on an existing count.
  - cap_removed: the reform repeals a cap on funded enrollment.
- **Blank:** Never blank.
- **Allowed values:** `cap_intensity`, `cap_removed`, `full`, `multiplier_intensity`, `new_money`

### `fy_effective`
- **Tables:** reforms_statutory
- **Type:** number
- **Meaning:** The first fiscal year whose December 1 child count comes after the reform was enacted.
- **Unit:** fiscal year
- **Blank:** Never blank.
- **Note:** One row lies after FY2025, the last year of the panels. Washington's removal of its cap (2025 c 368) has fy_effective 2026.

### `fy_statutory_start`
- **Tables:** reforms_statutory
- **Type:** number
- **Meaning:** The first fiscal year governed by the enacted text of the reform, including any retroactive application.
- **Unit:** fiscal year
- **Blank:** Never blank.

### `event_year_618`
- **Tables:** reforms_statutory
- **Type:** number
- **Meaning:** The reform's event year on the IDEA Section 618 child-count timeline. It equals `fy_effective` minus 1.
- **Blank:** Never blank.

### `citation`
- **Tables:** reforms_statutory
- **Type:** text
- **Meaning:** The legal citation of the statutory reform, such as a session law, code section or act. Example: "N.J.S.A. 18A:7F-55".
- **Blank:** Never blank.

### `schedule_id`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The identifier of a printed schedule of weights, divisors or per-pupil dollars within its state (for example, AL-S1). It begins with the state's two-letter postal code.
- **Note:** It is part of the row key, with state, entry_id and fy_start.
- **Blank:** Never blank.

### `entry_id`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The identifier of a printed entry within its schedule (for example, G1). Together, state, schedule, `entry_id` and `fy_start` identify a row.
- **Note:** It is part of the row key, with state, schedule_id and fy_start.
- **Blank:** Never blank.

### `entry_label`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The label of the schedule entry, copied word for word from the record.
- **Blank:** Blank in 4 rows, all entries of District of Columbia schedule DC-G1 for fiscal year 2016 with sped_trigger no. No label is recorded for these entries.

### `value`
- **Tables:** schedule_entries, law_text_index
- **Type:** text
- **Meaning:** The schedule entry's value, exactly as printed in the record (stored as text). Its unit is given in `unit`. In 13 rows of `schedule_entries` (Alabama fiscal 2009 and Arizona fiscal 1995 to 1998) the text copy is damaged. `value` holds the number on the page image and `quote` keeps the damaged line.
- **Blank:** The entry does not count toward the pupil schedule. Or the entry was in force, but no record found prints that year's amount.

### `unit`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The unit of the schedule entry's printed value: `multiplier`, `divisor`, `dollars_per_pupil`, `dollars_per_unit`, `percent` or `other`.
- **Blank:** Never blank.
- **Allowed values:** `divisor`, `dollars_per_pupil`, `dollars_per_unit`, `multiplier`, `other`, `percent`

### `printed_form`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** How the schedule entry's weight is printed. `additional` means an add-on to the base. `total` means a total multiplier that includes the base. The values `unclear` and `not_applicable` are also used.
- **Blank:** Never blank.
- **Allowed values:** `additional`, `not_applicable`, `total`, `unclear`

### `sped_trigger`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** Whether special-education status triggers the schedule entry: yes, no or unclear. Entries printed in the same table that are not special education stay in the table with sped_trigger no, so that every inclusion is visible. Only pupil_schedule entries with yes count toward n_weight_categories.
- **Blank:** Never blank.
- **Allowed values:** `no`, `unclear`, `yes`

### `school_age`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** Whether the schedule entry applies to school-age pupils: yes, no, mixed or unclear. "no" marks an entry limited to pupils below school age.
- **Blank:** Never blank.
- **Allowed values:** `mixed`, `no`, `unclear`, `yes`

### `placement_level`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The placement or service level the schedule entry applies to (for example, "resource services"), copied word for word from the record.
- **Blank:** No placement or service level is recorded for the entry. 6,866 of 10,280 rows are blank.

### `categories`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The disability categories named by the printed schedule entry, copied word for word from the record (for example, "Visual Impairments").
- **Blank:** No disability category is recorded for the entry. 8,298 of 10,280 rows are blank.

### `schedule_role`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** The role of the schedule the entry belongs to:
  - pupil_schedule: the table that a main funded channel applies to identified special-education pupils. At most one schedule per state and fiscal year has this role.
  - program_schedule: the table of an overlay or of a separate program.
  - ancillary_ratio: a ratio table printed beside the funding schedules, such as pupils per speech-language pathologist, per special-education aide or per related-services unit. It does not count as the pupil schedule.
  - other: a table that does not count, for example a dormant or damaged one.
- **Blank:** Never blank.
- **Allowed values:** `ancillary_ratio`, `other`, `program_schedule`, `pupil_schedule`

### `reference_entry`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** "yes" when the row is the reference entry of its schedule, meaning the entry whose value gives the primary weight. "no" otherwise.
- **Blank:** Never blank.
- **Allowed values:** `no`, `yes`

### `reference_basis`
- **Tables:** schedule_entries
- **Type:** text
- **Meaning:** Why the entry is the reference entry of its schedule:
  - sld_named: the entry is the counted school-age entry that names a specific learning disability in the least intensive funded placement.
  - least_intensive_tier: the schedule defines tiers by placement or intensity, and the entry is the least intensive funded tier.
  - grade_band_standard: that tier has grade-band entries, and the entry is the grade band the record treats as standard.
  - least_intensive_fallback: no specific learning disability, tier or speech-language entry settles the reference, and the entry is the least intensive school-age entry.
- **Blank:** Every row with reference_entry yes has a value. 15 rows with reference_entry no also carry one, all in schedules whose role is program_schedule or other. The other 9,653 rows are blank.
- **Allowed values:** `grade_band_standard`, `least_intensive_fallback`, `least_intensive_tier`, `sld_named`

### `leaid`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's NCES local education agency ID, 7 characters with leading zeros. Older F-33 files used a placeholder when no ID was available, which appears here as "000000N" (see `leaid_valid_nces`).
- **Note:** Values have leading zeros, such as 0100005. Keep them when you read the data. district_row_id contains this value, except in rows whose prefix is CENSUS.
- **Blank:** Never blank.

### `county_fips`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The 5-digit FIPS code of the district's county (state plus county), from the F-33 file. It is stored as text in decimal form, so leading zeros are dropped. For example, 1095.0 means 01095.
- **Blank:** No county code is recorded for the district in that year's F-33 file. 330 rows are blank.

### `district_name`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The school district's name, as reported in the NCES F-33 file.
- **Note:** One name, LEA ID 0500439 for fiscal year 2021, contains the replacement character “�”.
- **Blank:** Never blank.

### `school_level`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** NCES F-33 item SCHLEV, the district's school level code. NCES defines these codes: 01 elementary school system only, 02 secondary school system only, 03 elementary-secondary school system, 05 vocational or special education system, 06 nonoperating school system, and 07 educational service agency. The data also hold the values N and M.
- **Note:** The same code is written in different text forms in different years. For example, code 03 is written 3.0 in fiscal years 2000-2002, 3 in most rows of 2004-2008, and 03 in most rows of 2003 and of 2009-2022. N appears from fiscal year 2010 on. M appears in 24 rows of fiscal year 2003.
- **Blank:** Blank in 510 rows, all in fiscal years 2000-2002. No school level code is recorded for these rows.

### `enrollment_ccd`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V33, the district's fall membership (enrollment) from the CCD.
- **Unit:** students
- **Blank:** F-33 reported a missing-value code for the item.

### `enrollment_membersch`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item MEMBERSCH, the district's membership (enrollment).
- **Unit:** students
- **Blank:** The item is only in F-33 files from FY2010 onward, or F-33 reported a missing-value code for it.

### `fed_title1_revenue`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item C14, federal revenue for Title I (disadvantaged), in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `fed_idea_revenue`
- **Tables:** sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Federal IDEA Part B revenue received by districts, F-33 item C15. In the master tables it is the state total. In sped_district_with_policy it is the amount for one district. No NPEFS version exists.
- **Unit:** US dollars
- **Blank:** In the master tables, a blank means no F-33 value exists for the state-year. F-33 covers fiscal years 2000-2022, and the District of Columbia is also blank in 2007-2009. In sped_district_with_policy, a blank means F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing. These district blanks fall in fiscal years 2010-2022.

### `state_formula_assistance`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item C01, state revenue from general formula assistance, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `state_staff_improvement_revenue`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item C04, state revenue for staff improvement programs, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `state_sped_revenue`
- **Tables:** sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** State special-education categorical revenue, from F-33. In the master tables it is the state total. In sped_district_with_policy it is the amount for one district.
- **Unit:** US dollars
- **Blank:** Same as fed_idea_revenue.

### `state_compensatory_basic_skills_revenue`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item C06, state revenue for compensatory and basic skills attainment programs, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `current_expenditure`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item TCURELSC, the district's total current expenditure for elementary-secondary education, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `current_instruction_expenditure`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item TCURINST, the district's total current expenditure for instruction, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `current_support_services`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item TCURSSVC, the district's current expenditure for support services, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `capital_outlay`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item TCAPOUT, the district's capital outlay expenditure, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `sped_teacher_salaries`
- **Tables:** sped_district_with_policy, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Total special-education teacher salaries, F-33 item Z36. In the master tables it is the state total. In sped_district_with_policy it is the amount for one district.
- **Unit:** US dollars
- **Blank:** Item Z36 first appears in the F-33 files for FY2004, so every row before fiscal year 2004 is blank. In the master tables, years after 2022 and the District of Columbia in 2007-2009 are also blank. In sped_district_with_policy from fiscal year 2004 on, a blank means F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `textbook_expenditure`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V93, textbook expenditure under the instruction function (function 1000, object 640), in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** The item is only in F-33 files from FY2004 onward, or F-33 reported a missing-value code for it.

### `payments_to_private_schools`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V91, payments to private schools, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `payments_to_charter_schools`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V92, payments to charter schools, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `total_salaries_all_functions`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item Z32, total salaries and wages across all functions, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `instruction_salaries_wages`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item Z33, salaries and wages for instruction, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `student_support_current_expenditure`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item E17, current operating expenditure on student support services (function 2100), in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `student_support_salaries`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V11, total salaries and wages for student support, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `business_central_other_support_expenditure`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V90, current expenditure on business, central and other support services, in current dollars. This item does not cover pupil or student support.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `utilities_energy_services`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item V95, expenditure on utilities and energy services, excluding construction, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `interest_on_debt`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item I86, interest paid on school-system debt, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `long_term_debt_begin`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 19H, the district's long-term debt at the beginning of the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `long_term_debt_issued`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 21F, long-term debt the district issued during the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `long_term_debt_retired`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 31F, long-term debt the district retired during the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `long_term_debt_end`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 41F, the district's long-term debt at the end of the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `short_term_debt_begin`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 61V, the district's short-term debt at the beginning of the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `short_term_debt_end`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item 66V, the district's short-term debt at the end of the fiscal year, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `assets_sinking_fund`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item W01, sinking fund assets of the school district, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `assets_bond_fund`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item W31, bond fund assets of the school district, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `assets_other_funds`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item W61, assets of the district's other funds, in current dollars.
- **Unit:** current (nominal) dollars
- **Blank:** F-33 reported a missing-value code for the item, meaning not reported, not available, not applicable or missing.

### `student_support_current_expenditure_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item E17 (student support current expenditure, column student_support_current_expenditure), as published by NCES. Values: A, I, M, N, R and S.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, S as an adjustment to include state payments made on behalf of the school system, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value. S occurs only in fiscal years 2000-2010.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`, `S`

### `student_support_salaries_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item V11 (student support salaries and wages, column student_support_salaries), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `business_central_other_support_expenditure_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item V90 (business, central and other support expenditure, column business_central_other_support_expenditure), as published by NCES. Values: A, I, M, N, R and S.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, S as an adjustment to include state payments made on behalf of the school system, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value. S occurs only in fiscal years 2000-2010.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`, `S`

### `sped_teacher_salaries_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item Z36 (special-education teacher salaries, column sped_teacher_salaries), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Blank in every row for fiscal years 2000-2003. Item Z36 first appears in the F-33 files for FY2004.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `textbook_expenditure_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item V93 (textbooks, column textbook_expenditure), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Blank in every row for fiscal years 2000-2003. Item V93 first appears in the F-33 files for FY2004.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `interest_on_debt_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item I86 (interest on debt, column interest_on_debt), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `long_term_debt_begin_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 19H (long-term debt at the beginning of the year, column long_term_debt_begin), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `long_term_debt_issued_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 21F (long-term debt issued, column long_term_debt_issued), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `long_term_debt_retired_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 31F (long-term debt retired, column long_term_debt_retired), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `long_term_debt_end_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 41F (long-term debt at the end of the year, column long_term_debt_end), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `short_term_debt_begin_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 61V (short-term debt at the beginning of the year, column short_term_debt_begin), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `short_term_debt_end_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item 66V (short-term debt at the end of the year, column short_term_debt_end), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `assets_sinking_fund_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item W01 (sinking fund assets, column assets_sinking_fund), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `assets_bond_fund_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item W31 (bond fund assets, column assets_bond_fund), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `assets_other_funds_flag`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The NCES F-33 response flag for item W61 (other fund assets, column assets_other_funds), as published by NCES. Values: A, I, M, N and R.
- **Note:** NCES describes R as reported by the state, A as an adjustment by the analyst, and N as not applicable, where a value was not expected. In the NCES F-33 documentation, I is an imputed value and M is a missing value.
- **Blank:** Never blank.
- **Allowed values:** `A`, `I`, `M`, `N`, `R`

### `weight`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** NCES F-33 item WEIGHT, the survey weight for estimation.
- **Blank:** Never blank.

### `state_policy_formula_type`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `formula_type` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `formula_type` in every row. See `formula_type`.
- **Blank:** Blank where sped_formula_parameters_panel has `formula_type` blank for that state and year.
- **Allowed values:** `Categorical`, `Census-based`, `Cost reimbursement`, `Formula`, `High-cost reimbursement`, `Hybrid`, `No separate SPED allocation`, `Stipulated`

### `state_policy_allocation_mechanism`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `allocation_mechanism` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `allocation_mechanism` in every row. See `allocation_mechanism`.
- **Blank:** Never blank.

### `state_policy_primary_weight_value`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `primary_weight_value` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `primary_weight_value` as a number in every row. See `primary_weight_value`.
- **Blank:** Blank where sped_formula_parameters_panel has `primary_weight_value` blank for that state and year.

### `state_policy_min_weight_value`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `min_weight_value` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `min_weight_value` as a number in every row. See `min_weight_value`.
- **Blank:** Blank where sped_formula_parameters_panel has `min_weight_value` blank for that state and year.

### `state_policy_max_weight_value`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `max_weight_value` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `max_weight_value` as a number in every row. See `max_weight_value`.
- **Blank:** Blank where sped_formula_parameters_panel has `max_weight_value` blank for that state and year.

### `state_policy_n_weight_categories`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `n_weight_categories` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `n_weight_categories` as a number in every row. See `n_weight_categories`.
- **Blank:** Blank where sped_formula_parameters_panel has `n_weight_categories` blank for that state and year.

### `state_policy_base_perpupil_amount`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `base_perpupil_amount` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `base_perpupil_amount` as a number in every row. See `base_perpupil_amount`.
- **Blank:** Blank where sped_formula_parameters_panel has `base_perpupil_amount` blank for that state and year.

### `state_policy_sped_perpupil_amount`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `sped_perpupil_amount` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `sped_perpupil_amount` as a number in every row. See `sped_perpupil_amount`.
- **Blank:** Blank where sped_formula_parameters_panel has `sped_perpupil_amount` blank for that state and year.

### `state_policy_reimbursement_rate_pct`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `reimbursement_rate_pct` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `reimbursement_rate_pct` as a number in every row. See `reimbursement_rate_pct`.
- **Blank:** Blank where sped_formula_parameters_panel has `reimbursement_rate_pct` blank for that state and year.

### `state_policy_census_pct`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `census_pct` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `census_pct` as a number in every row. See `census_pct`.
- **Blank:** Blank where sped_formula_parameters_panel has `census_pct` blank for that state and year.

### `state_policy_enrollment_cap_pct`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `enrollment_cap_pct` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `enrollment_cap_pct` as a number in every row. See `enrollment_cap_pct`.
- **Blank:** Blank where sped_formula_parameters_panel has `enrollment_cap_pct` blank for that state and year.

### `state_policy_high_cost_threshold`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `high_cost_threshold` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `high_cost_threshold` as a number in every row. See `high_cost_threshold`.
- **Blank:** Blank where sped_formula_parameters_panel has `high_cost_threshold` blank for that state and year.

### `state_policy_high_cost_rate_pct`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `high_cost_rate_pct` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `high_cost_rate_pct` as a number in every row. See `high_cost_rate_pct`.
- **Blank:** Blank where sped_formula_parameters_panel has `high_cost_rate_pct` blank for that state and year.

### `state_policy_reform_event`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `reform_event` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `reform_event` as a number in every row. See `reform_event`.
- **Blank:** Never blank.

### `state_policy_reform_id`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `reform_id` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `reform_id` in every row. See `reform_id`.
- **Blank:** Blank where sped_formula_parameters_panel has `reform_id` blank for that state and year.

### `state_policy_weight_unit`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `weight_unit` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `weight_unit` in every row. See `weight_unit`.
- **Blank:** Never blank.
- **Allowed values:** `divisor`, `dollar_tier`, `multiplier`, `na`

### `state_policy_support_unit_divisor`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `support_unit_divisor` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `support_unit_divisor` as a number in every row. See `support_unit_divisor`.
- **Blank:** Blank where sped_formula_parameters_panel has `support_unit_divisor` blank for that state and year.

### `state_policy_cost_threshold_multiplier`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `cost_threshold_multiplier` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `cost_threshold_multiplier` as a number in every row. See `cost_threshold_multiplier`.
- **Blank:** Blank where sped_formula_parameters_panel has `cost_threshold_multiplier` blank for that state and year.

### `state_policy_secondary_rate_pct`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `secondary_rate_pct` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `secondary_rate_pct` as a number in every row. See `secondary_rate_pct`.
- **Blank:** Blank where sped_formula_parameters_panel has `secondary_rate_pct` blank for that state and year.

### `state_policy_param_source_type`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `param_source_type` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `param_source_type` in every row. See `param_source_type`.
- **Blank:** Never blank.
- **Allowed values:** `agency_record`, `interpolated`, `statute`

### `state_policy_param_confidence`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `param_confidence` for that fiscal year, joined from sped_formula_parameters_panel on `state_fips` and `fiscal_year`. It equals that table's `param_confidence` in every row. See `param_confidence`.
- **Blank:** Never blank.
- **Allowed values:** `high`, `low`, `medium`

### `state_policy_sped_count_3_21`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `sped_count_3_21` for that fiscal year, joined from sped_master_panel on `state_fips` and the master's `year`. It equals that table's `sped_count_3_21` as a number in every row. See `sped_count_3_21`.
- **Blank:** Blank where sped_master_panel has `sped_count_3_21` blank for that state and year.

### `state_policy_sped_count_6_21`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `sped_count_6_21` for that fiscal year, joined from sped_master_panel on `state_fips` and the master's `year`. It equals that table's `sped_count_6_21` as a number in every row. See `sped_count_6_21`.
- **Blank:** Blank where sped_master_panel has `sped_count_6_21` blank for that state and year.

### `state_policy_sec611_allocation`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `sec611_allocation` for that fiscal year, joined from sped_master_panel on `state_fips` and the master's `year`. It equals that table's `sec611_allocation` as a number in every row. See `sec611_allocation`.
- **Blank:** Blank where sped_master_panel has `sec611_allocation` blank for that state and year.

### `state_policy_sped_rate`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's state value of `sped_rate` for that fiscal year, joined from sped_master_panel on `state_fips` and the master's `year`. It equals that table's `sped_rate` as a number in every row. See `sped_rate`.
- **Blank:** Blank where sped_master_panel has `sped_rate` blank for that state and year.

### `state_policy_osep_determination`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The district's state value of `osep_determination` for that fiscal year, joined from sped_master_panel on `state_fips` and the master's `year`. It equals that table's `osep_determination` in every row. See `osep_determination`.
- **Blank:** Blank where sped_master_panel has `osep_determination` blank for that state and year.
- **Allowed values:** `Meets Requirements`, `Needs Assistance`, `Needs Intervention`

### `leaid_valid_nces`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** True when `leaid` is a 7-digit numeric NCES ID. False when it is not, such as the "000000N" placeholder. Rows marked False are kept, but their ID cannot be used to link to other data.
- **Blank:** Never blank.
- **Allowed values:** `False`, `True`

### `ccd_total_enrollment`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's total enrollment from NCES CCD enrollment data, matched by NCES district ID and fiscal year.
- **Unit:** students
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_am`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of American Indian or Alaska Native students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "am" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_as`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of Asian students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "as" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_hi`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of Hispanic or Latino students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "hi" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_bl`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of Black or African American students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "bl" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_wh`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of White students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "wh" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_hp`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of Native Hawaiian or Other Pacific Islander students enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "hp" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `ccd_enroll_tr`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The number of students of two or more races enrolled in the district, from the NCES Common Core of Data (CCD) local education agency membership file. The suffix "tr" is the CCD code for this race and ethnicity group.
- **Unit:** students
- **Note:** The value is matched by NCES district ID and fiscal year. CCD school year 2018-19 is fiscal year 2019.
- **Blank:** No CCD enrollment record matched the district and year. Values exist only for fiscal years 2016-2022.

### `lea_sped_count_6_21`
- **Tables:** sped_district_with_policy
- **Type:** number
- **Meaning:** The district's count of school-age children (ages 6 to 21) with disabilities, all disability categories, from the IDEA Section 618 district-level child count. Values exist only for the school years covered by the attached files, 2020-21 and 2021-22.
- **Unit:** children
- **Blank:** No IDEA record was attached for the district and year, or the source cell held a code instead of a count. The reason is in `lea_sped_count_6_21_status`.

### `lea_sped_count_6_21_status`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The status of the district's IDEA ages 6-21 count in the U.S. Department of Education LEA child count file.
  - observed: the file reports a count.
  - suppressed_small_cell: the file reports the code -8 in place of a count.
  - flagged_questionable_quality: the file reports the code -9 in place of a count.
  - missing: the file has no count for the district and year.
  The count column is blank for every status other than observed.
- **Blank:** No IDEA record was attached for the district and year.
- **Allowed values:** `flagged_questionable_quality`, `missing`, `observed`, `suppressed_small_cell`

### `lea_sped_count_6_21_source_file`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** The IDEA Section 618 district-level child-count and educational-environments data file that the count came from. There is one file per school year (2020-21 or 2021-22).
- **Note:** The column has two possible values. Both are data file names. One ends with the school year 2020-21. The other ends with 2021-22.
- **Blank:** No IDEA record was attached for the district and year.

### `district_row_id`
- **Tables:** sped_district_with_policy
- **Type:** text
- **Meaning:** Identifier of the district-year row. Its form is PREFIX:ID|YEAR. The prefix is NCES, F33 or CENSUS. With NCES or F33, ID is the leaid. With CENSUS, ID is a Census identifier. YEAR is the fiscal year. Example: NCES:0100005|2000.
- **Blank:** Never blank.

### `formula_type`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The class of the state's special-education funding design in that fiscal year.
  - Formula: State special-education aid is computed for each district by weights, or by units computed from its counts of identified special-education pupils. A per-pupil or per-tier dollar schedule is Categorical, not Formula.
  - Cost reimbursement: The state pays a stated share of a district's approved special-education costs, or the approved cost above a local share.
  - Stipulated: The year's aid to each district is a fixed amount set by an appropriation, a listing or a freeze. It is not computed from that year's counts or costs.
  - Census-based: Aid is computed from total enrollment, through an assumed prevalence or an amount per enrolled pupil. It has no term for the identified count.
  - Categorical: A dollar amount per identified pupil or per tier, not a weight on a base. This class also covers aid per approved staff position or program unit with no term for the identified count.
  - High-cost reimbursement: The state pays only a pupil's cost above a per-pupil threshold.
  - Hybrid: Two or more special-education channels, each funded that year, that would each fall in a different class. A channel with no money that year does not count. A general foundation formula that counts special-education pupils at weight one does not count. A high-cost-only channel added on top of a main channel does not make the row Hybrid. In that case the row takes the main channel's class, and the high-cost channel goes in the high-cost columns.
  - No separate SPED allocation: No main special-education channel and no high-cost channel is funded that year. Other overlays can be funded.
- **Blank:** Never blank in sped_master_clean or sped_master_gold. In sped_formula_parameters_panel and sped_master_panel, 37 state-years are blank. For these years no class is computed, because no saved record prints the class of the year's funded main channel, or no main channel is recorded. cell_verification marks these cells NO_RECORD.
- **Allowed values:** `Categorical`, `Census-based`, `Cost reimbursement`, `Formula`, `High-cost reimbursement`, `Hybrid`, `No separate SPED allocation`, `Stipulated`

### `allocation_mechanism`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** How state special-education funds reach districts. Free text. Examples are "Resource-based", "Multiple weights", "Single weight" and "Federal pass-through".
- **Note:** For New York in fiscal years 1995-1997 the list of overlays is not complete. The state aid handbooks of those years also print declassification support services aid, public excess cost save-harmless aid, the summer component of twelve-month programs under Education Law section 4408, and aid for agency placements. These four are stored in funded_channels from fiscal year 1998.
- **Blank:** Never blank in sped_master_clean or sped_master_gold. In sped_formula_parameters_panel and sped_master_panel, 8 state-years are blank: Hawaii 1995-1996, Indiana 1995, Louisiana 1995-1996, Mississippi 1995-1996 and Virginia 1995. No main funding channel is recorded for these years. cell_verification marks these cells NO_RECORD.

### `primary_weight_value`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The headline weight in the state formula. Read it with weight_unit. When weight_unit is multiplier, it is a weight that multiplies a pupil count, and weight_basis says whether the weight is an add-on to the base or a total that includes the base. weight_basis is blank in 10 of the 605 multiplier rows. When weight_unit is divisor, it is students per support unit, not a multiplier. When weight_unit is dollar_tier, this column is blank. A factor that multiplies approved program counts, not student counts, is not stored here.
- **Unit:** set by weight_unit
- **Blank:** The state has no pupil weight schedule that year, or the row stores dollar tiers.

### `min_weight_value`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The lowest weight in the state's schedule. When weight_unit is multiplier it lies from 0.003 to 13. For Oklahoma fiscal 2023 to 2025 the speech weight sets the minimum. See OK-R03. When weight_unit is dollar_tier, it is a per-tier dollar amount.
- **Unit:** set by weight_unit
- **Note:** South Dakota: The minimum rises in FY2020 because Level 6 is flagged as not school-age from that year. Earlier years flag it as unclear.
- **Blank:** The state has no pupil weight schedule that year.

### `max_weight_value`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The highest weight in the state's schedule. It is read the same way as min_weight_value. When weight_unit is multiplier, it lies from 0.74 to 17.069.
- **Unit:** set by weight_unit
- **Blank:** The state has no pupil weight schedule that year.

### `n_weight_categories`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of separately listed entries of the state's pupil schedule in force that year that special-education status triggers and that apply to school-age pupils. In schedule_entries these are the rows with schedule_role pupil_schedule, sped_trigger yes and school_age other than no. Entries that share a numeric factor count separately. Entries for pupils below school age, program tables and ancillary staffing ratios are left out. The maximum is 31 (Virginia FY2001-2009).
- **Unit:** entries
- **Note:** Iowa FY1995-97 store three categories by convention. The schedule has no entries before FY1998.
- **Blank:** The state has no pupil schedule that year. The column is never 0. A staffing, reimbursement, census or fixed-appropriation channel with no pupil schedule has a blank count.
- **Note:** One dollar amount paid for each identified pupil counts as a schedule with one entry. Oklahoma counts the printed developmental delay line in fiscal 2023 to 2025 under OK-R03.

### `base_perpupil_amount`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The base per-pupil dollar amount that the formula weights multiply. It applies only to weight-based formulas. A severe tier or a flat special-education grant is not a base. Alaska FY1995-1998 is blank, because the law of those years sets a value for an instructional unit and not for a pupil. In most states the value is carried forward from a few anchor years, so it is not a continuous yearly series. Do not read changes within a state as a real-dollar trend unless year-specific quotes support them.
- **Unit:** US dollars per pupil, nominal
- **Blank:** Paired with a reason in base_perpupil_na_reason, except in New York FY2002, where no reason is recorded. Examples are formulas that produce no per-pupil base, a dollar schedule with no base, and years where no saved record prints the base.

### `sped_perpupil_amount`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The per-pupil special-education dollar amount printed for the year. It is either a flat grant or the mild-entry dollar amount of a dollar schedule. Computed products are not stored here.
- **Unit:** US dollars per pupil
- **Blank:** No single statewide dollar amount per identified special-education pupil is printed for the year.

### `base_perpupil_na_reason`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The reason base_perpupil_amount is blank for the state-year. The counts are rows of sped_formula_parameters_panel.
  - census_based_no_perpupil_base: the main funding is census-based and has no per-pupil base. All 193 rows have formula_type Census-based.
  - combination_no_perpupil_base: two or more funded main channels of different kinds, none with a per-pupil base. All 191 rows have formula_type Hybrid.
  - district_varying_base: the formula uses a base, but the law sets its dollar amount by district, by unit or by teacher, so no single statewide amount exists (205 rows).
  - dollar_schedule_no_base: the main funding is a schedule of dollars per identified pupil, with no base. All 101 rows have formula_type Categorical.
  - frozen_prior_year_allocation: the year's aid is a stipulated amount or an amount frozen at an earlier level. All 29 rows have formula_type Stipulated.
  - instructional_unit_value: the law sets a dollar value for one instructional unit, not for one pupil (Alaska FY1995-98, $61,000).
  - no_separate_sped_funding: the year has no separate special-education allocation. All 13 rows have formula_type No separate SPED allocation.
  - no_source: no saved record states a base amount for the year (43 rows).
  - not_found_after_search: no saved record found prints a base amount for the year (73 rows). In 35 of these rows formula_type is blank. The release does not record a difference between no_source and not_found_after_search beyond their names.
  - percentage_reimbursement_no_base: the state funding reimburses a share of costs and has no per-pupil base. All 170 rows have formula_type Cost reimbursement (136) or High-cost reimbursement (34).
  - resource_based_no_perpupil_base: the main funding pays per approved staff position or program unit, or shares a fixed pool by identified counts. All 59 rows have formula_type Categorical.
- **Blank:** A base dollar amount is present, or (New York FY2002) no reason is recorded.
- **Allowed values:** `census_based_no_perpupil_base`, `combination_no_perpupil_base`, `district_varying_base`, `dollar_schedule_no_base`, `frozen_prior_year_allocation`, `instructional_unit_value`, `no_separate_sped_funding`, `no_source`, `not_found_after_search`, `percentage_reimbursement_no_base`, `resource_based_no_perpupil_base`

### `reimbursement_rate_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The share of approved costs that the state reimburses through a cost reimbursement channel. In sped_formula_parameters_panel it is filled in 128 rows. Of these, formula_type is Cost reimbursement in 47, Hybrid in 61 and Formula in 20. It is the percentage printed in law, before any proration, for its funded channel and cost base. Agency payment or proration rates are in realized_rate_pct. A funded-enrollment threshold is not a reimbursement rate.
- **Unit:** percent (0-100)
- **Blank:** The state has no such channel that year. Where the channel exists, a blank has one of two meanings. The law appropriates a fixed sum and prints no percentage. Or a percentage may exist, but no saved text prints it.

### `census_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** For census-based formulas, the assumed special-education prevalence.
- **Unit:** percent
- **Blank:** No assumed prevalence is recorded for the state-year.

### `enrollment_cap_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The highest funded special-education enrollment, as a percent of total enrollment. The column holds only a funded-enrollment cap. A growth limit or a prevalence threshold is not a cap.
- **Unit:** percent
- **Blank:** The column is blank unless the record prints a cap.

### `high_cost_threshold`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The dollar threshold above which the state's high-cost or catastrophic fund starts to pay.
- **Unit:** US dollars, nominal
- **Blank:** The state has no funded high-cost channel that year, or the law prints no dollar threshold.

### `high_cost_rate_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The reimbursement rate for costs above high_cost_threshold. It is the statutory ceiling printed in law, not the prorated actual rate. Where the law has brackets, the stored rate is the one that matches the stored threshold.
- **Unit:** percent
- **Blank:** The state has no funded high-cost channel that year, or the law prints no percentage.

### `reform_event`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** 1 when at least one row of sped_reforms_long is attached to the state-year, and 0 otherwise. In sped_formula_parameters_panel and sped_master_panel, reform_event is 1 in exactly the 140 state-years whose reform_id is filled. The attached rows include proposals, commissions, studies and reviews as well as enacted changes. Check `reform_type` and `new_mechanism` in sped_reforms_long before you treat a flag as an enacted change. A flagged reform is not necessarily an outside shock. It is also not necessarily a change in payments.
- **Blank:** Never blank.

### `reform_id`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel, sped_reforms_long
- **Type:** text
- **Meaning:** One or more reform identifiers. Multiple identifiers are separated by a vertical bar. The format is FF_YYYY_NNN. FF is the 2-digit state FIPS code. YYYY is the effective year. NNN is a sequence number of one to three digits. It is not the row number in sped_reforms_long. Within this release reform_id is unique and is the key of sped_reforms_long. 144 of the 145 rows of sped_reforms_long are attached to a state-year of the panel. New Mexico reform `35_2019_117` is not attached to any state-year.
- **Blank:** Never blank in sped_reforms_long. In the other tables, no reform identifier is attached to the state-year.

### `weight_unit`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** How to read primary_weight_value, min_weight_value and max_weight_value in the same row.
  - multiplier: the stored numbers multiply pupil counts.
  - divisor: the stored numbers are pupils per funded unit.
  - dollar_tier: two or more per-pupil dollar tiers are stored.
  - na: no number is stored in the primary, min or max weight columns.
- **Blank:** Never blank.
- **Allowed values:** `divisor`, `dollar_tier`, `multiplier`, `na`

### `support_unit_divisor`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Students per funded support unit. This one column cannot show a full tier schedule. In every row with weight_unit divisor (87 rows of sped_formula_parameters_panel) it is filled and equals primary_weight_value as a number. It is blank in every other row.
- **Unit:** students per unit
- **Blank:** The column is blank unless the record prints a divisor.

### `param_source_type`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The source class of the row's weakest filled value cell.
  - statute: a saved statute, session law, rule or appropriation act for the year.
  - agency_record: a saved agency table, handbook, notice, worksheet or federal file for the year.
  - interpolated: a value carried from another year by record continuity (see param_interpolation_evidence), or by interpolation.
  - unknown: no class assigned, or a secondary report.
  - A source-type label alone does not verify a policy fact.
- **Blank:** Never blank.
- **Allowed values:** `agency_record`, `interpolated`, `statute`, `unknown` in sped_formula_parameters_panel and sped_master_panel. `agency_record`, `interpolated`, `statute` in sped_master_clean. `statute` in sped_master_gold.

### `param_source_year`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The publication or enactment year of the record the row's values rest on.
- **Unit:** year
- **Blank:** No source year is recorded for the row. It is blank in 1,383 of 1,581 rows of sped_formula_parameters_panel. In 1,378 of those state-years, cell_verification cites at least one document for a cell.

### `param_confidence`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** Overall confidence for the row.
  - high: every filled value cell is verified from a primary record, or derived from a record, for its own year. One exception: in 9 high rows (Mississippi FY1998-2003, Ohio FY1995-1996 and Tennessee FY1996) weight_unit is na with evidence class CONVENTION.
  - medium: every filled cell is supported (verified, derived, a named convention, or carried forward by record continuity, see param_interpolation_evidence), and at least one cell is not at the high level.
  - low: at least one filled cell rests only on a secondary source, has no record, or is contradicted and not corrected.
  - The label describes the row. It does not certify every parameter in the row. It does not prove a fact in a source record.
- **Blank:** Never blank.
- **Allowed values:** `high`, `low`, `medium` in sped_formula_parameters_panel and sped_master_panel. `high`, `medium` in sped_master_clean and sped_master_gold.

### `param_interpolation_evidence`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** Evidence for values carried between years in the row.
  - na: the row is not interpolated.
  - record_continuity: a value is carried forward from an earlier year along a chain of saved records that shows no amendment.
- **Blank:** Never blank.
- **Allowed values:** `na`, `record_continuity`

### `cost_threshold_multiplier`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** For a high-cost, cost reimbursement or circuit-breaker channel, the multiple of the state per-pupil benchmark above which reimbursement starts. For example, 4.0 means four times the benchmark. In sped_formula_parameters_panel the column is filled under every formula_type except No separate SPED allocation, and in 5 rows where formula_type is blank.
- **Unit:** multiple of the benchmark
- **Blank:** The state has no funded high-cost channel that year, or the law prints no multiple.

### `secondary_rate_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The secondary or cross-subsidy reimbursement rate of a reimbursement channel. It is the percentage printed in law, before proration. In sped_formula_parameters_panel it is filled in 305 rows, under every formula_type except No separate SPED allocation.
- **Unit:** percent
- **Blank:** The column is blank unless the record prints a secondary rate.

### `answer_status`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The status of the row's policy values.
  - answered: a value is present and sourced.
  - inferred: the value is carried forward between anchor years.
  - not_applicable: no state formula parameter exists for the row, as when formula_type is No separate SPED allocation.
  - not_found_after_search: no value was found after a documented search.
  - conflict_unresolved: two sources disagree, and neither is adopted.
  - The status describes the row, not each parameter. An answered row can still have a gap in one parameter.
- **Blank:** Never blank.
- **Allowed values:** `answered`, `conflict_unresolved`, `inferred`, `not_applicable`, `not_found_after_search`

### `realized_rate_pct`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The realized reimbursement or proration rate that a state agency printed for the year. The statutory rate stays in reimbursement_rate_pct or high_cost_rate_pct.
- **Unit:** percent
- **Blank:** No agency-printed rate is recorded for the state-year.

### `weight_basis`
- **Tables:** sped_formula_parameters_panel, sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** Whether the stored weights are add-ons to the base (additional) or total multipliers that include the base (total). It follows the printed form of the weights. Each row has one value.
- **Blank:** The stored numbers are divisors or dollar amounts, the row mixes forms, or the printed form is neither form. The column is also blank when no weights are stored.
- **Allowed values:** `additional`, `total`

### `formula_type__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for formula_type in the same state and fiscal year. The labels mean:
  - anchor_value: the cell rests directly on a primary record, or is derived from a record.
  - anchor_one_side: the value is carried forward along a proven chain from an earlier record.
  - anchor_value_medium: the value rests on another settled convention.
  - anchor_none: the cell is filled, but its value is not resolved to an anchor.
  - na: no anchor label is recorded for the cell.
  - anchor_bound: a statutory bound stored as a stand-in point value.
  - anchor_stable: the value lies between an earlier and a later source year that both hold the same value as the cell.
  - anchor_changed: the value lies between an earlier and a later source year that disagree with each other or with the cell.
  - No label proves a legal fact. A label describes one cell. Cells with other labels, for example anchor_none, can also hold values that no record settles.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `allocation_mechanism__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for allocation_mechanism. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `primary_weight_value__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for primary_weight_value. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `na`

### `min_weight_value__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for min_weight_value. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `max_weight_value__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for max_weight_value. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `n_weight_categories__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for n_weight_categories. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `na`

### `base_perpupil_amount__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for base_perpupil_amount. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_bound`, `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `sped_perpupil_amount__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for sped_perpupil_amount. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `reimbursement_rate_pct__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for reimbursement_rate_pct. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `census_pct__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for census_pct. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_value`, `na`

### `enrollment_cap_pct__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for enrollment_cap_pct. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `anchor_value_medium`, `na`

### `high_cost_threshold__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for high_cost_threshold. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `na`

### `high_cost_rate_pct__provenance`
- **Tables:** sped_formula_parameters_provenance
- **Type:** text
- **Meaning:** The provenance label for high_cost_rate_pct. See formula_type__provenance for the labels.
- **Blank:** Never blank.
- **Allowed values:** `anchor_changed`, `anchor_none`, `anchor_one_side`, `anchor_stable`, `anchor_value`, `na`

### `total_enrollment`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Total K-12 enrollment, from the NCES Common Core of Data (CCD) state file. It is the denominator for the identification rates.
- **Unit:** students
- **Blank:** Blank for every state in 2024 and 2025.

### `sped_count_6_21`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Students ages 6-21 served under IDEA Part B in the state-year. It is the IDEA Section 618 "All Disabilities" count.
- **Unit:** students
- **Blank:** Blank for every state before 2005 and in 2025. In sped_master_panel, eleven other state-years are blank: Louisiana 2020, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014.

### `sped_count_3_5`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Students ages 3-5 served under IDEA Part B Section 619. Do not add it to sped_count_6_21 to get ages 3-21. Use sped_count_3_21 instead.
- **Unit:** students
- **Blank:** Blank for every state before 2005 and in 2025. In sped_master_panel, 29 other state-years are blank, 18 of them in 2019.

### `sped_count_3_21`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Students ages 3-21 served under IDEA Part B, from the NCES Digest of Education Statistics. Where no Digest value exists, it is the sum of sped_count_6_21 and sped_count_3_5. In sped_master_panel, 987 rows have all three counts filled. In 833 of them sped_count_3_21 equals the sum. In the other 154 (Arizona, Nevada and South Carolina in 2007, and every such row of 2020-2022) it is larger than the sum by 0.4 to 7.2 percent, 4.0 percent on average.
- **Unit:** students
- **Blank:** Blank for every state in 1995-1999, 2001 and 2025. In sped_master_panel, eleven other state-years are blank: Maine 2017, Minnesota 2017, Nebraska 2016, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016 and 2017, and Wyoming 2013 and 2014.

### `sec611_allocation`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The federal IDEA Part B Section 611 allocation to the state, from US Department of Education budget tables ("Special Education -- Grants to States").
- **Unit:** US dollars, nominal
- **Blank:** Values exist for fiscal years 1997, 2003 and 2010-2025. Other years are blank. The District of Columbia and Tennessee are also blank in 1997 and 2003.

### `osep_determination`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The state's annual determination from the federal Office of Special Education Programs (OSEP), as stated in OSEP's annual determination letters.
- **Blank:** Values exist for 2014-2025. Years 1995-2013 are blank for every state.
- **Allowed values:** `Meets Requirements`, `Needs Assistance`, `Needs Intervention`

### `total_6_21`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The total number of students ages 6-21 with educational environment data reported, from the IDEA Section 618 environments data.
- **Unit:** students
- **Blank:** Values exist for 2005-2024. In sped_master_panel, twelve state-years in that span are blank: District of Columbia 2006, Louisiana 2020, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014.

### `pct_regular_80plus`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The percent of special-education students who spend 80 percent or more of the school day in the regular classroom. Source: the IDEA Section 618 environments data.
- **Unit:** percent
- **Blank:** Values exist for 2005-2024. In sped_master_panel, twelve state-years in that span are blank: District of Columbia 2006, Louisiana 2020, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014.

### `pct_regular_40_79`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The percent of special-education students who spend 40 to 79 percent of the school day in the regular classroom. Source: the IDEA Section 618 environments data.
- **Unit:** percent
- **Blank:** Values exist for 2005-2024. In sped_master_panel, twelve state-years in that span are blank: District of Columbia 2006, Louisiana 2020, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014.

### `pct_regular_lt40`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The percent of special-education students who spend less than 40 percent of the school day in the regular classroom. Source: the IDEA Section 618 environments data.
- **Unit:** percent
- **Blank:** Values exist for 2005-2024. In sped_master_panel, twelve state-years in that span are blank: District of Columbia 2006, Louisiana 2020, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014.

### `sped_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The overall special-education identification rate: sped_count_6_21 divided by total_enrollment.
- **Unit:** proportion (0 to 1)
- **Blank:** Values exist for 2005-2023. Years before 2005 have no sped_count_6_21, and 2024-2025 have no total_enrollment. In sped_master_panel, eleven other state-years are blank. They are the state-years where sped_count_6_21 is blank.

### `sped_rate_SLD`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Specific Learning Disability: the ages 6-21 count in the category divided by CCD K-12 enrollment.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_SLD is blank. In 2024 and 2025 total_enrollment is also blank.

### `sped_rate_SLI`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Speech/Language Impairment. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_SLI is blank.

### `sped_rate_OHI`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Other Health Impairment. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_OHI is blank.

### `sped_rate_AUT`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Autism. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_AUT is blank.

### `sped_rate_ID`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Intellectual Disability. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_ID is blank.

### `sped_rate_ED`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Emotional Disturbance. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_ED is blank.

### `sped_rate_DD`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The identification rate for Developmental Delay. It is computed like sped_rate_SLD.
- **Unit:** proportion (0 to 1)
- **Blank:** Blank exactly where count_DD is blank.

### `count_SLD`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Specific Learning Disability, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank for every state in 1995-2004, 2020, 2021, 2024 and 2025. Fiscal years 2020-2021 are blank because the federal files do not give an exact ages 6-21 count by category. In sped_master_panel, 13 other state-years are blank: Iowa 2019, 2022 and 2023, Maine 2017, New Mexico 2023, Vermont 2007, 2008 and 2017, Wisconsin 2016-2019 and Wyoming 2014. A blank does not mean zero.

### `count_SLI`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Speech/Language Impairment, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD.

### `count_OHI`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Other Health Impairment, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD, and also in Colorado 2008-2011.

### `count_AUT`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Autism, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD.

### `count_ID`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Intellectual Disability, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD.

### `count_ED`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Emotional Disturbance, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD.

### `count_DD`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of students ages 6-21 with Developmental Delay, from IDEA Section 618.
- **Unit:** students
- **Blank:** Blank in the same state-years as count_SLD. In sped_master_panel, count_DD is also blank in 203 further state-years in 21 states, from 2 to 18 states in each year of 2005-2019, 2022 and 2023. A blank does not mean zero.

### `n_schools_reporting`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of schools reporting Civil Rights Data Collection (CRDC) data.
- **Unit:** schools
- **Blank:** CRDC data exist only for the 2011-12, 2013-14, 2015-16, 2017-18, 2020-21 and 2021-22 school years. These columns are stored under the first calendar year of the school year (2011, 2013, 2015, 2017, 2020 and 2021), not under the fiscal year used by the other columns. Other years are blank.

### `restraint_mech_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Mechanical restraint incidents involving IDEA students, from CRDC.
- **Unit:** incidents
- **Blank:** Same as n_schools_reporting.

### `restraint_phys_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Physical restraint incidents involving IDEA students, from CRDC.
- **Unit:** incidents
- **Blank:** Same as n_schools_reporting.

### `seclusion_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Seclusion incidents involving IDEA students, from CRDC.
- **Unit:** incidents
- **Blank:** Same as n_schools_reporting.

### `restraint_total_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Total restraint incidents involving IDEA students, from CRDC.
- **Unit:** incidents
- **Blank:** Same as n_schools_reporting.

### `iss_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of IDEA students who received an in-school suspension, from CRDC. It counts students, not incidents.
- **Unit:** students
- **Blank:** Same as n_schools_reporting.

### `oss_idea`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of IDEA students who received an out-of-school suspension, from CRDC. It counts students, not incidents.
- **Unit:** students
- **Note:** The out-of-school suspension definition changed between the 2015-16 and 2017-18 collections.
- **Blank:** Same as n_schools_reporting.

### `state_sped_perpupil`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** State special-education revenue per special-education student: state_sped_revenue divided by sped_count_3_21, rounded to cents.
- **Unit:** US dollars per student
- **Note:** The numerator is F-33 item C05, state revenue for special education programs, a categorical item that can be small and is not total state special-education aid.
- **Blank:** Blank where sped_count_3_21 is blank, or where state_sped_revenue is blank or 0. A blank is not zero. 797 of 1,581 rows of sped_master_panel are filled, in 2000, 2002-2022.

### `fed_idea_perpupil`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Federal IDEA revenue per special-education student: fed_idea_revenue divided by sped_count_3_21, rounded to cents.
- **Unit:** US dollars per student
- **Blank:** Blank where sped_count_3_21 is blank, or where fed_idea_revenue is blank or 0. A blank is not zero. 1,071 of 1,581 rows of sped_master_panel are filled, in 2000, 2002-2022.

### `combined_sped_perpupil`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** State and federal special-education revenue per special-education student: the sum of state_sped_revenue (zero if blank) and fed_idea_revenue, divided by sped_count_3_21, rounded to cents.
- **Unit:** US dollars per student
- **Blank:** Blank where sped_count_3_21 is blank, where fed_idea_revenue is blank, or where the two revenues sum to 0. A blank is not zero. 1,091 of 1,581 rows of sped_master_panel are filled, in 2000, 2002-2022.

### `teacher_sal_perpupil`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Special-education teacher salary spending per special-education student: sped_teacher_salaries divided by sped_count_3_21, rounded to cents.
- **Unit:** US dollars per student
- **Blank:** Blank where sped_count_3_21 is blank, or where sped_teacher_salaries is blank or 0. A blank is not zero. 849 of 1,581 rows of sped_master_panel are filled, in 2004-2022.

### `sped_teachers_total`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The total number of special-education teachers, from IDEA Section 618 personnel data.
- **Unit:** teachers
- **Note:** Values can have decimals.
- **Blank:** Values exist for 2005-2019. In sped_master_panel every state is filled in those years. This series ends in 2019, so 2020-2025 are blank. Years before 2005 are also blank.

### `sped_teachers_fully_certified`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of fully certified special-education teachers, from IDEA Section 618 personnel data.
- **Unit:** teachers
- **Note:** Values can have decimals.
- **Blank:** Values exist for 2005-2019. In sped_master_panel every state is filled in those years. This series ends in 2019, so 2020-2025 are blank. Years before 2005 are also blank.

### `paraprofessionals`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of paraprofessional personnel in special education, from IDEA Section 618 personnel data.
- **Unit:** personnel
- **Note:** Values can have decimals.
- **Blank:** Values exist for 2005-2019. In sped_master_panel every state is filled in those years. This series ends in 2019, so 2020-2025 are blank. Years before 2005 are also blank.

### `related_services_total`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of related-services personnel, from IDEA Section 618 personnel data.
- **Unit:** personnel
- **Note:** Values can have decimals.
- **Blank:** Values exist for 2005-2019. In sped_master_panel every state is filled in those years. This series ends in 2019, so 2020-2025 are blank. Years before 2005 are also blank.

### `math_iep_prof_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The percent of students with an IEP who were proficient on the state math test, from EDFacts.
- **Unit:** percent
- **Blank:** Data exist only for 2007, 2008 and 2010.

### `read_iep_prof_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The percent of students with an IEP who were proficient on the state reading test, from EDFacts.
- **Unit:** percent
- **Blank:** Data exist only for 2007, 2008 and 2010.

### `total_idea_allocation_611_619`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The combined federal IDEA Section 611 and Section 619 allocations, from the IDEA Section 618 maintenance-of-effort and CEIS data.
- **Unit:** US dollars
- **Blank:** Values exist for 2010-2022. In sped_master_panel, Arizona 2016, New Hampshire 2018 and New Mexico 2017 are also blank.

### `ceis_required`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Coordinated Early Intervening Services (CEIS) dollars required after a disproportionality finding, from the IDEA Section 618 maintenance-of-effort and CEIS data.
- **Unit:** US dollars
- **Blank:** Values exist for 2010-2022. In sped_master_panel, 281 state-years in that span have no required CEIS amount recorded. No value is 0.

### `ceis_voluntary`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** Coordinated Early Intervening Services (CEIS) dollars spent voluntarily, from the IDEA Section 618 maintenance-of-effort and CEIS data.
- **Unit:** US dollars
- **Blank:** Values exist for 2010-2022. In sped_master_panel, 113 state-years in that span have no voluntary CEIS amount recorded. No value is 0.

### `sped_grad_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The special-education graduation rate: the number of students who graduated with a regular diploma divided by the number reported as total exiting school, from IDEA Section 618 exiting data.
- **Unit:** proportion (0 to 1)
- **Note:** The school year of the value starts in the row's `year`. `exit_outcomes_school_year` gives it. The policy columns use the fiscal year, which is the end year of the school year. From 2005 to 2007 the federal total exiting count includes students who transferred to regular education or moved and continued. From 2008 it does not. The three exit rates are not comparable across 2007 and 2008. The federal files show this in 124 of 124 state-years from 2005 to 2007 and in 768 of 768 state-years from 2008 to 2023 in which the total is printed and no category is suppressed (- counts as 0).
- **Blank:** Values exist for 2005-2023. The District of Columbia is blank in every year. Federal values for the District of Columbia exist and are not in this release. In sped_master_panel, 22 other state-years in 2005-2023 are blank: Idaho 2015, Illinois 2014-2016, Louisiana 2018, Missouri 2015-2016, New Mexico 2014-2016 and 2023, Ohio 2014, Oklahoma 2023, Pennsylvania 2016, Texas 2007, Vermont 2006-2008 and 2015-2017, and Washington 2006. Of the 13 in 2011-2016, 9 are blank because the federal file suppresses the regular-diploma count. In the other 4, Illinois 2014-2016 and Ohio 2014, the federal file prints no count (* or -).

### `sped_dropout_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The special-education dropout rate: the number of students who dropped out divided by the number reported as total exiting school, from IDEA Section 618 exiting data.
- **Unit:** proportion (0 to 1)
- **Note:** The school year of the value starts in the row's `year`. `exit_outcomes_school_year` gives it. The policy columns use the fiscal year, which is the end year of the school year. From 2005 to 2007 the federal total exiting count includes students who transferred to regular education or moved and continued. From 2008 it does not. The three exit rates are not comparable across 2007 and 2008. The federal files show this in 124 of 124 state-years from 2005 to 2007 and in 768 of 768 state-years from 2008 to 2023 in which the total is printed and no category is suppressed (- counts as 0).
- **Blank:** Values exist for 2005-2023. The District of Columbia is blank in every year. Federal values for the District of Columbia exist and are not in this release. In sped_master_panel, 15 other state-years in 2005-2023 are blank: Hawaii 2005, Illinois 2014-2016, Louisiana 2018, New Mexico 2005 and 2023, Ohio 2014, Oklahoma 2023, Texas 2007, Vermont 2006-2008 and 2017, and Washington 2006. In Hawaii 2005 and New Mexico 2005 the federal file prints x in place of the count.

### `sped_transfer_rate`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The special-education transfer rate: the number of students who transferred to regular education divided by the number reported as total exiting school, from IDEA Section 618 exiting data.
- **Unit:** proportion (0 to 1)
- **Note:** The school year of the value starts in the row's `year`. `exit_outcomes_school_year` gives it. The policy columns use the fiscal year, which is the end year of the school year. From 2005 to 2007 the federal total exiting count includes students who transferred to regular education or moved and continued. From 2008 it does not. The three exit rates are not comparable across 2007 and 2008. The federal files show this in 124 of 124 state-years from 2005 to 2007 and in 768 of 768 state-years from 2008 to 2023 in which the total is printed and no category is suppressed (- counts as 0).
- **Blank:** Values exist for 2005-2023. The District of Columbia is blank in every year. Federal values for the District of Columbia exist and are not in this release. In sped_master_panel, 17 other state-years in 2005-2023 are blank: Illinois 2014-2016, Louisiana 2018, New Mexico 2023, Ohio 2014, Oklahoma 2023, Texas 2007, Vermont 2006-2008 and 2017, and Washington 2005-2009. In Washington 2005, 2007 and 2008 the federal file prints - (data not available), and in Washington 2009 it prints x.

### `exit_outcomes_school_year`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The school year of sped_grad_rate, sped_dropout_rate and sped_transfer_rate in the row, written as YYYY-YY. It starts in the row's `year`.
- **Blank:** None of the three rates is filled.

### `discipline_total_removals`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The total number of disciplinary removals, from IDEA Section 618 discipline data.
- **Unit:** removals
- **Note:** The school year of the value starts in the row's `year`. `discipline_outcomes_school_year` gives it. The policy columns use the fiscal year, which is the end year of the school year.
- **Blank:** Values exist for 2011-2022. The District of Columbia is blank in every year. Federal values for the District of Columbia exist and are not in this release. In sped_master_panel, 9 other state-years in 2011-2022 are blank: Florida 2016, Illinois 2015, Iowa 2018, Louisiana 2020, Montana 2017, Rhode Island 2016, Vermont 2017, and Wyoming 2012 and 2016.

### `discipline_oss_gt10`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of children with disabilities whose out-of-school suspensions or expulsions total more than 10 school days in the year, from IDEA Section 618 discipline data. It counts children, not suspension events.
- **Unit:** children
- **Note:** The school year of the value starts in the row's `year`. `discipline_outcomes_school_year` gives it. The policy columns use the fiscal year, which is the end year of the school year.
- **Blank:** Values exist for 2011-2022. The District of Columbia is blank in every year. Federal values for the District of Columbia exist and are not in this release. In sped_master_panel, 17 other state-years in 2011-2022 are blank: California 2011, Illinois 2015, Iowa 2018, Maine 2011, Montana 2017, Nebraska 2011, New York 2011, Utah 2011, Vermont 2015 and 2017, Washington 2011, West Virginia 2015, Wisconsin 2011, and Wyoming 2011, 2012, 2016 and 2018.

### `discipline_outcomes_school_year`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** text
- **Meaning:** The school year of discipline_total_removals and discipline_oss_gt10 in the row, written as YYYY-YY. It starts in the row's `year`. The values equal those of the IDEA Section 618 discipline file of that school year.
- **Blank:** Neither count is filled.

### `due_process_filed`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of due process complaints filed, from IDEA Section 618 dispute resolution data.
- **Unit:** complaints
- **Blank:** Values exist for 2007-2023. Florida 2018 and Mississippi 2023 are also blank.

### `due_process_adjudicated`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of due process complaints adjudicated, from IDEA Section 618 dispute resolution data.
- **Unit:** complaints
- **Blank:** Values exist for 2007-2023. Florida 2018 and Mississippi 2023 are also blank.

### `complaints_filed`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of formal IDEA complaints filed with the state, from IDEA Section 618 dispute resolution data.
- **Unit:** complaints
- **Blank:** Values exist for 2007-2023. Florida 2018 and Mississippi 2023 are also blank.

### `mediation_requests`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of mediation requests under IDEA dispute resolution, from IDEA Section 618 dispute resolution data.
- **Unit:** requests
- **Blank:** Values exist for 2007-2023. Florida 2018 and Mississippi 2023 are also blank.

### `partc_count_birth_to_2`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel
- **Type:** number
- **Meaning:** The number of children from birth through age 2 served under IDEA Part C (early intervention), from IDEA Section 618.
- **Unit:** children
- **Blank:** Values exist for 2005-2024. In sped_master_panel every state is filled in those years. Years before 2005 and 2025 are blank.

### `litigation_active_orders`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** The number of state-specific special-education consent decrees and court orders whose effective year is on or before the row's year and that the case list marks as ongoing. The ongoing mark is one value per case, not one value per year.
- **Unit:** cases
- **Note:** The case list leaves out federal cases that apply to all states. The values in the data are 0, 1 and 2. The case list is not included in this release.
- **Blank:** Blank for states with no state-specific case in the case list. In sped_master_panel, 19 states have values in every year from 1995 to 2025, and the other 32 states are blank in every year.

### `litigation_any`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** 1 when the state has at least one state-specific special-education consent decree or court order whose effective year is on or before the row's year, so that litigation_cumulative_orders is at least 1. 0 otherwise.
- **Blank:** Blank for states with no state-specific case in the case list. In sped_master_panel, 19 states have values in every year from 1995 to 2025, and the other 32 states are blank in every year.

### `litigation_cumulative_orders`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** The number of state-specific special-education consent decrees and court orders whose effective year is on or before the row's year.
- **Unit:** cases
- **Note:** The case list leaves out federal cases that apply to all states. The values in the data are 0 to 3. The case list is not included in this release.
- **Blank:** Blank for states with no state-specific case in the case list. In sped_master_panel, 19 states have values in every year from 1995 to 2025, and the other 32 states are blank in every year.

### `moe_state_sped_appropriation`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** Despite its name, this column is not a state appropriation for IDEA Maintenance of Effort (MOE). In every filled row it equals `state_sped_revenue` of the same state and year, the state special-education categorical revenue from F-33. In sped_master_panel, 122 of the 459 filled values are zero, and 12 states, counting the District of Columbia, are zero in all nine years.
- **Unit:** US dollars, nominal
- **Blank:** Filled for fiscal years 2014-2022 only. Other years are blank.

### `moe_state_sped_pct_change_yoy`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** The percent change of moe_state_sped_appropriation from the previous fiscal year, for 2015 to 2022. It is blank when the previous year's value is zero. For 2023 to 2025 every filled value is 0 (111 rows in 37 states in sped_master_panel). moe_state_sped_appropriation is blank in those years in every table, so these zeros are not measured changes.
- **Unit:** percent
- **Blank:** Filled only in fiscal years 2015-2025. In 2015-2022 it is blank where the previous year's value is zero. In 2023-2025 it is blank for 14 states. Other years are blank.

### `total_expenditure_npefs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Total K-12 expenditure from the NCES NPEFS state files (NPEFS variable TE11). For state totals, prefer the NPEFS columns over the F-33 columns.
- **Unit:** US dollars
- **Blank:** NPEFS covers fiscal years 2001-2023. Other years are blank.

### `total_fed_revenue_npefs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** NPEFS item STR4 from the NCES NPEFS state files, the federal revenue subtotal.
- **Unit:** US dollars
- **Blank:** NPEFS covers fiscal years 2001-2023. Other years are blank.

### `total_local_revenue_npefs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** NPEFS item STR1 from the NCES NPEFS state files, the local revenue subtotal.
- **Unit:** US dollars
- **Blank:** NPEFS covers fiscal years 2001-2023. Other years are blank.

### `total_revenue_npefs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** Total K-12 revenue from the NCES NPEFS state files (NPEFS variable TR).
- **Unit:** US dollars
- **Blank:** NPEFS covers fiscal years 2001-2023. Other years are blank.

### `total_state_revenue_npefs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_state_finance_reconciled
- **Type:** number
- **Meaning:** State K-12 revenue from the NCES NPEFS state files (NPEFS variable R3).
- **Unit:** US dollars
- **Blank:** NPEFS covers fiscal years 2001-2023. Other years are blank. Within those years, only the District of Columbia is blank, in every year except 2003-2005, when its value is 0.

### `voucher_any_sped_eligible`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** 1 when the state has at least one voucher, education savings account (ESA), tax-credit scholarship or refundable tax-credit program that special-education students can use and whose start year is on or before the row's year, so that voucher_n_programs is at least 1. 0 otherwise.
- **Blank:** Blank for states with no such program in the program list. In sped_master_panel, 26 states have values in every year from 1995 to 2025, and the other 25 states are blank in every year.

### `voucher_max_amount`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** The largest non-blank maximum amount among the state's voucher or ESA programs. The programs are counted from their recorded start year. The meaning of the amount differs by program. For some programs it is the per-student cap set by statute for the program's first award year. For other programs the definition of the amount is not recorded. One value can mix both kinds.
- **Unit:** US dollars
- **Note:** The program list is not included in this release. The list has no end year, so a program that ended still counts. The data do not mark which kind of amount a value is.
- **Blank:** All of the state's started programs have no maximum amount, for example because the amount follows a formula. The column is also blank when no program has started.

### `voucher_n_programs`
- **Tables:** sped_master_clean, sped_master_gold, sped_master_panel, sped_policy_panels_long
- **Type:** number
- **Meaning:** The number of voucher, education savings account (ESA), tax-credit scholarship or refundable tax-credit programs in the state that special-education students can use and whose start year is on or before the row's year. The program list has no end year, so a program counts in every year from its start.
- **Unit:** programs
- **Note:** The values in the data are 0 to 3. Programs are counted from their recorded start year. The program list is not included in this release.
- **Blank:** Blank for states with no such program in the program list. In sped_master_panel, 26 states have values in every year from 1995 to 2025, and the other 25 states are blank in every year.

### `year_enacted`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The year the reform was enacted, as four digits. It is stored as text.
- **Blank:** Blank where the enactment year is not established.

### `year_effective`
- **Tables:** sped_reforms_long
- **Type:** number
- **Meaning:** The year the reform takes effect. A four-digit value here is matched against the panel's fiscal year to set the reform-event indicator.
- **Unit:** year
- **Blank:** Never blank.

### `reform_type`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The kind of reform event (for example, "Formula creation" or "Voucher program enacted"). sped_reforms_long also holds rows whose `reform_type` or `new_mechanism` describes a proposal, a commission, a study or a review, for example 02_2025_7 ("Proposed BSA increase"), 10_2024_35 ("Commission formed"), 33_2025_109 ("Funding increase proposed") and 54_2025_189 ("Funding gap documented"). These rows are attached to the panel like any other row and set reform_event to 1 in their state-year. Filter on `reform_type` and `new_mechanism` before you treat a row as an enacted change.
- **Blank:** Never blank.

### `old_mechanism`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** A text description of the special-education funding mechanism in place before the reform (for example, "Ad hoc appropriations").
- **Blank:** Never blank.

### `new_mechanism`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** A text description of the special-education funding mechanism in place after the reform.
- **Blank:** Never blank.

### `legislation`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The name of the act or appropriation tied to the reform (for example, "Foundation Program Act").
- **Blank:** No act or appropriation is named for the reform. 4 of 145 rows are blank.

### `source`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The source the reform record names for the reform. Values are statute citations, agencies, legislatures, published studies or URLs (for example, "ORS 327.348", "Texas Legislature" or "OSSE").
- **Blank:** No source is named for the reform. 2 of 145 rows are blank.

### `post_formula_type`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The state's funding-formula category after the reform. It uses the same categories as `formula_type`, such as Formula, Categorical, Census-based, Cost reimbursement or Hybrid.
- **Blank:** No class is recorded for the post-reform design in 3 rows. In these rows post_allocation_mechanism names only other special-education programs, with or without a high-cost overlay.
- **Allowed values:** `Categorical`, `Census-based`, `Cost reimbursement`, `Formula`, `High-cost reimbursement`, `Hybrid`, `No separate SPED allocation`, `Stipulated`

### `post_allocation_mechanism`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** A sentence describing how state special-education funds reached districts after the reform. It uses the same style as `allocation_mechanism`.
- **Blank:** Never blank.

### `post_primary_weight_value`
- **Tables:** sped_reforms_long
- **Type:** number
- **Meaning:** The headline special-education weight after the reform. How to read it depends on `post_weight_unit`.
- **Blank:** Blank exactly when post_weight_unit is dollar_tier or na. 83 of 145 rows are blank.

### `post_weight_unit`
- **Tables:** sped_reforms_long
- **Type:** text
- **Meaning:** The unit of the post-reform weight.
  - multiplier: the weight multiplies pupil counts.
  - divisor: the weight is pupils per funded unit.
  - dollar_tier: the weight is a per-pupil dollar tier.
  - na: no post-reform weight is stored.
- **Note:** Its codes match weight_unit.
- **Blank:** Never blank.
- **Allowed values:** `divisor`, `dollar_tier`, `multiplier`, `na`

### `post_reimbursement_rate_pct`
- **Tables:** sped_reforms_long
- **Type:** number
- **Meaning:** The state's special-education cost reimbursement rate after the reform.
- **Unit:** percent (0-100)
- **Blank:** Filled in 8 of 145 rows: 5 with post_formula_type Cost reimbursement, 2 Hybrid and 1 Formula. The other rows are blank.

### `total_revenue_preferred`
- **Tables:** sped_state_finance_reconciled
- **Type:** number
- **Meaning:** The state's total elementary-secondary revenue for the year. It holds the NCES NPEFS total revenue (item TR) when available. Otherwise it holds the NCES F-33 total revenue summed over the state's districts. `total_revenue_source` shows which one is used.
- **Unit:** current (nominal) dollars
- **Blank:** Neither source has a value (`total_revenue_source` is `missing`).

### `total_revenue_source`
- **Tables:** sped_state_finance_reconciled
- **Type:** text
- **Meaning:** Which source supplies `total_revenue_preferred`. `npefs` means NCES NPEFS. `f33_fallback` means NCES F-33, used when NPEFS is missing. `missing` means neither is available.
- **Blank:** Never blank.
- **Allowed values:** `f33_fallback`, `missing`, `npefs`

### `total_expenditure_preferred`
- **Tables:** sped_state_finance_reconciled
- **Type:** number
- **Meaning:** The state's total elementary-secondary expenditure for the year. It holds the NCES NPEFS total expenditure (item TE11) when available. Otherwise it holds the NCES F-33 total expenditure for the state. `total_expenditure_source` shows which one is used.
- **Unit:** current (nominal) dollars
- **Blank:** Neither source has a value (`total_expenditure_source` is `missing`).

### `total_expenditure_source`
- **Tables:** sped_state_finance_reconciled
- **Type:** text
- **Meaning:** Which source supplies `total_expenditure_preferred`. `npefs` means NCES NPEFS. `f33_fallback` means NCES F-33, used when NPEFS is missing. `missing` means neither is available.
- **Blank:** Never blank.
- **Allowed values:** `f33_fallback`, `missing`, `npefs`

### `parameter_name`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** The formula parameter column that the quote supports, such as primary_weight_value. Most names are column names of sped_formula_parameters_panel. 47 rows name 13 other formula parameters that have no column there, such as tier_i_cost_factor and pi_cap_threshold_rule.
- **Blank:** Never blank.

### `statute_quote`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** Text from the cited source. Only verbatim text, or an excerpt of verbatim pieces, that matches the cited source can support a value. A paraphrase or a table reconstruction does not. Only [...] marks an omission. A printed "..." is part of the text.
- **Note:** 52 quotes contain at least one of three kinds of character, copied from the saved text copy of the source. They are the replacement character “�”, a soft hyphen, and a control character other than tab, line feed and carriage return (for example a page break, or a character in the range U+0080 to U+009F). No quote in this column contains a numeric HTML character code.
- **Blank:** Blank exactly in the 62 rows with quote_type not_located.

### `statute_locator`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** A precise pointer into the source, such as a section number, page or table label. It is not the URL. Line numbers ("lines", "text lines", "LF") refer to lines of a saved text copy of the document, the same numbering as source_locations. The text copies are not part of this release.
- **Blank:** Blank in 5,200 of 5,804 rows, 5,165 of them verbatim rows. Every blank row identifies its document and lines through source_ids and source_locations.

### `source_url`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** A URL given for the source document. A supplied URL is a citation lead. For `not_located` rows, the URL and locator have not been verified against source text.
- **Blank:** Blank in 5,171 of 5,804 rows. These rows identify their document through source_ids.

### `retrieved_date`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** The date the source text was retrieved, written as YYYY-MM-DD.
- **Blank:** Blank in 5,091 of 5,804 rows. The filled dates fall between 2026-05-12 and 2026-10-17.

### `quote_type`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** The kind of quote in statute_quote. verbatim and excerpt can support a value when they match the cited source. Marked cuts, written [...], may occur in verbatim rows. paraphrase and table_reconstruction do not support a value. not_located marks a citation whose text was not located in a saved source. These rows have no statute_quote and no source_ids, and they do not support a value.
- **Blank:** Never blank.
- **Allowed values:** `excerpt`, `not_located`, `paraphrase`, `table_reconstruction`, `verbatim`

### `quote_row_id`
- **Tables:** statute_quotes_panel
- **Type:** text
- **Meaning:** A fixed identifier for the quote row. It does not depend on the quote text or on row order. It has the form Q58:NNNNNN (5,742 rows) or Q60:NNNNNN (60 rows, 48 of them New York, all in fiscal years 1995-2007). The release does not define the prefix.
- **Blank:** Never blank.

### `count_funded`
- **Tables:** treatment_statutory
- **Type:** number
- **Meaning:** 1 when the state's main mechanism for distributing state special-education aid pays by identified special-education pupil counts in the row's years. This includes units derived from counts, count shares of a pool, and reimbursement of district special-education costs. The mechanism is judged as written, before freezes, caps, floors and proration. 0 means the row's years are not classified as funded by identified pupil counts. The release does not state the reason for each 0, and some rows with 0 overlap state-years whose formula_type is Cost reimbursement or High-cost reimbursement (Connecticut, New Hampshire and Rhode Island).
- **Blank:** Never blank.

### `verification`
- **Tables:** treatment_statutory
- **Type:** text
- **Meaning:** A process label kept for the treatment row: `verified` or `carryover`. It does not by itself prove a statutory fact.
- **Blank:** Never blank.
- **Allowed values:** `carryover`, `verified`

### `confidence`
- **Tables:** treatment_statutory
- **Type:** text
- **Meaning:** A grade (high, medium or low) kept from the coding of the treatment row. It is process information and does not by itself prove a statutory fact.
- **Blank:** Never blank.
- **Allowed values:** `high`, `low`, `medium`

### `unverified_years`
- **Tables:** treatment_statutory
- **Type:** text
- **Meaning:** Fiscal years inside the row's declared interval for which annual evidence is missing (for example, "2019-2021"). A semicolon separates the items of a list (for example, "2012-2014;2016;2019"). Listing these years does not establish any fact about them by continuity.
- **Blank:** Blank when no year inside the interval is listed as unverified. 113 of 116 rows are blank.
- **Allowed values:** `2007-2015`, `2012-2014;2016;2019`, `2019-2021`

### `text_id`
- **Tables:** law_text, law_text_index
- **Type:** text
- **Meaning:** Identifier of the passage: state postal code and a number. The passage in `law_text`.

### `fiscal_years`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Fiscal years the database uses the passage for.

### `first_fiscal_year`
- **Tables:** law_text
- **Type:** number
- **Meaning:** First year, last year and number of years in `fiscal_years`. The years between the first and the last are not always all covered.

### `last_fiscal_year`
- **Tables:** law_text
- **Type:** number
- **Meaning:** First year, last year and number of years in `fiscal_years`. The years between the first and the last are not always all covered.

### `n_fiscal_years`
- **Tables:** law_text
- **Type:** number
- **Meaning:** First year, last year and number of years in `fiscal_years`. The years between the first and the last are not always all covered.

### `legal_reference`
- **Tables:** law_text
- **Type:** text
- **Meaning:** The law or document and the section, table or page that contains the passage. When several documents print it, each reference is followed by its fiscal years in brackets and references are separated by a vertical bar.

### `document_type`
- **Tables:** law_text
- **Type:** text
- **Meaning:** statute, session law, budget act, bill, regulation, agency document, legislative report, court decision or other. A passage printed in documents of two or three kinds names them all, separated by semicolons.

### `text`
- **Tables:** law_text
- **Type:** text
- **Meaning:** The passage. [...] marks a break in the copied lines. In most cases words are left out there. In some only a page heading or a line number stood between the lines. A vertical bar separates lines, or pieces that stand apart in the document. A section of law can go on after the passage ends. Spelling errors in old documents come from the scanned copies.

### `table_title`
- **Tables:** law_text
- **Type:** text
- **Meaning:** For text copied from a printed table: the title of the table, and what each number is. `no heading printed` marks a number that has no heading in the document.

### `table_headings`
- **Tables:** law_text
- **Type:** text
- **Meaning:** For text copied from a printed table: the title of the table, and what each number is. `no heading printed` marks a number that has no heading in the document.

### `text_type`
- **Tables:** law_text
- **Type:** text
- **Meaning:** `copied word for word`; `copied in order from a table or a page with columns`, where other words of the page stand between the copied ones; `lines of a printed schedule`; `read from a spreadsheet or an image` or `read from a spreadsheet`; or `as recorded in the database`, where we hold no copy of the document. Words after a comma say what was repaired: `words left out marked [...]`, `digits read from the page image`, `letters damaged in the scan restored from the page image`, `decimal points lost in the scan restored`, `letters damaged in the scan restored`, `damaged characters of the text copy restored`, `order of the printed columns restored`, `words added from the document`, `formula set on one line from the page image` or `spaces inside numbers closed`. `OH-0178` carries a longer note.

### `items`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Columns of `sped_formula_parameters_panel` and rules of `statute_quotes_panel` for which the database quotes the passage, with the years.

### `values`
- **Tables:** law_text
- **Type:** text
- **Meaning:** The values the database records for those columns, with the years. A value can be computed from the passage or follow a coding rule and is not always printed in it.

### `funding_programs`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Programs in `funded_channels` that the passage describes, with the `channel_id` and the years.

### `payment_schedules`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Schedules in `schedule_entries` that the passage prints, with the years.

### `years_established_by`
- **Tables:** law_text
- **Type:** text
- **Meaning:** How the document is tied to the year, for passages from `funded_channels` and `schedule_entries`. See below.

### `about_special_education`
- **Tables:** law_text
- **Type:** text
- **Meaning:** `no` for a general school funding rule that the database uses, such as the base amount per pupil.

### `check`
- **Tables:** law_text
- **Type:** text
- **Meaning:** `confirmed`, or a limit on the row with the fiscal years it concerns. See below.

### `links`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Web addresses of those documents, separated by spaces. Blank when we have no public address for the document.

### `other_source_ids`
- **Tables:** law_text
- **Type:** text
- **Meaning:** Documents the database also cites for these years in which the passage itself was not found.

### `link_id`
- **Tables:** law_text_index
- **Type:** text
- **Meaning:** Identifier of the row.

### `item`
- **Tables:** law_text_index
- **Type:** text
- **Meaning:** `funding program:`, `payment schedule:` or `rule:` and its name. Blank for columns of the panel.

### `table`
- **Tables:** law_text_index
- **Type:** text
- **Meaning:** The table that holds the entry, and its key there: `quote_row_id`, `channel_id` or `schedule_id`. `table_key` is blank when `table` is `cell_verification`, because `state`, `fiscal_year` and `column` find the row there. Both are blank for a state-year without any text.

### `table_key`
- **Tables:** law_text_index
- **Type:** text
- **Meaning:** The table that holds the entry, and its key there: `quote_row_id`, `channel_id` or `schedule_id`. `table_key` is blank when `table` is `cell_verification`, because `state`, `fiscal_year` and `column` find the row there. Both are blank for a state-year without any text.

### `link`
- **Tables:** law_text_index
- **Type:** text
- **Meaning:** `quoted`: the database quotes the passage for this entry. `cited lines`: the database quotes no passage for this value, and the passage stands at the lines that `cell_verification` cites for it, or within three lines of them. `same program`: as `cited lines`, but the passage stands at other lines of the documents. It describes a funding program or schedule from which the database builds the value. `found later`: the passage the database quotes covers another year or only part of the rule, and this passage was found when we traced the entry. `read with`: a passage that a reader needs beside the first one, such as the list of disabilities in each funding category or the sentence that creates the grant.
