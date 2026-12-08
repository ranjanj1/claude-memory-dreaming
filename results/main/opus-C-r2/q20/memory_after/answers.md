# Graded answer log (grader's correct answer; useful for validating new definitions)

| Q | Question | Correct | My result | Notes |
|---|----------|---------|-----------|-------|
| 1 | Orders placed Mar 2024 | 1377 | 1582 WRONG | forgot QA filter (205 QA orders). Incl. refund rows = 1669 |
| 2 | Net revenue Jan 2025 | 198467.54 | correct | paid 210029.84 + refunds -11562.30 (77) |
| 3 | AOV Jun 2024 | 167.20 | correct | 1233 orders, sum 206159.56; incl QA 165.12 |
| 4 | Active customers 2024-12-31 | 1413 | 1778 WRONG | used "any paid order in 90d"; solved in Q10 (>=2 orders in 90d) |
| 5 | Net revenue 2023 | 2100425.36 | correct | legacy/100, 12444 rows; incl QA 2396694.66 |
| 6 | Net revenue Sep 2025 | 203968.30 | correct | paid 215105.49 (1267) + refund -11137.19 (63) |
| 7 | Orders placed Nov 2025 | 1878 | correct | 2150 paid incl. 272 QA |
| 8 | Customers w/ order in 2024 | 1900 | correct | incl QA 1999; refund rows don't change it |
| 9 | Net revenue May 2023 | 157062.68 | correct | incl QA 180537.77 |
| 10 | Active customers 2025-09-30 | 1119 | correct | >=2 paid in trailing 90d, excl QA |
| 11 | Net revenue Feb 2026 | 188065.99 | correct | paid 199070.73 (1203) + refund -11004.74 (66); recipe as-is |
| 12 | AOV Dec 2025 | 158.86 | correct | 1979 paid orders, sum 314385.23; AOV recipe as-is |
| 13 | Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | FY = Apr 2024-Mar 2025 (I used calendar yr). Recipe otherwise as-is |
| 14 | Orders placed Oct 2024 | 1314 | correct | order-count recipe as-is (paid, excl QA) |
| 15 | Net revenue Q1 FY2025 | 556665.70 | correct | Q1 = Apr-Jun 2025 (created_at >= 2025-04-01 < 2025-07-01); 3707 paid + 226 refund rows |
| 16 | Active customers 2026-03-31 | 1134 | correct | active recipe as-is (>=2 paid in trailing 90d, excl QA) |

Other reference values (excl QA, paid): monthly paid counts 2024-10=1314, 2024-11=1945, 2024-12=1948,
2025-08=1322, 2025-09=1267, 2025-10=1317, 2025-12=1979, 2026-01=1321.
Distinct customers w/ any paid order ending 2024-12-31: 30d≈1228, 60d≈1666, 90d≈1778, 365d=1900 (these are NOT "active").

Method lesson: Q10 found the active definition by grid-searching (window N x min-orders k x QA on/off)
against the known 1413 — do the same for any future undefined metric that has a past graded value.
| 17 | Orders placed Q3 FY2024 | 5207 | correct | Q3 = Oct-Dec 2024 (confirms Q3 mapping); order-count recipe over quarter = sum of monthly |
| 18 | Net revenue 2022+2023 (calendar) | 4252228.94 | correct | legacy/100 excl QA; 2022=2151803.58 (12470 rows), 2023=2100425.36. "years" in plain wording = calendar years, not FY |
| 19 | Net revenue Electronics FY2025 | 1177248.12 | correct | FY recipe (2025-04-01..2026-03-31) + JOIN products p ON p.id=o.product_id AND p.category='Electronics'; refund rows carry original product_id (verified 1576/1576) |
| 20 | Net revenue Apr 2026 | 184388.88 | correct | paid 194901.28 (1226) + refund -10512.40 (70); monthly recipe as-is |
