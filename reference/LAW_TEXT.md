# The text of the law behind the policy database

The policy database records what each state's special-education funding law says as numbers and categories. These two tables print the law itself, with a legal reference for each passage, and link every passage to the database entries that rest on it. They cover the 50 states and the District of Columbia from fiscal 1995 through fiscal 2025, including the states and years for which no single statewide payment can be calculated. Fiscal 1995 is the 1994-95 school year.

- `law_text.csv` has 6,731 rows. Each row is one distinct passage in a state. The text is printed once. `fiscal_years` lists every fiscal year the database uses that passage for, for example `1998-2003; 2005`.
- `law_text_index.csv` has 39,214 rows. Each row lists a passage for a value, program or schedule or records why no passage is shown.

## Where the tables stand in the database

| Step | Tables | Joined by |
|---|---|---|
| 1. The documents | `sources/SOURCES.csv` | `source_id` |
| 2. The text of the law | **`law_text`** | `source_ids` to step 1, `text_id` to the index |
| 3. What the text was read for | `statute_quotes_panel`, `funded_channels`, `schedule_entries` | `table` and `table_key` in **`law_text_index`** |
| 4. How each value was settled | `annual_applicability`, `cell_verification` | `state`, `fiscal_year`, `column` |
| 5. The values | `sped_formula_parameters_panel` | `state`, `fiscal_year`; the value is also in the index |
| 6. The values beside enrollment, counts and spending | `sped_master_panel`, `sped_district_with_policy`, and the reform tables | `state` and the year |

## From a value to the law

`sped_formula_parameters_panel` records a value of `primary_weight_value` for Ohio in fiscal 2010. In `law_text_index`, keep `state` = Ohio, `fiscal_year` = 2010 and `column` = primary_weight_value. The row gives a `text_id`. The row of `law_text` with that `text_id` holds the text and the reference.

```python
from loaders.python.load import load
law = load("law_text"); index = load("law_text_index")
rows = index[(index.state == "Ohio") & (index.fiscal_year == "2010") & (index.column == "primary_weight_value")]
print(rows.merge(law[["text_id", "legal_reference", "text"]], on="text_id"))
```

## From the law to the values

Take a `text_id`. Its rows in `law_text_index` list every state-year value, funding program, rule and payment schedule that rests on the passage. `table` and `table_key` lead to the row of the database that quotes it.

```python
index[index.text_id == rows.text_id.iloc[0]][["fiscal_year", "column", "item", "value", "table", "table_key"]]
```

## Columns of `law_text.csv`

| Column | Meaning |
|---|---|
| `text_id` | Identifier of the passage: state postal code and a number. |
| `state` | State or the District of Columbia. |
| `fiscal_years` | Fiscal years the database uses the passage for. |
| `first_fiscal_year`, `last_fiscal_year`, `n_fiscal_years` | First year, last year and number of years in `fiscal_years`. The years between the first and the last are not always all covered. |
| `legal_reference` | The law or document and the section, table or page that contains the passage. When several documents print it, each reference is followed by its fiscal years in brackets and references are separated by a vertical bar. |
| `document_type` | statute, session law, budget act, bill, regulation, agency document, legislative report, court decision or other. A passage printed in documents of two or three kinds names them all, separated by semicolons. |
| `text` | The passage. [...] marks a break in the copied lines. In most cases words are left out there. In some only a page heading or a line number stood between the lines. A vertical bar separates lines, or pieces that stand apart in the document. A section of law can go on after the passage ends. Spelling errors in old documents come from the scanned copies. |
| `table_title`, `table_headings` | For text copied from a printed table: the title of the table, and what each number is. `no heading printed` marks a number that has no heading in the document. |
| `text_type` | `copied word for word`; `copied in order from a table or a page with columns`, where other words of the page stand between the copied ones; `lines of a printed schedule`; `read from a spreadsheet or an image` or `read from a spreadsheet`; or `as recorded in the database`, where we hold no copy of the document. Words after a comma say what was repaired: `words left out marked [...]`, `digits read from the page image`, `letters damaged in the scan restored from the page image`, `decimal points lost in the scan restored`, `letters damaged in the scan restored`, `damaged characters of the text copy restored`, `order of the printed columns restored`, `words added from the document`, `formula set on one line from the page image` or `spaces inside numbers closed`. `OH-0178` carries a longer note. |
| `items` | Columns of `sped_formula_parameters_panel` and rules of `statute_quotes_panel` for which the database quotes the passage, with the years. |
| `values` | The values the database records for those columns, with the years. A value can be computed from the passage or follow a coding rule and is not always printed in it. |
| `funding_programs` | Programs in `funded_channels` that the passage describes, with the `channel_id` and the years. |
| `payment_schedules` | Schedules in `schedule_entries` that the passage prints, with the years. |
| `years_established_by` | How the document is tied to the year, for passages from `funded_channels` and `schedule_entries`. See below. |
| `about_special_education` | `no` for a general school funding rule that the database uses, such as the base amount per pupil. |
| `check` | `confirmed`, or a limit on the row with the fiscal years it concerns. See below. |
| `source_ids` | Entries of `sources/SOURCES.csv` that contain the passage, separated by semicolons. |
| `source_locations` | Lines of our saved text copies that hold the passage, in the order of `source_ids`. A semicolon separates documents. A comma separates the places where the passage stands within one document, for example `214-218,231`. Where a document prints only part of the passage, the lines are those of that part. For the Alabama act for fiscal 2024 (AL-0079) the numbers are the line numbers printed in the act. |
| `links` | Web addresses of those documents, separated by spaces. Blank when we have no public address for the document. |
| `other_source_ids` | Documents the database also cites for these years in which the passage itself was not found. |

