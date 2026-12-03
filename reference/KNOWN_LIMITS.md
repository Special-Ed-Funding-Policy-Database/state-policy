# Known limits of v1.0.0

## Scope of the channel table

The channel table records the state payments for special education that the project found and tied to a fiscal year in a saved record. It holds the main formula of every state-year in which a record was found. It is not a complete census of small state appropriations: named schools for deaf or blind pupils, preschool and early-intervention programs, capital projects, training grants and similar items are stored for some states and years and not for others, and their absence from a year does not show that the state paid nothing. `formula_type`, `allocation_mechanism` and the other label columns are computed from the channels the table holds. `formula_type` uses the main channels only.

Of the rows of `funded_channels`, 324 are marked unclear and 57 are marked no in `funded`. In 58 of 1,581 state-years no named funded main channel is stored.

## Payments printed in saved records and not stored

These payments are printed in saved records and not stored, or stored for fewer years than the records print. None is a main formula except where stated.

1. Alabama: Institute for Deaf and Blind children and youth programs FY1996-98 and FY2003, preschool special education FY2009-15 and FY2017, Southwest School of Deaf and Blind FY2005-23 and FY2025, special-education professional development FY2019-23 and FY2025.
2. Alabama FY2024, main: the special-education teacher stipend ($4,641,710, $1,000 for each state-funded special-education teacher, Act 2023-379). `formula_type` for FY2024 is stored as Census-based without it. FY2025 stores the stipend and is Hybrid.
3. California state special schools FY2014-20. Connecticut American School for the Deaf FY2005, FY2018-20 and FY2025, and aid for blind children FY2018-20.
4. Florida School for the Deaf and the Blind FY2001-25 (stored for FY1997 only; the acts of FY1996 and FY1998-2000 also print it).
5. Georgia: three state schools FY1995-2004, special education at state institutions FY2001-05, residential treatment facilities FY2014.
6. Hawaii capital items for special-education classrooms and barriers FY1996, FY2000-01, FY2006-07 and FY2012-13.
7. Illinois Early Intervention FY1997. Massachusetts collaborative transportation grants FY2006. Michigan MiBLSI FY2020. Maryland non-public placements FY1995-96.
8. New Jersey FY2003-08: nonpublic handicapped transportation aid and the Katzenbach School. Distance learning grants FY2003.
9. New York FY1995-97: declassification support services aid, save-harmless aid, the summer component of twelve-month programs and aid for agency placements (stored from FY1998). In 3 cells of `annual_applicability` the reason is `applicability_not_established` for this cause.
10. North Dakota family transportation FY2015-17 and FY2021. South Carolina BabyNet autism therapy FY2015 and FY2024-25. Texas dyslexia coordinators FY2019-20 and the dyslexia allotment of FY2020. Virginia jails FY2001-02.
11. Washington School for the Blind FY1996-2002 and FY2004-17 and School for the Deaf FY1996-2017. Wisconsin open-enrollment transfer FY2017.

Stored rows whose `funded` flag is unclear or no although a saved line prints an amount: Utah UT-C10 and UT-C11 FY2019 (the line is in a budget table marked DRAFT), MD-RETURNEES FY1995, NM-C13 FY2018, NM-C18 FY2025, VT-UNUSUAL FY2025, WV-C6 FY2025, WV-C7 FY2022-23, OR-P FY2004-17, WA-OMBUD FY2015, CO-PRESCHOOL FY2025.

Stored row whose role is probably wrong: Arizona AZ-EXTRA FY2002-03 is stored as a main channel, and the act makes it a grant on application.

The search for such payments did not cover every state-year. It did not cover Delaware, Idaho, Indiana, Kentucky, Louisiana, Nebraska, Ohio, Oklahoma and Rhode Island.

## Policy values

- South Dakota: the minimum weight value rises from 8,111.33 in FY2019 to 13,074.98 in FY2020 because Level 6 is flagged as not school-age from FY2020. Earlier years flag it as unclear.
- Iowa FY1995-97 store three categories by convention. The schedule has no entries before FY1998.
- Alaska FY1995-98 has no base amount per pupil. The law of those years sets a value for one instructional unit.
- In 62 rows of `statute_quotes_panel` the quoted text was not located. Their URL and locator have not been verified against source text.

## Outcome and finance series

- State per-pupil rate: the numerator is F-33 item C05, state revenue for special education programs, a categorical item that can be small and is not total state special-education aid.
- Per-pupil rates: each rate is the shipped numerator over `sped_count_3_21` of the same row. A rate is blank where the count or the numerator is blank, or where the numerator is 0. In `sped_master_panel` the filled cells are `state_sped_perpupil` 797, `fed_idea_perpupil` 1,071, `combined_sped_perpupil` 1,091 and `teacher_sal_perpupil` 849.
- Graduation rates: 13 state-years outside the District of Columbia are blank from 2011 to 2016. Of these, 9 are blank because the federal file suppresses the regular-diploma count. In the others, Illinois 2014-2016 and Ohio 2014, the federal file prints no count (* or -).
- Exit rates: six cells are blank because the federal file prints no count (x, or - for data not available). They are `sped_dropout_rate` in Hawaii 2005 (x) and New Mexico 2005 (x), and `sped_transfer_rate` in Washington 2005 (-), Washington 2007 (-), Washington 2008 (-) and Washington 2009 (x). The years are the values of `year`.
- Exit rates, series break: From 2005 to 2007 the federal total exiting count includes students who transferred to regular education or moved and continued. From 2008 it does not. The three exit rates are not comparable across 2007 and 2008. The federal files show this in 124 of 124 state-years from 2005 to 2007 and in 768 of 768 state-years from 2008 to 2023 in which the total is printed and no category is suppressed (- counts as 0).
- District of Columbia: `sped_grad_rate`, `sped_dropout_rate`, `sped_transfer_rate`, `discipline_total_removals` and `discipline_oss_gt10` are blank in every year. Federal values exist and are not in this release. The cause is not suppression.
- Civil Rights Data Collection: Hawaii 2020 stores 0 in `iss_idea` and in `oss_idea` with 294 reporting schools. The two zeros are not confirmed against the school files.
- QCEW: BLS withholds employment and wages in 44 state-years. They are blank.
