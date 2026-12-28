# How we checked these data

This file is for researchers who want to decide how far to trust a value, and for the AI tools they use. It says what we did, what we found and what we did not check. [`quality_checks.csv`](quality_checks.csv) lists each check with its numbers. [`coding_rules.csv`](coding_rules.csv) prints the 289 coding rules, with the reason and, for all but ten, the reading we rejected. Where a rule says "[an earlier rule]", it refers to a working rule that is not among the rules in force.

## In short

- AI models from Anthropic (Claude) and OpenAI (GPT) found the laws, searched more than 300,000 saved pages and recorded the terms of each formula. Models from Google (Gemini) gave a further reading in two checks. Programs computed the values that follow from printed numbers. We audited the data extensively by hand, above all in the earlier versions. The rows of `quality_checks.csv` that name the authors list that work. We did not read the source document for every entry ourselves.
- The policy table has 19 columns that record the law, which makes 30,039 entries. Every one has an evidence class. The other columns name the state and year, count reforms or describe the source. Of the 4,932 numeric entries with a value, 2,828 are printed in a document for that fiscal year, 149 are computed from numbers printed in such documents, and 1,955 follow a written coding rule or come from a document that we tie to the year indirectly.
- We do not have an error rate for this release. The one random audit of this kind read 200 entries before the final reading of the database and found a clear error of fact in about 3.5 percent of them.
- The first correction changed the Alabama formula class for fiscal 2024 and the Oklahoma minimum weight for fiscal 2023 to 2025. No rate and no `primary_weight_value` was among the errors in the main policy table. Kentucky's fiscal 2001 base amount is still open because two official documents give different figures. [See the corrected and open entries.](KNOWN_LIMITS.md#errors-found-after-the-release)

## How a value got here

An example is `primary_weight_value` for Ohio in fiscal 2010, which is 0.7374.

1. A model looked for the documents that set or print Ohio's formula for that year, saved a copy and copied the passage that states the weight.
2. A program compared the copied passage with the saved document.
3. The value was recorded with its class, its document and its lines in `cell_verification`.
4. The written definitions decide what the column holds. Ohio paid its weights on top of the base amount, so `weight_basis` is `additional`.
5. `law_text` prints the passage and `law_text_index` ties it to the value.

To follow any value yourself, run

```
python tools/trace_value.py Ohio 2010 primary_weight_value
```

## What we did, in order

**1. A first version and our own checks (May to October 2026).** The first version combined published surveys with values that AI models had reported. We compared child counts, enrollment and federal grants with the federal tables, read state statutes and agency documents, and corrected the records where they were wrong. The federal grants for fiscal 2022 were about 15 percent too high. Seven reform codes had no enacted law behind them. We removed 318 base amounts in 13 states that could not be dollars per pupil. In Maine the models had reported a weight between 1.20 and 1.40, and the statute says 1.5. From then on a model had to copy the passage that supports a value (48 of the 5,804 passages in `statute_quotes_panel` are a paraphrase and are marked), record where it stands, prefer laws and agency documents to surveys, and record what it could not find.

**2. Audits by a second company's models (May to September 2026).** Models from OpenAI audited the work of models from Anthropic, and the reverse. The early samples were poor. In one of them 6 of 72 entries were wrong. Later corrections were audited before they entered the database, and several were rejected more than once.

**3. A new reading of every state (September and October 2026).** A model read 200 random entries first. About 3.5 percent held a clear error of fact, about 9 percent held a number that belonged in another column, and about 20 percent depended on a definition that nobody had written. We then wrote one definition for every column and read the whole database again under those definitions. 4,312 entries changed. 430 of these changes corrected or removed a wrong value. Most of the others came from the definitions. We then searched for documents for 2,535 entries that were still blank. A model of a second company judged each finding. A recheck of 70 accepted findings disputed three and found no wrong number.

**4. Checks of the release (November and December 2026).** Two separate builds gave the same files. A program compared 41,754,570 public cells with the working database. Models of two companies audited the built release, and the errors they found were corrected before publication.

