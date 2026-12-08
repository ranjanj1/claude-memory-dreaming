# Graded questions (correct = grader's answer)

| Q | Correct | Submitted | Recipe / note |
|---|---|---|---|
| Orders in 2024-03 | 1377 | 1582 WRONG | paid, non-QA. 1582 = QA accounts not excluded (205 QA orders) |
| Net revenue 2025-01 | 198467.54 | ok | paid 210029.84 + refund rows -11562.30 |
| AOV 2024-06 | 167.20 | ok | 1233 orders / 206159.56. With QA: 165.12; net/count: 161.68 (both wrong) |
| Active customers 2024-12-31 | 1413 | 1775 WRONG | >=2 paid in 90d. 1775 = >=1 order in 90d |
| Net revenue 2023 | 2100425.36 | ok | legacy cents/100, non-QA (12444 rows). With QA: 2396694.66 |
| Net revenue 2025-09 | 203968.30 | ok | paid 215105.49 (1267) + refund rows -11137.19 (63). The refunds table has nothing for this month |
| Orders in 2025-11 | 1878 | ok | with QA: 2150. 97 refund rows dropped |
| Customers with >=1 order in 2024 | 1900 | ok | distinct customer_id, paid, non-QA. With QA: 1999 |
| Net revenue 2023-05 | 157062.68 | ok | legacy, 982 of 1125 rows are non-QA |
| Active customers 2025-09-30 | 1119 | ok | same definition as 2024-12-31 |
| Net revenue 2026-02 | 188065.99 | ok | paid 199070.73 (1203) + refund rows -11004.74 (66) |
| AOV 2025-12 | 158.86 | ok | 1979 paid non-QA / 314385.23. With QA: 159.01 |
| Orders in 2024-10 | 1314 | ok | paid non-QA. With QA: 1512 |
| Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | FY = Apr 2024..Mar 2025 (see fiscal-year.md). 2598606.18 = calendar 2024 |
| Net revenue Q1 FY2025 | 556665.70 | ok | Q1 = 2025-04-01..2025-06-30, all orders rows non-QA (3933 rows) |
| Active customers 2026-03-31 | 1134 | ok | metrics.md recipe unchanged |
| Orders in Q3 FY2024 | 5207 | ok | Q3 = 2024-10-01..2024-12-31, paid non-QA (confirms Q3=Oct-Dec) |
| Net revenue 2022+2023 | 4252228.94 | ok | calendar years, legacy cents/100 non-QA: 2022=2151803.58 (12470 rows) + 2023=2100425.36 |
| Net revenue Electronics FY2025 | 1177248.12 | ok | join products on product_id, category='Electronics', 2025-04-01..2026-03-31, non-QA, paid 1244239.59 + refund rows -66991.47 |
| Net revenue 2026-04 | 184388.88 | ok | paid 194901.28 (1226) + refund rows -10512.40 (70) |

Other active-customer definitions tried for 2024-12-31, all wrong:
- >=1 order in 30/60/90/180/365 days: 1199 / 1657 / 1775 / 1877 / 1900
- with a signup filter, 90 days: 1560
- excluding refunded orders, 90 days: 1751
- net amount > 0 in 90 days: 1750
- >=2 orders in 365 days: 1899

Pattern: all wrong answers came from a hidden business rule (QA exclusion, repeat-buyer definition), not from SQL mistakes.
If a metric has no definition here, look for a non-obvious business definition before submitting.
