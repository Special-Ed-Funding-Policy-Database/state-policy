# State special-education funding policy database

Version v1.0.0. The main branch can be ahead of the last release. CHANGELOG.md lists the differences. The tables cover 51 jurisdictions, the 50 states and the District of Columbia, from FY1995 to FY2025. Some tables cover fewer jurisdictions or a different range of years (see the coverage note below the table list). The tables record policy values, evidence classes, and gaps. Five tables cite source records by identifier (`source_id` or `source_ids`). Each identifier is an entry of the source registry. The identifier is blank in 817 of their 80,540 rows. `law_text` prints the passages of law and cites the same registry. The known limits of the release, with the errors found so far, are in [`reference/KNOWN_LIMITS.md`](reference/KNOWN_LIMITS.md).

## Tables

| Table | Rows | Columns |
|---|---:|---:|
| `annual_applicability` | 26,758 | 7 |
| `bls_oes_sped_teachers_state_year` | 1,058 | 5 |
| `bls_qcew_k12_state_year` | 490 | 8 |
| `cell_verification` | 30,039 | 8 |
| `funded_channels` | 7,659 | 18 |
| `law_text` | 6,731 | 23 |
| `law_text_index` | 39,214 | 13 |
| `npefs_state_finance_panel` | 1,173 | 9 |
| `reforms_statutory` | 14 | 8 |
| `schedule_entries` | 10,280 | 23 |
| `sped_district_with_policy` | 408,745 | 99 |
| `sped_formula_parameters_panel` | 1,581 | 30 |
| `sped_formula_parameters_provenance` | 1,581 | 16 |
| `sped_master_clean` | 1,544 | 114 |
| `sped_master_gold` | 920 | 114 |
| `sped_master_panel` | 1,581 | 114 |
| `sped_policy_panels_long` | 1,315 | 11 |
| `sped_reforms_long` | 145 | 15 |
| `sped_state_finance_reconciled` | 1,581 | 17 |
| `statute_quotes_panel` | 5,804 | 12 |
| `treatment_statutory` | 116 | 8 |

Coverage differs by table. `sped_master_gold` has 49 jurisdictions (no New York or Vermont). `schedule_entries` has 45 (no Connecticut, Kansas, Montana, Nebraska, Rhode Island or Vermont). `sped_reforms_long` has 49 (no Oklahoma or Virginia). `bls_qcew_k12_state_year` has 49 (no District of Columbia or Hawaii) and covers 2014 to 2023. `reforms_statutory` has 7 states and reaches FY2026 for Washington. `sped_policy_panels_long` has rows from 1995 for 37 jurisdictions and from 2014 for the other 14. `sped_district_with_policy` covers FY2000 to FY2022. `npefs_state_finance_panel` and `bls_oes_sped_teachers_state_year` cover 2001 to 2023. `treatment_statutory` covers FY2000 to FY2025.

`sped_formula_parameters_panel` holds the formula parameters, one row per state and fiscal year. `sped_master_panel` adds enrollment, child counts, finance and outcome series to the same rows. `sped_master_clean` contains the 1,544 rows of `sped_master_panel` with `param_confidence` high or medium. `sped_master_gold` contains the 920 of those rows with `param_source_type` statute. The selection uses only these two columns. Every column is defined in [`reference/CODEBOOK.md`](reference/CODEBOOK.md). The 2,539 source registry entries (2,416 distinct files) are in [`sources/SOURCES.csv`](sources/SOURCES.csv) (see [`sources/README.md`](sources/README.md)).

`law_text` prints the text of the law behind the policy values, once for each passage, with its legal reference and the fiscal years it covers. `law_text_index` links each passage to the state, the year and the entry that rests on it. See [`reference/LAW_TEXT.md`](reference/LAW_TEXT.md).

## How the data were checked

AI models found and read the laws and checked the work of other models, programs computed the values that follow from printed numbers, and we audited the data extensively by hand. The 19 columns of `sped_formula_parameters_panel` that record the law hold 30,039 entries. Each has an evidence class in `cell_verification` that says whether a document prints the value, a rule produces it or no document was found.

