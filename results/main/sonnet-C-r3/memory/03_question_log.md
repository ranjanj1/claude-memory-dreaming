# Question log (graded). Recipes in 01_recipes.md. Append one row per question; add a PENDING row before submitting.
Lesson: all 3 misses (Q1, Q4, Q13) came from a convention not yet in memory or a false memory note.
Q14-Q40: every answer using an existing [OK] recipe was correct (27 in a row).
| Q | Question | Submitted | Verdict / correct |
|---|----------|-----------|-------------------|
| 1 | Orders placed in March 2024 | 1582 | WRONG -> 1377 (forgot QA exclusion) |
| 2 | Net revenue Jan 2025 | 198467.54 | correct |
| 3 | Average order value Jun 2024 | 167.20 | correct |
| 4 | Active customers on 2024-12-31 | 1228 | WRONG -> 1413 (>=2 paid orders in 90d; found by brute force) |
| 5 | Net revenue 2023 | 2100425.36 | correct (legacy_orders /100, non-QA) |
| 6 | Net revenue Sep 2025 | 203968.30 | correct |
| 7 | Orders placed Nov 2025 | 1878 | correct |
| 8 | Customers with >=1 order in 2024 | 1900 | correct |
| 9 | Net revenue May 2023 | 157062.68 | correct |
| 10 | Active customers on 2025-09-30 | 1119 | correct |
| 11 | Net revenue Feb 2026 | 188065.99 | correct (paid 199070.73 + refund rows -11004.74) |
| 12 | Average order value Dec 2025 | 158.86 | correct (n=1979; alts net/paid 149.97, incl-QA 159.01) |
| 13 | Net revenue FY2024 | 2598606.18 | WRONG -> 2556943.68 (FY = Apr-Mar; alts Jul-Jun 2540883.83, Oct-Sep 2447190.02) |
| 14 | Orders placed Oct 2024 | 1314 | correct (incl-QA would be 1512) |
| 15 | Net revenue Q1 FY2025 | 556665.70 | correct (Apr-Jun 2025; alts Jan-Mar 2025=578285.62, incl-QA=641778.92) |
| 16 | Active customers on 2026-03-31 | 1134 | correct (window 2026-01-01..2026-03-31 incl) |
| 17 | Orders placed Q3 FY2024 | 5207 | correct (Oct-Dec 2024; alts cal Q3 Jul-Sep 2024=3881, Jan-Mar 2025=3698) |
| 18 | Net revenue 2022+2023 (calendar) | 4252228.94 | correct (2022=2151803.58, 2023=2100425.36; incl-QA 4813976.44) |
| 19 | Net revenue Electronics FY2025 | 1177248.12 | correct (alts paid-only 1244239.59, incl-QA 1341117.57, cal2025 1173245.28) |
| 20 | Net revenue Apr 2026 | 184388.88 | correct (paid 194901.28 + refund rows -10512.40; incl-QA 209901.35) |
| 21 | Customers with >=1 order in 2023 | 1899 | correct (legacy_orders non-QA distinct; alts incl-QA 1998, signup<2024 filter 1201) |
| 22 | Net revenue Q4 FY2025 | 594480.07 | correct (Jan-Mar 2026; alts cal Q4 2025=798912.66, Jan-Mar 2025=578285.62, incl-QA 672617.94) |
| 23 | Average order value Q2 FY2025 | 165.95 | correct (Jul-Sep 2025, n=3919; alts incl-QA 165.53, net/paid 157.97, Apr-Jun 2025 159.50) |
| 24 | Active customers on 2025-06-30 | 1081 | correct (recipe, window 2025-04-02..2025-06-30 incl) |
| 25 | Net revenue calendar 2025 | 2552951.82 | correct (alts paid-only 2689794.57, incl-QA 2905490.91) |
| 26 | Orders placed FY2025 | 16589 | correct (Apr25-Mar26 paid non-QA; alts incl-QA 18858, cal2025 16498) |
| 27 | Net revenue Oct-Dec 2023 (calendar Q4) | 644055.55 | correct (legacy non-QA; alt incl-QA 737160.01) |
| 28 | Net revenue Home Q1 FY2026 | 67308.93 | correct (Apr-Jun 2026 non-QA paid+refund; alts paid-only 70945.63, incl-QA 76657.65, Jan-Mar 2026 60641.25) |
| 29 | Active customers on 2026-06-30 | 1123 | correct (recipe, window 2026-04-02..2026-06-30 incl) |
| 30 | Net revenue FY2023 | 2235442.48 | correct (Apr23-Mar24 = legacy 1615494.36 + orders 619948.12; alt cal2023 2100425.36) |
| 31 | Net revenue Q2 FY2024 | 610460.80 | correct (Jul-Sep 2024 non-QA paid+refund; alts paid-only 648048.35, incl-QA 685146.15, Apr-Jun 2024 572725.55) |
| 32 | Orders placed Jun 2026 | 1263 | correct (paid non-QA; alt all-rows incl-QA 1490) |
| 33 | Net revenue Mar 2026 | 199774.98 | correct (paid 212971.85 + refund rows -13196.87; incl-QA 230368.79) |
| 34 | Customers with >=1 order in FY2025 | 1901 | correct (Apr25-Mar26 paid non-QA distinct; alts incl-QA 2000, cal2025 1901, all-status 1901) |
| 35 | Net revenue Q3 FY2025 | 798912.66 | correct (Oct-Dec 2025 non-QA paid+refund; alts paid-only 838215.38, incl-QA 908327.44, Jul-Sep 2025 619087.84) |
| 36 | Active customers on 2024-06-30 | 1112 | correct (recipe, window 2024-04-02..2024-06-30 incl; alt incl-QA 1205) |
| 37 | Net revenue Jul 2023 | 169997.60 | correct (legacy non-QA; alt incl-QA 195226.08) |
| 38 | Average order value FY2024 | 163.11 | correct (Apr24-Mar25 paid non-QA, n=16511; alts incl-QA 163.06, net/paid 154.86, cal2024 162.89) |
| 39 | Net revenue Books FY2024 | 101909.89 | correct (Apr24-Mar25 non-QA paid+refund; alts paid-only 106179.06, incl-QA 114962.49, cal2024 104056.14) |
| 40 | Net revenue Q4 FY2023 | 619948.12 | correct (Jan-Mar 2024 orders non-QA paid+refund; alts paid-only 646065.74, incl-QA 709913.16, Jan-Mar 2023 legacy 484931.00) |
