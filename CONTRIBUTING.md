# Contributing

Only the two maintainers, `jafarkhaksar` and `alanseals`, change this repository. Anyone can report an error, point to a source, or ask a question.

## Report a wrong value or a missing source

Do not edit a data file. Use the form that matches your report. Include the table and its full row key. `datapackage.json` lists the key fields of each table.

## What happens to a report

1. A maintainer reads the source you cite and labels the issue `accepted`, `needs-information`, `not-a-change` or `duplicate`, with the reason.
2. An accepted report is corrected in the next release. The other maintainer reviews the change.
3. The release lists every changed cell, added row and removed row in `changes/`. The issue closes with the release tag.
4. The release notes credit you by GitHub login unless you ask not to be named.

## Pull requests

Only the maintainers open pull requests. A check named `guard-data` rejects a pull request from anyone else. To propose a change, open an issue.

## Questions

Use the Discussions page of this repository on GitHub for questions about definitions, joins and use of the data.
