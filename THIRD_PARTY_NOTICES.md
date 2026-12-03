# Third-party sources

Third-party material retains its applicable terms. This file does not decide whether a source may be redistributed. No terms page of an agency was found among the files saved with the project. The terms of each source group are therefore not given here.

| Source group | Edition in the tables | Where |
|---|---|---|
| State statutes, session laws, budget acts, agency rules, agency manuals and other public records | fiscal years 1995 to 2025, each record identified by `source_id` in `sources/SOURCES.csv` | the policy tables and their quotes |
| NCES and Census Bureau, F-33 school district finance survey | fiscal years 2000 to 2022 for districts, 2000 to 2022 for state totals | `sped_district_with_policy`, `sped_state_finance_reconciled`, the master tables |
| NCES, NPEFS state finance survey | fiscal years 2001 to 2023 | `npefs_state_finance_panel`, `sped_state_finance_reconciled`, the master tables |
| NCES, Common Core of Data enrollment | years 1995 to 2023 | the district table and the master tables |
| NCES, Digest of Education Statistics, the table of children served under IDEA Part B by age group and state (table 204.70 in the 2014 and 2023 editions) | 2007 edition for 2002; 2009 edition for 2003, 2004; 2010 edition for 2006; 2011 edition for 2007, 2008, 2009; 2014 edition for 2005, 2011, 2012; 2023 edition for 2000, 2010, 2015, 2018, 2019, 2020, 2021, 2022 | `sped_count_3_21` in the master tables and the district table. It is the denominator of the four per-pupil rates. The Digest names the Office of Special Education Programs as its source |
| U.S. Department of Education, IDEA Section 618 child counts and environments | years 2000 to 2024 | the master tables |
| U.S. Department of Education, IDEA Section 618 exiting | school years 2005-06 to 2023-24 | the master tables |
| U.S. Department of Education, IDEA Section 618 discipline | school years 2011-12 to 2022-23 | the master tables |
| U.S. Department of Education, IDEA Section 618 personnel, dispute resolution, maintenance of effort and other files, state determinations and Part B allocations | the years filled in each column | the master tables, `sped_policy_panels_long` |
| U.S. Department of Education, Civil Rights Data Collection | school years that start in 2011, 2013, 2015, 2017, 2020, 2021 | the master tables |
| Bureau of Labor Statistics, OES special-education teachers | years 2001 to 2023 | `bls_oes_sped_teachers_state_year`, the master tables |
| Bureau of Labor Statistics, QCEW industry 6111 | years 2014 to 2023 | `bls_qcew_k12_state_year`, the master tables |
| Lists of court cases, voucher programs and funding reforms made by the project from public records | the years filled in each column | `sped_policy_panels_long`, `sped_reforms_long`. The case and program lists are not shipped |

`sources/SOURCES.csv` has one row for each registry entry that the policy tables cite, with its identifier, its URL where one is known, and the SHA-256 and size of the copy the maintainers hold. Not every entry has a public URL. The federal series are not in that registry.