- [`reference/DATA_QUALITY.md`](reference/DATA_QUALITY.md) says what we checked, what failed and what we did not check.
- [`reference/quality_checks.csv`](reference/quality_checks.csv) lists each check with its numbers.
- [`reference/coding_rules.csv`](reference/coding_rules.csv) prints the 289 coding rules, with the reason and, for all but ten, the reading we rejected.
- [`reference/state_histories/`](reference/state_histories/) tells for each state how the values changed, which were wrong and what settled them. [`reference/correction_rounds.csv`](reference/correction_rounds.csv) shows how the database converged on the release.
- [`AGENTS.md`](AGENTS.md) is a guide for an AI tool that reads this repository for you.

To see how one value was settled and to read the law behind it, run `python tools/trace_value.py Ohio 2010 primary_weight_value`.

## Files

The tables are in `data/` as CSV (`sped_district_with_policy` as gzip CSV). Each GitHub release also carries every table as a Parquet file. `MANIFEST.csv` gives the size and SHA-256 of every file except itself and those in `docs/`, `loaders/` and `examples/`, which may change between releases, and the rows and columns of every table. Run `python tools/verify_release.py` to check a copy (add `--strict` after downloading the release's Parquet files into `release_assets/`).

## Load the data

Run the commands from the root folder of a checkout of the tag: `git clone --branch v1.0.0 https://github.com/Special-Ed-Funding-Policy-Database/state-policy.git && cd state-policy`. Python needs version 3.10 or later with `pandas` 2.2 or later and `pyarrow` 15 or later (`pip install "pandas>=2.2" "pyarrow>=15"`). R needs `jsonlite`. Stata needs no package.

Every value is stored as text. A blank cell means that no value is recorded. It is never a zero. Two kinds of stored zero are known not to be measured values. They are `moe_state_sped_pct_change_yoy` in 2023-2025 and `annual_mean_wage_sped` for Hawaii 2011. Treat them as missing. The zeros of `iss_idea` and `oss_idea` for Hawaii 2020 are not confirmed (see [`reference/KNOWN_LIMITS.md`](reference/KNOWN_LIMITS.md)).

```python
from loaders.python.load import load
panel = load("sped_formula_parameters_panel", numeric=True)
```

R: `source("loaders/r/load.R"); panel <- load_table("sped_formula_parameters_panel", numeric = TRUE)`.

Stata, interactive: `do loaders/stata/load.do`. Stata in batch, with the log in a temporary folder:

```
repo="$PWD"; dofile="loaders/stata/load.do"; (cd "$(mktemp -d)" && stata-mp -b do "$repo/$dofile" "$repo")
```

The Python loader was tested with Python 3.13 and pandas 2.2.3, and the R loader with R 4.6.1 and jsonlite 2.0.0. Each read every table from its CSV file. The Stata loader was tested with Stata/MP 17 and reads `sped_formula_parameters_panel`. `python examples/load_and_join.py` loads the policy table and joins it to the master table.

## Who can change this repository

Only the two maintainers, Jafar Khaksar (`jafarkhaksar`) and R. Alan Seals (`alanseals`), change the files in this repository. Anyone can comment. To report a wrong value or a missing source, open an issue with one of the forms. To ask a question, use the Discussions page. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Cite

See [`CITATION.cff`](CITATION.cff). Please cite the release you used, for example v1.0.0.

## License

CC BY 4.0 applies to the project's original contributions to these data ([`LICENSE_DATA.md`](LICENSE_DATA.md)). It covers `data/`, `release_assets/`, `sources/`, `crosswalks/`, `reference/`, `docs/`, `changes/`, `MANIFEST.csv`, `datapackage.json` and the Markdown files in the root. MIT covers the code and its documentation in `tools/`, `loaders/`, `examples/` and `.github/`, with its workflows and forms ([`LICENSE_CODE`](LICENSE_CODE)). Third-party material retains its applicable terms ([`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)).
