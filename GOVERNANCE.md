# Governance

- **Maintainers.** The organization `Special-Ed-Funding-Policy-Database` owns this repository. Its owner `alanseals` and `jafarkhaksar`, a collaborator with write access, are the only maintainers. Nobody else can change a file. Anyone can open an issue or post in Discussions.
- **First release.** `v1.0.0` is the first release. The rules below apply to every change after it.
- **Two-person rule.** Every later change to `main` goes through a pull request that needs one approving review from the other maintainer, as code owner. New commits dismiss an earlier approval.
- **Rules on `main`.** The ruleset requires the checks `verify` and `guard-data` and an up-to-date branch. It blocks direct pushes, force pushes and deletion. It has no bypass list.
- **Rules on tags.** Nobody may update or delete a tag `v*`. Only people with write access, the two maintainers, can create one.
- **Releases.** A release is a tag such as `v1.0.0` plus a GitHub release with its data files and `MANIFEST.csv` attached. Releases are immutable. A wrong value is corrected by a new release.
- **Checks.** A release is a draft first. The maintainer who did not prepare it downloads the attached files and runs `python tools/verify_release.py --strict`. The draft is published after that check passes.
- **Limit.** An administrator can edit the rulesets. The two-person rule holds only while both maintainers leave the rulesets enabled.