**5. The text of the law (December 2026).** We printed the passages that the database quotes in `law_text`. A program compared each one again with the saved document, and other models read it against the document and noted the years in which the law differed. That work led to the list of errors found after the release. [`LAW_TEXT.md`](LAW_TEXT.md) describes it.

**6. The exercise repeated (December 2026).** We asked whether another reader of the printed law would reach the same values. Models of two companies received the passages, the column definitions and the coding rules for 102 state-years, two in each state, and did not see our values. Of 1,836 entries, 1,689 came out the same in at least two of three readings and 1,642 in all three. In 98 entries at least one reading gave a different answer. We traced how each of the 98 had been decided. In 86 the reader had not applied a coding rule, in 8 the reader was wrong, and in 4 the text the reader received was not enough. None was an error of the database. A second test gave a model the saved documents in place of our passages for 24 state-years. 409 of 432 entries came out the same, 10 stayed open and 13 differed, and again none was an error of the database.

These tests show that the law printed here, read with the written rules, leads back to the stored values. They do not show that the documents are complete. They also show why the rules matter. A reader who does not use [`coding_rules.csv`](coding_rules.csv) will reach other values for some entries.

**7. First correction after release (December 27, 2026).** Seven AI models from three companies read the same records without seeing the stored value. One AI model traced the decision history of each entry. We held a second and a third vote on fuller records and page images. We changed a value only if all seven gave the same new value and the decision history held no unanswered reason for the old value. Entries without agreement stayed. [See the change table.](../changes/v1.1.0.csv)

## How the values converged

The first version was a poor guide to the law. Of the 5,786 numbers in the release (15 columns, because the count of weights is included here and is not among the 4,932 above), 27 percent already stood in the version of March 2026. The table follows them to v1.0.0.

| Round | Dates | What we did | Numbers already as in the release | Other numbers stored |
|---|---|---|---:|---:|
| R01 | 2026-03-07 | First version, from published surveys and values reported by AI models | 1,549 (26.8%) | 4,401 |
| R03 | 2026-05-02 to 2026-05-03 | First formal version | 1,701 (29.4%) | 3,811 |
| R09 | 2026-07-16 | High-cost thresholds and severe weights moved out of the wrong columns in 7 states | 1,870 (32.3%) | 3,190 |
| R17 | 2026-09-22 | Corrections state by state, the last of them in New York and Oklahoma | 2,188 (37.8%) | 2,714 |
| R19 | 2026-09-28 to 2026-09-30 | Formula classes set again from the law | 2,195 (37.9%) | 2,683 |
| R20 | 2026-10-06 to 2026-10-08 | One written definition for each column. Values without a document taken out | 3,284 (56.8%) | 797 |
| R21 | 2026-10-09 | Every state read again under the definitions | 5,170 (89.4%) | 43 |
| R25 | 2026-10-11 | Last searches for documents and rulings on open cases | 5,755 (99.5%) | 27 |
| R28 | 2026-11-30 | Last reading before publication | 5,786 (100.0%) | 4 |
| R29 | 2026-12-01 | Release v1.0.0 | 5,786 (100.0%) | 0 |

The share moved little until October, although we corrected hundreds of entries. We were correcting entries one at a time while the columns had no written definitions, so one column could hold a base amount in one state and a payment per pupil in another. The large step came when we wrote one definition for each column and read every state again under it. An earlier number that differs from the release was therefore not always wrong. After October 11, 99.5 percent of the numbers did not change again.

- [`correction_rounds.csv`](correction_rounds.csv) describes all 30 rounds.
- [`value_history.csv`](value_history.csv) covers the main policy table (`sped_formula_parameters_panel`). It gives the value before and after each recorded change. [`changes/`](../changes/) lists the changes of every table since v1.0.0. `change_log_holds` says whether the change log gives a reason for the change (`reason`), a standard note on how the value was checked (`check note`), a reference to a working file (`reference`) or nothing (`nothing`).
- [`state_histories/`](state_histories/) holds one account for each state. It says how the state paid in each period, which values were wrong, how we found it and which law, document or rule settled it. The accounts explain 3,507 of the 4,557 changes. The others are listed without a cause.

### How we checked the state histories

