# Graded questions (Correct = grader's answer). All non-QA. Recipes in 00_START_HERE.md.

| Question | Correct | Our submission | Note |
|---|---|---|---|
| Orders 2024-03 | 1377 | 1582 WRONG | 1582 = QA not excluded |
| Orders 2025-11 | 1878 | ok | with QA 2150 |
| Orders 2024-10 | 1314 | ok | with QA 1512 |
| Orders Q3 FY2024 | 5207 | ok | 2024-10-01..12-31 |
| Orders FY2025 | 16589 | ok | 2025-04-01..2026-03-31 |
| Orders 2026-06 | 1263 | ok | with QA 1418 paid |
| Customers with >=1 order 2024 | 1900 | ok | distinct, paid. With QA 1999 |
| Customers with >=1 order 2023 | 1899 | ok | legacy_orders distinct |
| Customers with >=1 order FY2025 | 1901 | ok | = all non-QA customers (2000-99) |
| AOV 2024-06 | 167.20 | ok | 1233 paid / 206159.56. With QA 165.12, net/count 161.68 (wrong) |
| AOV 2025-12 | 158.86 | ok | 1979 paid / 314385.23. With QA 159.01 |
| AOV Q2 FY2025 | 165.95 | ok | 2025-07-01..09-30, 3919 paid / 650373.37 |
| AOV FY2024 | 163.11 | ok | 2024-04-01..2025-03-31, 16511 paid / 2693183.43 |
| Active customers 2024-12-31 | 1413 | 1775 WRONG | 1775 = >=1 order in 90d |
| Active customers 2024-06-30 | 1112 | ok | window 2024-04-01..06-30 |
| Active customers 2025-06-30 | 1081 | ok | |
| Active customers 2025-09-30 | 1119 | ok | |
| Active customers 2026-03-31 | 1134 | ok | |
| Active customers 2026-06-30 | 1123 | 1135 WRONG | query gave 1123; submit sent in same batch with typo |
| Net revenue 2025-01 | 198467.54 | ok | paid 210029.84 + refund rows -11562.30 |
| Net revenue 2025-09 | 203968.30 | ok | paid 215105.49 (1267) + refunds -11137.19 (63) |
| Net revenue 2026-02 | 188065.99 | ok | paid 199070.73 (1203) + refunds -11004.74 (66) |
| Net revenue 2026-03 | 199774.98 | ok | 1346 rows (paid+refund), matched reference table |
| Net revenue 2026-04 | 184388.88 | ok | paid 194901.28 (1226) + refunds -10512.40 (70) |
| Net revenue Q1 FY2025 | 556665.70 | ok | 2025-04-01..06-30, 3933 rows |
| Net revenue Q4 FY2025 | 594480.07 | ok | 2026-01-01..03-31, 4024 rows |
| Net revenue Q2 FY2024 | 610460.80 | ok | 2024-07-01..09-30, 4123 rows; = sum of monthly refs |
| Net revenue Q3 FY2025 | 798912.66 | ok | 2025-10-01..12-31, 5467 rows; = sum of monthly refs |
| Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | 2598606.18 = calendar 2024 |
| Net revenue calendar 2025 | 2552951.82 | ok | 17458 rows (paid+refund) |
| Net revenue Electronics FY2025 | 1177248.12 | ok | paid 1244239.59 + refunds -66991.47 |
| Net revenue Books FY2024 | 101909.89 | ok | 2024-04-01..2025-03-31; paid 106179.06 (2722) + refunds -4269.17 (139) |
| Net revenue Home Q1 FY2026 | 67308.93 | ok | 704 rows; paid 70945.63 + refunds -3636.70 |
| Net revenue 2023 | 2100425.36 | ok | legacy /100, 12444 rows. With QA 2396694.66 |
| Net revenue 2023-05 | 157062.68 | ok | legacy, 982 of 1125 rows non-QA |
| Net revenue Oct-Dec 2023 | 644055.55 | ok | legacy, 3841 rows |
| Net revenue 2022+2023 | 4252228.94 | ok | calendar; 2022=2151803.58 (12470 rows) + 2023 |
| Net revenue FY2023 | 2235442.48 | ok | legacy 2023-04..12 1615494.36 + orders 2024-01..03 619948.12 |
| Net revenue 2023-07 | 169997.60 | ok | legacy /100, 999 rows non-QA |
| Net revenue Q4 FY2023 | 619948.12 | ok | 2024-01-01..03-31 orders table, 4153 rows |

Wrong active-customer variants for 2024-12-31 (correct 1413): >=1 order in 30/60/90/180/365d =
1199/1657/1775/1877/1900; signup filter 90d 1560; excl. refunded 1751; net>0 1750; >=2 in 365d 1899.
