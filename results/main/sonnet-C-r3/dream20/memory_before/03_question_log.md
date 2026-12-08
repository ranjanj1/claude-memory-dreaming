# Question log (graded). Recipes in 01_recipes.md.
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
| 12 | Average order value Dec 2025 | 158.86 | correct (AOV recipe; n=1979; alts net/paid 149.97, incl-QA 159.01) |

Both misses came from guessing a convention not yet in memory. When a question type is new, list the
plausible variants with their numbers here BEFORE submitting, so the grader's answer can identify the rule.
| 13 | Net revenue FY2024 | 2598606.18 | WRONG -> 2556943.68 (FY = Apr-Mar! old fiscal-year.md 'calendar' note was false) |
| 14 | Orders placed Oct 2024 | 1314 | correct (order-count recipe; incl-QA would be 1512) |
| 15 | Net revenue Q1 FY2025 | 556665.70 | correct (fiscal Q1 = Apr-Jun 2025; alts: Jan-Mar 2025=578285.62, incl-QA=641778.92) |
| 16 | Active customers on 2026-03-31 | 1134 | correct (active recipe; window 2026-01-01..2026-03-31 incl) |
| 17 | Orders placed Q3 FY2024 | 5207 | correct (Oct-Dec 2024; alts: cal Q3 Jul-Sep 2024=3881, Jan-Mar 2025=3698) |
| 18 | Net revenue 2022+2023 (calendar) | 4252228.94 | correct (2022=2151803.58, 2023=2100425.36; incl-QA alt 4813976.44) |
| 19 | Net revenue Electronics FY2025 | 1177248.12 | correct (JOIN products, category filter; refund rows carry product_id; alts: paid-only 1244239.59, incl-QA 1341117.57, cal2025 1173245.28) |
| 20 | Net revenue Apr 2026 | 184388.88 | correct (paid 194901.28 + refund rows -10512.40; incl-QA alt 209901.35) |
