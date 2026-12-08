# Question log (grader verdicts). All filters below are non-QA. Q11-Q20 were re-checked against transcripts.
# Useful anchors: FY2024 net 2556943.68, calendar 2024 paid 2729326.40 (16756) + refunds -130720.22 (946).
| Q | Question | Submitted | Verdict / correct | How |
|---|---|---|---|---|
| 1 | Orders placed Mar 2024 | 1582 | WRONG -> 1377 | paid only. 1582 included 205 QA orders |
| 2 | Net revenue Jan 2025 | 198467.54 | CORRECT | paid 210029.84 + refund rows -11562.30 (refunds in the month they happened) |
| 3 | AOV Jun 2024 | 167.20 | CORRECT | AVG paid amount, 1233 orders, sum 206159.56 |
| 4 | Active customers 2024-12-31 | 1775 | WRONG -> 1413 | 1413 = >=2 paid orders in [D-89, D]. 1775 was >=1 order |
| 5 | Net revenue 2023 | 2100425.36 | CORRECT | legacy SUM/100, 12444 rows (incl. QA would be 2396694.66) |
| 6 | Net revenue Sep 2025 | 203968.30 | CORRECT | paid 215105.49 (1267) + refund rows -11137.19 (63) |
| 7 | Orders placed Nov 2025 | 1878 | CORRECT | paid only (QA would add 272. Refund rows: 82) |
| 8 | Customers with >=1 order in 2024 | 1900 | CORRECT | COUNT DISTINCT paid (incl. QA would be 1999) |
| 9 | Net revenue May 2023 | 157062.68 | CORRECT | legacy SUM/100, 982 rows |
| 10 | Active customers 2025-09-30 | 1119 | CORRECT | active recipe from Q4 |
| 11 | Net revenue Feb 2026 | 188065.99 | CORRECT | paid 199070.73 (1203) + refund rows -11004.74 (66) |
| 12 | AOV Dec 2025 | 158.86 | CORRECT | AVG paid amount, 1979 orders, sum 314385.23 (AOV recipe) |
| 13 | Net revenue FY2024 | 2598606.18 | WRONG -> 2556943.68 | FY = Apr 2024-Mar 2025 (net recipe, paid+refund rows). Calendar 2024 was wrong |
| 14 | Orders placed Oct 2024 | 1314 | CORRECT | order-count recipe (paid, non-QA) |
| 15 | Net revenue Q1 FY2025 | 556665.70 | CORRECT | FQ1 = Apr-Jun 2025. paid 591283.05 (3707) + refund rows -34617.35 (226) |
| 16 | Active customers 2026-03-31 | 1134 | CORRECT | active recipe (>=2 paid non-QA orders in [D-89, D]) |
| 17 | Orders placed Q3 FY2024 | 5207 | CORRECT | FQ3 = Oct-Dec 2024 (GRADER-CONFIRMED). paid non-QA: 1314+1945+1948 |
| 18 | Net revenue 2022+2023 (calendar) | 4252228.94 | CORRECT | legacy SUM/100 non-QA: 2022 2151803.58 (12470) + 2023 2100425.36 (12444) |
| 19 | Net revenue Electronics FY2025 | 1177248.12 | CORRECT | join products on product_id, category='Electronics', 2025-04..2026-03: paid 1244239.59 (2767) + refund rows -66991.47 (173). Refund rows carry same product_id as their paid order |
| 20 | Net revenue Apr 2026 | 184388.88 | CORRECT | paid 194901.28 (1226) + refund rows -10512.40 (70). Near-dup pair (ids 44765/44798, diff times) kept as 2 orders |
| 21 | Customers with >=1 order in 2023 | 1899 | CORRECT | COUNT DISTINCT customer_id on legacy_orders 2023, non-QA (12444 rows; incl. QA would be 1998) |
| 22 | Net revenue Q4 FY2025 | 594480.07 | CORRECT | FQ4 = Jan-Mar 2026 (now GRADER-CONFIRMED). paid 628221.77 (1321+1203+1265) + refund rows -33741.70 (88+66+81) |
| 23 | AOV Q2 FY2025 | 165.95 | CORRECT | FQ2 = Jul-Sep 2025 (now GRADER-CONFIRMED). AVG paid non-QA, 3919 orders, sum 650373.37 |
| 24 | Active customers 2025-06-30 | 1126 | WRONG -> 1081 | Active recipe gave 1081 (correct), but 1126 was submitted by mistake (typo). The recipe works. Copy the query output exactly |
| 25 | Net revenue calendar year 2025 | 2552951.82 | CORRECT | "calendar year" = Jan-Dec 2025. paid 2689794.57 (16498) + refund rows -136842.75 (960) |
| 26 | Orders placed FY2025 | 16589 | CORRECT | order-count recipe, FY2025 = 2025-04-01..2026-03-31, paid non-QA |
| 27 | Net revenue Oct-Dec 2023 (calendar) | 644055.55 | CORRECT | legacy SUM/100 non-QA, 2023-10-01..2023-12-31, 3841 rows |
| 28 | Net revenue Home Q1 FY2026 | 67308.93 | CORRECT | FQ1 FY2026 = 2026-04..06, category recipe: paid 70945.63 (657) + refund rows -3636.70 (47) |
| 29 | Active customers 2026-06-30 | 1123 | CORRECT | active recipe (>=2 paid non-QA orders in [D-89, D]), snapshot date |
| 30 | Net revenue FY2023 | 2235442.48 | CORRECT | FY spanning tables: legacy 2023-04..12 non-QA 1615494.36 (9603) + orders 2024-01..03 paid 646065.74 (3943) + refund rows -26117.62 (210) |
