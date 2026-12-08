# Question log (answer -> grader verdict; alternatives that were NOT the answer)

1. Orders placed in March 2024? Submitted 1582 (paid, incl QA) -> WRONG. Correct 1377 = paid, non-QA.
   (Also not the answer: excluding later-refunded orders 1303.)
2. Net revenue Jan 2025? 198467.54 CORRECT = paid 210029.84 − refunds issued Jan 11562.30.
   (Refunds by original order date 197071.92 = not it.)
3. AOV June 2024? 167.20 CORRECT = 206159.56/1233. (Incl QA 165.12; net/paid count 161.68 = not it.)
4. Active customers on 2024-12-31? Submitted 1775 (>=1 paid order, 90d) -> WRONG. Correct 1413 =
   >=2 paid orders, non-QA, 2024-10-03..2024-12-31. Boundary: start 10-02 -> 1417, 10-04 -> 1405.
   Other rejected: 30d 1199, Dec 1228, 180d 1877, year 1900, signup-gated 1668.
5. Net revenue 2023? 2100425.36 CORRECT = legacy non-QA sum/100. (Incl QA 2396694.66.)
6. Net revenue Sep 2025? 203968.30 CORRECT = paid 215105.49 (1267) + refund rows −11137.19 (63).
   (Incl QA 230865.12.) refunds table has 0 rows for 2025-09.
7. Orders placed Nov 2025? 1878 CORRECT (incl QA 2150). Spike = seasonality, no dups.
8. Customers with >=1 order in 2024? 1900 CORRECT (of 1901 non-QA; incl QA 1999).
9. Net revenue May 2023? 157062.68 CORRECT (982 legacy rows; incl QA 180537.77).
10. Active customers on 2025-09-30? 1119 CORRECT (Q4 definition, 2025-07-03..09-30; start 07-02 1133, start 07-04 1107).
11. Net revenue Feb 2026? Submitting 188065.99 = paid 199070.73 (1203) + refund rows −11004.74 (66), non-QA.
   (Incl QA 205730.20.) refunds table 0 rows for 2026-02. VERDICT: CORRECT (net revenue recipe re-confirmed).
12. AOV Dec 2025? Submitting 158.86 = 314385.23/1979 (paid, non-QA, gross; Q3 recipe).
   (Incl QA 159.01; net 296797.02/1979 = 149.97 = not expected.)
   VERDICT: CORRECT (AOV recipe re-confirmed, incl. Dec seasonal month).
13. Net revenue FY2024 (= calendar 2024)? Submitting 2598606.18 = paid 2729326.40 (16756) + refund rows
   −130720.22 (946), non-QA. refunds table agrees (946, 130720.22). (Incl QA 2951489.69.)
   VERDICT: WRONG. Correct 2556943.68 = net revenue recipe over 2024-04-01..2025-03-31 (FY = Apr-Mar,
   named by start year). Scanned all rolling 12-month windows: unique exact match. See fiscal-year.md.
   Lesson: trust only facts backed by a question_log verdict; "verified" claims elsewhere may be false.
14. Orders placed Oct 2024? 1314 CORRECT (ORDER COUNT recipe: paid, non-QA; matches data_facts reference).
15. Net revenue Q1 FY2025? Submitting 556665.70 = net recipe over 2025-04-01..2025-06-30 (fiscal Q1 = Apr-Jun)
   = paid 591283.05 (3707) + refund rows −34617.35 (refunds table agrees: 226, 34617.35).
   Alternatives: calendar Q1 2025 (Jan-Mar) 578285.62; Jan-Mar 2026 (FY2025 Q4) 594480.07.
   VERDICT: CORRECT. Fiscal quarters CONFIRMED: Q1 = Apr-Jun of FY start year.
16. Active customers on 2026-03-31? Submitting 1134 (rules.md recipe: >=2 paid, non-QA, 2026-01-01..03-31).
   (start 01-02 -> 1128, start 12-31 -> 1154, >=1 order 1649.) VERDICT: CORRECT (active-customer recipe confirmed 3x).
17. Orders placed Q3 FY2024? Submitting 5207 = ORDER COUNT recipe over 2024-10-01..2024-12-31 (fiscal Q3 = Oct-Dec)
   (= 1314+1945+1948 monthly refs). Alternatives: calendar Q3 2024 (Jul-Sep) 3881; Oct-Dec 2025 5174.
   VERDICT: CORRECT. Fiscal Q3 = Oct-Dec of FY start year CONFIRMED.
18. Net revenue across 2022 and 2023? Submitting 4252228.94 = legacy non-QA, calendar 2022 (2151803.58, 12470 rows)
   + calendar 2023 (2100425.36, 12444 rows; = Q5). Alternatives: incl QA 4813976.44;
   FY2022+FY2023 (2022-04..2024-03, legacy 3760061.95 + orders Jan-Mar 2024 619948.12) = 4380010.07.
   VERDICT: CORRECT. Plain "2022 and 2023" (no "FY") = CALENDAR years. Only use fiscal year when question says FY/fiscal.
19. Net revenue of Electronics category FY2025? Submitting 1177248.12 = net recipe + join products, category='Electronics',
   2025-04-01..2026-03-31, non-QA = paid 1244239.59 (2767) + refund rows −66991.47 (173).
   Categories are clean (6 cats x 10 products, ids 1-10 = Electronics; no case/space variants). Refund rows carry the original product_id.
   Alternatives: calendar 2025 / incl QA (see below).
   (calendar 2025 non-QA 1173245.28; FY2025 incl QA 1341117.57.)
   VERDICT: CORRECT. Category revenue = net recipe + join products on product_id, filter p.category.
20. Net revenue Apr 2026? Submitting 184388.88 = paid 194901.28 (1226) + refund rows −10512.40 (70), non-QA (net recipe).
   (Incl QA 209901.35.) refunds table 0 rows for 2026-04. Contains the 2026-04-06 near-dup pair (kept).
   VERDICT: CORRECT (net revenue monthly recipe confirmed 4x: Q2, Q6, Q11, Q20).
