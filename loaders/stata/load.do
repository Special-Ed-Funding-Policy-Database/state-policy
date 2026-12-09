* Load sped_formula_parameters_panel and check its key.
* Interactive, from the repository root:  do loaders/stata/load.do
* In batch, start Stata in a temporary folder and give the repository folder as the argument (see README.md).
* Every column is read as text. destring runs only on the columns that datapackage.json declares numeric.
* state_fips stays text. A blank cell of a numeric column becomes missing (.), never zero.
args root
if `"`root'"' == "" local root "."
local file "data/sped_formula_parameters_panel.csv"
import delimited using `"`root'/`file'"', varnames(1) stringcols(_all) encoding(utf-8) bindquotes(strict) clear
isid state fiscal_year
destring fiscal_year primary_weight_value min_weight_value max_weight_value n_weight_categories base_perpupil_amount ///
    sped_perpupil_amount reimbursement_rate_pct census_pct enrollment_cap_pct high_cost_threshold high_cost_rate_pct ///
    reform_event support_unit_divisor param_source_year cost_threshold_multiplier secondary_rate_pct realized_rate_pct, replace
confirm string variable state_fips
* For the master, the key is state and year:
* import delimited using "data/sped_master_panel.csv", varnames(1) stringcols(_all) encoding(utf-8) bindquotes(strict) clear
* isid state year
