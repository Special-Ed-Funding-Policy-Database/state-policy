# Loaders

- `python/load.py`: `load(table, numeric=False)` reads a table as text and stops if its declared key (in `datapackage.json`) has a blank or a duplicate. With `numeric=True` it converts the columns that `datapackage.json` types as integer or number.
- `r/load.R`: `load_table(table, numeric = FALSE)` does the same in R (needs `jsonlite`).
- `stata/load.do`: imports `sped_formula_parameters_panel` with every column as text, checks the key with `isid`, then runs `destring` on the columns that `datapackage.json` declares numeric. `state_fips` stays text. Run it as the README shows, so that Stata writes its batch log to a temporary folder. A log in the repository folder makes `tools/verify_release.py` fail.

The loaders never turn a blank cell into zero. Text mode keeps blanks as empty strings. Numeric mode converts blank numeric fields to missing.
