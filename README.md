# State special-education funding policy database

Version v1.0.0. The tables cover 51 jurisdictions from FY1995 to FY2025. They record policy values, evidence classes, and gaps. Source identifiers are supplied where available. The known limits of the release are in [`reference/KNOWN_LIMITS.md`](reference/KNOWN_LIMITS.md).

## Tables

| Table | Rows | Columns |
|---|---:|---:|
| `annual_applicability` | 26,758 | 7 |
| `bls_oes_sped_teachers_state_year` | 1,058 | 5 |
| `bls_qcew_k12_state_year` | 490 | 8 |
| `cell_verification` | 30,039 | 8 |
| `funded_channels` | 7,653 | 18 |
| `npefs_state_finance_panel` | 1,173 | 9 |
| `reforms_statutory` | 14 | 8 |
| `schedule_entries` | 10,281 | 23 |
| `sped_district_with_policy` | 408,745 | 99 |
| `sped_formula_parameters_panel` | 1,581 | 30 |
| `sped_formula_parameters_provenance` | 1,581 | 16 |
| `sped_master_clean` | 1,544 | 114 |
| `sped_master_gold` | 920 | 114 |
| `sped_master_panel` | 1,581 | 114 |
| `sped_policy_panels_long` | 1,315 | 11 |
| `sped_reforms_long` | 145 | 15 |
| `sped_state_finance_reconciled` | 1,581 | 17 |
| `statute_quotes_panel` | 5,802 | 12 |
| `treatment_statutory` | 116 | 8 |

`sped_formula_parameters_panel` holds the formula parameters, one row per state and fiscal year. `sped_master_panel` adds enrollment, child counts, finance and outcome series to the same rows. In v1.0.0, clean contains the 1,544 rows with high or medium confidence. Gold contains the 920 of those rows marked `statute`. The subsets retain historical provenance labels. Every column is defined in [`reference/CODEBOOK.md`](reference/CODEBOOK.md). The 2,538 source registry entries (2,415 distinct files) are in [`sources/SOURCES.csv`](sources/SOURCES.csv) (see [`sources/README.md`](sources/README.md)).

## Files

The tables are in `data/` as CSV (`sped_district_with_policy` as gzip CSV). Each GitHub release also carries every table as a Parquet file. `MANIFEST.csv` gives the size and SHA-256 of every file except itself and those in `docs/`, `loaders/` and `examples/`, which may change between releases, and the rows and columns of every table. Run `python tools/verify_release.py` to check a copy (add `--strict` after downloading the release's Parquet files into `release_assets/`).

## Load the data

Run the commands from the root folder of a checkout of the tag: `git clone --branch v1.0.0 https://github.com/Special-Ed-Funding-Policy-Database/state-policy.git && cd state-policy`. Python needs version 3.10 or later with `pandas` 2.2 or later and `pyarrow` 15 or later (`pip install "pandas>=2.2" "pyarrow>=15"`). R needs `jsonlite`. Stata needs no package.

Every value is stored as text. A blank cell means that no value is recorded. It is never a zero.

```python
from loaders.python.load import load
panel = load("sped_formula_parameters_panel", numeric=True)
```

R: `source("loaders/r/load.R"); panel <- load_table("sped_formula_parameters_panel", numeric = TRUE)`. 

Stata, interactive: `do loaders/stata/load.do`. Stata in batch, with the log in a temporary folder:

```
repo="$PWD"; dofile="loaders/stata/load.do"; (cd "$(mktemp -d)" && stata-mp -b do "$repo/$dofile" "$repo")
```

The Python, R and Stata loaders were run on this release. `python examples/load_and_join.py` loads the policy table and joins it to the master table.

## Who can change this repository

Only the two maintainers, Jafar Khaksar (`jafarkhaksar`) and R. Alan Seals (`alanseals`), change the files in this repository. Anyone can comment. To report a wrong value or a missing source, open an issue with one of the forms. To ask a question, use the Discussions page. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Cite

See [`CITATION.cff`](CITATION.cff). Please cite the release you used, for example v1.0.0.

## License

CC BY 4.0 applies to the project's original contributions to these data ([`LICENSE_DATA.md`](LICENSE_DATA.md)). It covers `data/`, `release_assets/`, `sources/`, `crosswalks/`, `reference/`, `docs/`, `changes/`, `MANIFEST.csv`, `datapackage.json` and the Markdown files in the root. MIT covers the code and its documentation in `tools/`, `loaders/`, `examples/` and `.github/`, with its workflows and forms ([`LICENSE_CODE`](LICENSE_CODE)). Third-party material retains its applicable terms ([`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)).
