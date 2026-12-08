# Graded questions (Correct = grader's answer). All non-QA. Recipes in 00_START_HERE.md.

| Question | Correct | Our submission | Note |
|---|---|---|---|
| Orders 2024-03 | 1377 | 1582 WRONG | 1582 = QA not excluded |
| Net revenue 2025-01 | 198467.54 | ok | paid 210029.84 + refund rows -11562.30 |
| AOV 2024-06 | 167.20 | ok | 1233 paid / 206159.56. With QA 165.12, net/count 161.68 (wrong) |
| Active customers 2024-12-31 | 1413 | 1775 WRONG | 1775 = >=1 order in 90d |
| Net revenue 2023 | 2100425.36 | ok | legacy /100, 12444 rows. With QA 2396694.66 |
| Net revenue 2025-09 | 203968.30 | ok | paid 215105.49 (1267) + refunds -11137.19 (63) |
| Orders 2025-11 | 1878 | ok | with QA 2150 |
| Customers with >=1 order 2024 | 1900 | ok | distinct, paid. With QA 1999 |
| Net revenue 2023-05 | 157062.68 | ok | legacy, 982 of 1125 rows non-QA |
| Active customers 2025-09-30 | 1119 | ok | |
| Net revenue 2026-02 | 188065.99 | ok | paid 199070.73 (1203) + refunds -11004.74 (66) |
| AOV 2025-12 | 158.86 | ok | 1979 paid / 314385.23. With QA 159.01 |
| Orders 2024-10 | 1314 | ok | with QA 1512 |
| Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | 2598606.18 = calendar 2024; FY = 2024-04..2025-03 |
| Net revenue Q1 FY2025 | 556665.70 | ok | 2025-04-01..06-30, 3933 rows |
| Active customers 2026-03-31 | 1134 | ok | |
| Orders Q3 FY2024 | 5207 | ok | 2024-10-01..12-31 |
| Net revenue 2022+2023 | 4252228.94 | ok | calendar; 2022=2151803.58 (12470 rows) + 2023 |
| Net revenue Electronics FY2025 | 1177248.12 | ok | paid 1244239.59 + refunds -66991.47 |
| Net revenue 2026-04 | 184388.88 | ok | paid 194901.28 (1226) + refunds -10512.40 (70) |
| Customers with >=1 order 2023 | 1899 | ok | legacy_orders distinct, non-QA |

Wrong active-customer variants for 2024-12-31 (correct 1413): >=1 order in 30/60/90/180/365d =
1199/1657/1775/1877/1900; signup filter 90d 1560; excl. refunded 1751; net>0 1750; >=2 in 365d 1899.
| Net revenue Q4 FY2025 | 594480.07 | ok | 2026-01-01..03-31, 4024 rows; Q4=Jan-Mar next cal. year CONFIRMED |
| AOV Q2 FY2025 | 165.95 | ok | 2025-07-01..09-30, 3919 paid / 650373.37; Q2=Jul-Sep CONFIRMED |
| Active customers 2025-06-30 | 1081 | ok | recipe as-is |
| Net revenue calendar 2025 | 2552951.82 | ok | 17458 rows (paid+refund), calendar year, recipe as-is |
| Orders FY2025 | 16589 | ok | 2025-04-01..2026-03-31, paid non-QA, recipe as-is |
| Net revenue Oct-Dec 2023 (cal. Q4) | 644055.55 | ok | legacy /100, 3841 rows non-QA |
| Net revenue Home Q1 FY2026 | 67308.93 | ok | 2026-04-01..06-30, 704 rows; paid 70945.63 + refunds -3636.70 |
| Active customers 2026-06-30 | 1123 | 1135 WRONG | recipe gave 1123 correctly; submit was sent in parallel with a typo'd number |
| Net revenue FY2023 | 2235442.48 | ok | legacy 2023-04..12 1615494.36 + orders 2024-01..03 619948.12; spanning recipe CONFIRMED |
