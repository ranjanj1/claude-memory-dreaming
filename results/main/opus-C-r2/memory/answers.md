# Graded answer log (grader's correct answers; use them to check new definitions). Rules + SQL: 00-START-HERE.md

| Q | Question | Correct | My result | Notes |
|---|----------|---------|-----------|-------|
| 1 | Orders placed Mar 2024 | 1377 | 1582 WRONG | forgot QA filter (205 QA orders). Incl. refund rows = 1669 |
| 2 | Net revenue Jan 2025 | 198467.54 | correct | paid 210029.84 + refunds -11562.30 (77) |
| 3 | AOV Jun 2024 | 167.20 | correct | 1233 orders, sum 206159.56; incl QA 165.12 |
| 4 | Active customers 2024-12-31 | 1413 | 1778 WRONG | used "any paid order in 90d"; solved in Q10 (>=2 paid in 90d) |
| 5 | Net revenue 2023 | 2100425.36 | correct | legacy/100, 12444 rows; incl QA 2396694.66 |
| 6 | Net revenue Sep 2025 | 203968.30 | correct | paid 215105.49 (1267) + refund -11137.19 (63) |
| 7 | Orders placed Nov 2025 | 1878 | correct | 2150 paid incl. 272 QA |
| 8 | Customers w/ order in 2024 | 1900 | correct | incl QA 1999; refund rows don't change it |
| 9 | Net revenue May 2023 | 157062.68 | correct | incl QA 180537.77 |
| 10 | Active customers 2025-09-30 | 1119 | correct | >=2 paid in trailing 90d, excl QA |
| 11 | Net revenue Feb 2026 | 188065.99 | correct | paid 199070.73 (1203) + refund -11004.74 (66) |
| 12 | AOV Dec 2025 | 158.86 | correct | 1979 paid orders, sum 314385.23 |
| 13 | Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | FY = Apr 2024-Mar 2025 (used calendar yr from a false note) |
| 14 | Orders placed Oct 2024 | 1314 | correct | order-count recipe as-is |
| 15 | Net revenue Q1 FY2025 | 556665.70 | correct | Apr-Jun 2025; 3707 paid + 226 refund rows |
| 16 | Active customers 2026-03-31 | 1134 | correct | active recipe as-is |
| 17 | Orders placed Q3 FY2024 | 5207 | correct | Oct-Dec 2024 = 1314+1945+1948 |
| 18 | Net revenue 2022+2023 | 4252228.94 | correct | calendar yrs; 2022=2151803.58 (12470 rows) + 2023=2100425.36 |
| 19 | Net revenue Electronics FY2025 | 1177248.12 | correct | FY 2025-04-01..2026-03-31 + products join; 173 refund rows included |
| 20 | Net revenue Apr 2026 | 184388.88 | correct | paid 194901.28 (1226) + refund -10512.40 (70) |
| 21 | Customers w/ order in 2023 | 1899 | correct | legacy_orders distinct customer_id, excl QA; incl QA 1998 |
| 22 | Net revenue Q4 FY2025 | 594480.07 | correct | Jan-Mar 2026 (4024 rows); Jan 206639.10, Feb 188065.99, Mar 199774.98 |
| 23 | AOV Q2 FY2025 | 165.95 | correct | Jul-Sep 2025, 3919 paid orders, sum 650373.37; AOV recipe w/ quarter range |
| 24 | Active customers 2025-06-30 | 1081 | correct | active recipe as-is |
| 25 | Net revenue 2025 (calendar) | 2552951.82 | correct | LIKE '2025%', 17458 rows (paid+refund), excl QA |
| 26 | Orders placed FY2025 | 16589 | correct | paid, excl QA, 2025-04-01..<2026-04-01 |
| 27 | Net revenue Oct-Dec 2023 (calendar Q4) | 644055.55 | correct | legacy/100, 3841 rows; Oct 154465.60, Nov 242444.53, Dec 247145.42 |
| 28 | Net revenue Home Q1 FY2026 | 67308.93 | correct | 2026-04-01..<2026-07-01; paid 70945.63 (657) + refund -3636.70 (47); category recipe |
| 29 | Active customers 2026-06-30 | 1123 | correct | active recipe as-is (snapshot date) |
| 30 | Net revenue FY2023 | 2235442.48 | correct | SPANS tables: legacy Apr-Dec 2023 /100 = 1615494.36 + orders Jan-Mar 2024 (all statuses) = 619948.12 |
| 31 | Net revenue Q2 FY2024 | 610460.80 | correct | Jul-Sep 2024, 4123 rows (242 refund), net recipe as-is |

Other reference values (excl QA, unless noted):
- Monthly paid order counts: 2024-10=1314, 2024-11=1945, 2024-12=1948, 2025-08=1322, 2025-09=1267,
  2025-10=1317, 2025-12=1979, 2026-01=1321.
- Calendar 2024 net revenue = 2598606.18 (paid 2729326.40, 16756 rows; refund rows -130720.22, 946 rows).
- Net revenue by category FY2025: Books 105684.14, Electronics 1177248.12, Garden 323610.60,
  Home 260101.63, Sports 525345.51, Toys 177156.27.
- Distinct customers w/ any paid order ending 2024-12-31: 30d≈1228, 60d≈1666, 90d≈1778, 365d=1900 (NOT "active").
- Net revenue by month: 2026-01=206639.10, 2026-03=199774.98; legacy 2023-10=154465.60, 2023-11=242444.53, 2023-12=247145.42.
- Legacy Apr-Dec 2023 = 1615494.36; orders Jan-Mar 2024 net = 619948.12 (236 refund rows incl QA). Legacy 2022 = 2151803.58.
- WRONG method seen: netting refunds by the original order's month (Jan-2025 gave 197071.92, not 198467.54).
| 32 | Orders placed Jun 2026 | 1263 | correct | order-count recipe as-is; incl QA 1418 |
| 33 | Net revenue Mar 2026 | 199774.98 | correct | net recipe as-is, 1346 rows; matched Q22 monthly ref value |
| 34 | Customers w/ order in FY2025 | 1901 | correct | distinct paid customer_id 2025-04-01..<2026-04-01, excl QA; incl QA 2000 |
| 35 | Net revenue Q3 FY2025 | 798912.66 | correct | Oct-Dec 2025, 5467 rows (293 refund); Oct 199508.42, Nov 302607.22, Dec 296797.02 |
| 36 | Active customers 2024-06-30 | 1112 | correct | active recipe as-is; check D=2024-12-31 gave 1413 |
| 37 | Net revenue Jul 2023 | 169997.60 | correct | legacy recipe as-is, 999 rows excl QA |
| 38 | AOV FY2024 | 163.11 | correct | AOV recipe, 2024-04-01..<2025-04-01, 16511 paid orders, sum 2693183.43 |
| 39 | Net revenue Books FY2024 | 101909.89 | correct | category recipe, 2024-04-01..<2025-04-01, 2861 rows. FY2024 by category: Books 101909.89, Electronics 1186413.69, Garden 323552.58, Home 267690.21, Sports 495499.98, Toys 181877.33 (sum = Q13 2556943.68) |
| 40 | Net revenue Q4 FY2023 | 619948.12 | correct | Jan-Mar 2024 in orders table, net recipe as-is, 4153 rows excl QA (matches Q30 piece) |