## Columns of `law_text_index.csv`

| Column | Meaning |
|---|---|
| `link_id` | Identifier of the row. |
| `state`, `fiscal_year` | State and fiscal year of the database entry. |
| `column` | Column of `sped_formula_parameters_panel`, the same name as `column` in `cell_verification` and `annual_applicability`. Blank for programs, rules and schedules. |
| `item` | `funding program:`, `payment schedule:` or `rule:` and its name. Blank for columns of the panel. |
| `value` | The value in `sped_formula_parameters_panel`. Blank for programs, rules and schedules. Also blank in the few rows of a column whose entry in the panel is blank, for example because a coding rule leaves it blank. |
| `status`, `evidence_class` | How the value was settled, from `cell_verification`. Blank for programs, rules and schedules. |
| `text_id` | The passage in `law_text`. |
| `table`, `table_key` | The table that holds the entry, and its key there: `quote_row_id`, `channel_id` or `schedule_id`. `table_key` is blank when `table` is `cell_verification`, because `state`, `fiscal_year` and `column` find the row there. Both are blank for a state-year without any text. |
| `link` | `quoted`: the database quotes the passage for this entry. `cited lines`: the database quotes no passage for this value, and the passage stands at the lines that `cell_verification` cites for it, or within three lines of them. `same program`: as `cited lines`, but the passage stands at other lines of the documents. It describes a funding program or schedule from which the database builds the value. `found later`: the passage the database quotes covers another year or only part of the rule, and this passage was found when we traced the entry. `read with`: a passage that a reader needs beside the first one, such as the list of disabilities in each funding category or the sentence that creates the grant. |
| `note` | Why `text_id` is blank, and what the trace of the entry showed. |

The `cited lines` and `same program` links were made by program and not read one by one. They concern `formula_type`, `allocation_mechanism`, `n_weight_categories`, `weight_unit` and `weight_basis`. The database sets these categories by a coding rule applied to the law of the state and year, so one category can rest on several passages. Most blank values of the panel have no row here. `cell_verification` and `annual_applicability` give the reason for a blank.

## The `check` column

| Entry | Meaning |
|---|---|
| `confirmed` | The passage, its reference, its years and the entries it supports were checked against the document and no problem was found. |
| `not settled` | The documents we hold do not show that the passage applied in the years given, or do not settle what it supports. |
| `law differed` | The law of the years given differed in substance from the printed text. The note says how. |
| `wording differed` | The law of the years given had other words, numbering or agency names. The rule was the same. |
| `one year's document` | The row comes from a budget or report for one year and gives amounts for that year. The database lists the row for other years too. |
| `year not covered` | None of the documents listed in the row is from the years given. |
| `changed later in the year` | A later act of the same year changed the passage. The note names the act, and the database keeps the first act under a coding rule. |
| `misread number` | The scanned copy misprints a number. The note gives the number on the page. |
| `not in force` | The passage was repealed or replaced before the years given. |
| `text not checked` | We hold no copy of the document. |

## The codes of the database in plain words

| `year_basis` in `funded_channels` and `schedule_entries` | `years_established_by` here |
|---|---|
| `stated_in_record` | document states the year |
| `retrospective_table` | later official table lists the year |
| `law_in_force_edition` | edition of the law in force that year |
| `effective_clause` | effective date in the law |
| `continuity` | law in force that year and later acts checked for changes |
| `bracketed` | year lies between two documents that print the same value |

`statute_quotes_panel` and `funded_channels` keep the quotations as they were first copied. Where the check against the document found a quotation cut short, struck out in the act or miscopied, `law_text` prints the corrected passage and the first quotation stays unchanged in the other table. The correction of December 2026 replaced the quotation of three Oklahoma rows, because the new value rests on another line.

## Limits

- Seven state-years have no text, because we found no document that states the funding rule. They are the District of Columbia, Louisiana and Mississippi in fiscal 1995 and 1996 and Virginia in fiscal 1995. Each has a row in the index with a note and no `text_id`.
- In the index, 133 other entries have no passage. The note of each says why.
- 526 passages have a `check` other than `confirmed`. 502 values with the class `VERIFIED_PRIMARY` rest on one of them. Read the note before you use such a value.
- We hold no copy of the document for 13 passages. They are printed as recorded in the database.
- 516 passages have no web address. Eight of them also have no entry in `sources/SOURCES.csv`, because we found their documents after that table was closed. The reference names the document.
- A saved text copy can lose words that an act strikes out, vetoes and digits. We compared passages with the page image where the copy looked damaged, and for the acts whose saved PDF or web page marks struck words. An act without such a file could still hold a struck word that we print as law.
- Some spelling errors of the scans remain in the text.
- Readers who checked four random samples of earlier versions of this table found a fault in 15 to 22 percent of the rows, mostly missing words or missing table headings. We then had every row read again for those faults. In the last sample of 200 passages, 7 had a fault that could mislead a reader and none had a wrong law or a wrong year. We searched the whole table for the same kinds of fault and corrected what we found.
- The search for documents was made once, for the database. We did not repeat it for this table.
- Four passages of Mississippi and Oregon are printed twice, because the documents differ only in punctuation.
- Georgia's list of the disabilities in each funding category is printed for fiscal 1997 and 1998 only.
- A few program names in `funding_programs` are cut off, as they are in `funded_channels`.
- The column `reform_event` has one link (New Jersey, fiscal 1998), because the database quotes a passage for it. It is not one of the 19 columns that record the law.