AI models wrote the causes in the state histories, and other models then read all 556 turning points against the change log, the project log, the law and the rules. 391 held, 126 had a small fault and 39 said something false. The usual faults were a stored value restated wrongly and a cause that no record states. We corrected all the faults they reported. A program now prints the tables of stored values and the years.

A new reader then read a random sample of 70 turning points, 40 that had been corrected and 30 that had not. The reader found 2 false and 26 with a small fault. We traced each one. One of the 2 was right, because a verification note that the reader did not have supports it. We corrected the other and 24 of the 26 small faults. The last two needed no change of the text. 11 of the 30 uncorrected turning points had a small fault, so expect one in about a third of the accounts we did not read again.

Most of the small faults give one cause for a group of changes when the change log states it for only some of them. Each turning point therefore shows what the change log holds. In the sample, 1 of 10 accounts had a fault where the log gives a reason for every change, 18 of 33 where it gives a reason for some and 8 of 27 where it gives none. Of the 4,557 changes, 1,621 have a reason in words or a quotation, 1,492 have a standard note on how the value was checked, 685 have a reference to a working file and 759 have nothing. A stated cause is our reading wherever the log gives no reason. The passages of the law and the coding rules are the better evidence there.

## What failed

We keep this list because it shows what the checks can miss.

- The first design for reading every state failed. In three states almost no item could be checked or confirmed. We changed the design and started again.
- Two readers accepted laws of New York under the wrong fiscal year. A later audit found it.
- The text copy of an act does not show struck words, vetoed items or damaged digits. Most of the errors found after the release come from this. The page image shows them.
- A checking program can approve what it was not written to test. We planted errors to find such gaps, and the first rounds missed some.
- A program that repaired damaged characters in `law_text` deleted a minus sign from a passage of Oregon law. An audit of the programs found it before publication, and the program now compares the digits and signs before and after each repair and stops if one is lost.
- We tried other models as judges and dropped three of them, because they failed a test or found nothing new.

## What we did not check

- 761 of the 11,079 entries with a value have no passage in `law_text`. Almost all of them are the unit of the weights stored as `na`, because the state has no weights. For the others use the documents that `cell_verification` cites for them.
- 18,209 of the 38,337 links in `law_text_index` were made by a program from the lines or the program that the database cites, and nobody read them one by one.
- No person has read the document behind every entry.
- We planned to read by hand the sources of five states for each of several years, and the law behind the reforms of 15 states. We did not complete those readings.
- Two models can misread a passage in the same way. A second reading lowers that risk and does not remove it.
- The search for payments that are missing from `funded_channels` covered 527 of the 1,581 state-years. It did not cover Delaware, Idaho, Indiana, Kentucky, Louisiana, Nebraska, Ohio, Oklahoma and Rhode Island.
- 1,163 numeric entries are blank because we found no document that gives the value. The class is `NO_RECORD`. It does not mean that the state had no such rule.
- For 62 of the 5,804 passages in `statute_quotes_panel` we could not locate the text in a source document.
- `tools/verify_release.py` tests that the files are complete and agree with each other. It does not test a value against the law.

## Which entries to trust for what

| `evidence_class` | Meaning | Entries | Use |
|---|---|---:|---|
| `VERIFIED_PRIMARY` | Printed in a document for that fiscal year | 3,165 | The strongest class. Read the passage if your result rests on one state. |
| `DERIVED` | Computed from numbers printed in documents | 2,825 | Depends on the printed numbers and on the rules in `coding_rules.csv` for that state and column. |
| `CONVENTION` | Follows a written coding rule, or a document tied to the year indirectly | 5,303 | Read the rules for that state and column in `coding_rules.csv`. Test your result without these entries. 214 of them are blank. |
| `BLANK_OK` | Blank because the item does not apply | 17,466 | A true blank. |
| `NO_RECORD` | Blank because no document was found | 1,270 | Missing, not zero. |
| `DEFINITION_QUESTION` | Blank because the law does not fit the column | 10 | All are `weight_basis` in Pennsylvania from fiscal 2015 on. |

## Report an error

Open an issue with the state, the fiscal year, the column and the passage of the law. We trace how the entry was decided before we change it, and each change is written in [`../CHANGELOG.md`](../CHANGELOG.md).
