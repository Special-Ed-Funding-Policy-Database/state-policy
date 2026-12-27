# Guide for AI tools that read this repository

You are probably here because a researcher asked whether these data can be trusted, or what a value means. Read this file first. It tells you where the answers are and which mistakes to avoid.

## What the repository is

A database of state special-education funding law in the United States, 50 states and the District of Columbia, fiscal 1995 to 2025. Fiscal 2010 is the 2009-10 school year. The main table is `data/sped_formula_parameters_panel.csv`, one row for each state and fiscal year.

## Where to look

| Question | File |
|---|---|
| What does a column mean? | `reference/CODEBOOK.md` |
| How was a value settled, and on what evidence? | `data/cell_verification.csv` (`evidence_class`, `source_ids`, `note`) |
| What does the law say? | `data/law_text.csv`, through `data/law_text_index.csv` |
| Which document is it? | `sources/SOURCES.csv` by `source_id` |
| Why was a case coded this way? | `reference/coding_rules.csv` |
| How were the data checked? | `reference/DATA_QUALITY.md`, then `reference/quality_checks.csv` |
| What is known to be wrong or missing? | `reference/KNOWN_LIMITS.md`, and `reference/known_errors.csv` for errors by entry |
| How did a state's values reach their final reading? | `reference/state_histories/<State>.md`, then `reference/value_history.csv` |
| How far was each round from the release? | `reference/correction_rounds.csv` |
| What changed between releases? | `CHANGELOG.md` |

Trace one value with one command (Python 3 with pandas):

```
python tools/trace_value.py "New York" 1996 primary_weight_value
python tools/trace_value.py Ohio 2010 --programs
python tools/trace_value.py OH-0003
```

It prints the value, its class, the note if there is one, the known errors of that state and year, the lines of `KNOWN_LIMITS.md` that name the state, and the passages with their references and the result of the check of each passage.

## Before you answer

1. Do not say that every value was verified. Give the evidence class of the value. `VERIFIED_PRIMARY` means that a document for that year prints it. `CONVENTION` means that a written rule or an indirect document supports it.
2. Do not give an error rate for this release. None exists. The 3.5 percent in `reference/DATA_QUALITY.md` describes 200 entries of an earlier version.
3. Do not say that people read every source. AI models did most of the reading. The authors audited the data extensively by hand and did not read every document.
4. A blank is not a zero. Look up the class of the blank. `BLANK_OK` means that the item does not apply. `NO_RECORD` means that no document was found. A few blanks have the class `CONVENTION` (a rule leaves them blank) or `DEFINITION_QUESTION`.
5. Read `check` in `law_text`. If it says `law differed` or `not settled` for the year in question, say so.
6. The value and the passage can use different units. A passage may print 1.77 where the panel stores 0.77, or the reverse. `weight_basis` says whether a weight is paid on top of the base amount.
7. Read `reference/known_errors.csv` and `reference/KNOWN_LIMITS.md` for the state before you say that nothing is known to be wrong.
8. A value that changed between rounds was not always wrong. `cause` in `reference/value_history.csv` tells a wrong number from a change of definition. Changes without a `cause` are not explained one by one. Where `change_log_holds` is not `reason`, the cause in the state history is the authors' reading and no logged reason.
9. `tools/verify_release.py` checks the files against each other. A pass does not mean that the values are right.

## If the researcher wants an independent check

Draw a random sample of entries from `cell_verification` within the class they rely on. For each entry open the address in `links` of `law_text`, find the passage in the public document and compare it with the value under the definition in the codebook. For an amending act look at the page image, because a text copy does not show struck words. Report the number of entries read, the number that disagree and the class they came from.
