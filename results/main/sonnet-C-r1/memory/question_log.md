# Question log — answer, grader verdict, alternatives that were NOT the answer (all non-QA unless noted)
Append new entries in the same format: log candidates BEFORE submitting, add VERDICT after.
Q14-Q30 were all correct straight from the 0_START_HERE.md recipes.

1. Orders Mar 2024? WRONG 1582 (incl QA). Correct 1377 (paid, non-QA). Not: excl later-refunded 1303.
2. Net revenue Jan 2025? 198467.54 CORRECT = paid 210029.84 − refunds issued Jan 11562.30.
   Not: refunds by original order date 197071.92.
3. AOV Jun 2024? 167.20 CORRECT = 206159.56/1233. Not: incl QA 165.12; net/paid count 161.68.
4. Active customers 2024-12-31? WRONG 1775 (>=1 paid, 90d). Correct 1413 = >=2 paid, 2024-10-03..12-31.
   Not: start 10-02 1417, 10-04 1405, 30d 1199, Dec 1228, 180d 1877, year 1900, signup-gated 1668.
5. Net revenue 2023? 2100425.36 CORRECT (legacy/100). Not: incl QA 2396694.66.
6. Net revenue Sep 2025? 203968.30 CORRECT = paid 215105.49 (1267) + refund rows −11137.19 (63). Incl QA 230865.12.
7. Orders Nov 2025? 1878 CORRECT. Not: incl QA 2150.
8. Customers with >=1 order in 2024? 1900 CORRECT (of 1901). Not: incl QA 1999.
9. Net revenue May 2023? 157062.68 CORRECT (982 legacy rows). Not: incl QA 180537.77.
10. Active customers 2025-09-30? 1119 CORRECT (2025-07-03..09-30). Not: start 07-02 1133, 07-04 1107.
11. Net revenue Feb 2026? 188065.99 CORRECT = paid 199070.73 (1203) + refund rows −11004.74 (66). Incl QA 205730.20.
12. AOV Dec 2025? 158.86 CORRECT = 314385.23/1979. Not: incl QA 159.01; net/count 149.97.
13. Net revenue FY2024? WRONG 2598606.18 (calendar 2024). Correct 2556943.68 = net recipe 2024-04-01..2025-03-31,
   the UNIQUE match among all rolling 12-month windows. Not: by orig order date 2595345.03; paid excl
   refunded 2571800.71; incl QA 2951489.69. Cause: false "FY = calendar year" note in memory.
14. Orders Oct 2024? 1314 CORRECT.
15. Net revenue Q1 FY2025? 556665.70 CORRECT (2025-04..06) = paid 591283.05 (3707) − 34617.35 (226).
   Not: Jan-Mar 2025 578285.62; Jan-Mar 2026 594480.07.
16. Active customers 2026-03-31? 1134 CORRECT (2026-01-01..03-31). Not: start 01-02 1128, 12-31 1154, >=1 order 1649.
17. Orders Q3 FY2024? 5207 CORRECT (2024-10..12). Not: Jul-Sep 2024 3881; Oct-Dec 2025 5174.
18. Net revenue across 2022 and 2023? 4252228.94 CORRECT (calendar, legacy). Not: incl QA 4813976.44;
   FY2022+FY2023 4380010.07.
19. Net revenue Electronics FY2025? 1177248.12 CORRECT = paid 1244239.59 (2767) − 66991.47 (173).
   Not: calendar 2025 1173245.28; incl QA 1341117.57.
20. Net revenue Apr 2026? 184388.88 CORRECT = paid 194901.28 (1226) − 10512.40 (70). Incl QA 209901.35.
21. Customers with >=1 order in 2023? 1899 CORRECT (legacy_orders 2023, distinct non-QA). Not: incl QA 1998.
22. Net revenue Q4 FY2025? 594480.07 CORRECT (2026-01..03) = paid (3789 rows) + refund rows −33741.70.
   Not: Jan-Mar 2025 578285.62; incl QA 672617.94.
23. AOV Q2 FY2025? 165.95 CORRECT = 650373.37/3919 (2025-07..09, paid non-QA). Not: net/count 157.97;
   incl QA 165.53; Apr-Jun 2025 159.50.
24. Active customers 2025-06-30? 1081 CORRECT (recipe, 2025-04-02..06-30). Not: start 04-03 1068, 04-01 1086.
25. Net revenue calendar 2025? 2552951.82 CORRECT = paid (16498 rows) + refund rows −136842.75 (2025-01-01..12-31, non-QA).
26. Orders FY2025? 16589 CORRECT (paid non-QA 2025-04-01..2026-03-31 = 3707+3919+5174+3789). Not: calendar 2025 16498; incl QA 18858.
27. Net revenue Oct-Dec 2023 (calendar)? 644055.55 CORRECT (legacy, 3841 non-QA rows). Not: incl QA 737160.01 (4400).
28. Net revenue Home Q1 FY2026? 67308.93 CORRECT (2026-04..06) = paid 70945.63 (657) − 3636.70 (47).
   Alternatives: incl QA 76657.65; Jan-Mar 2026 60641.25.
29. Active customers 2026-06-30? 1123 CORRECT (recipe, 2026-04-02..06-30). Not: start 04-01 1129, 04-03 1113.
30. Net revenue FY2023? 2235442.48 CORRECT = legacy 2023-04..12 /100 1615494.36 (9603 rows) + orders net Jan-Mar 2024 619948.12.
   Alternatives: incl QA 2554818.73; calendar 2023 2100425.36.
31. Net revenue Q2 FY2024? 610460.80 CORRECT (2024-07..09) = paid (3881 rows) + refund rows −37587.55. Not: incl QA 685146.15; Oct-Dec24 795471.71; Apr-Jun24 572725.55.
32. Orders Jun 2026? 1263 CORRECT (paid non-QA). Not: incl QA 1418; all rows incl refunds+QA 1490.
33. Net revenue Mar 2026? 199774.98 CORRECT = paid 212971.85 (1265) + refund rows −13196.87 (81). Alternatives: incl QA 230368.79.
34. Customers with >=1 order in FY2025? 1901 CORRECT (paid non-QA 2025-04-01..2026-03-31, all 1901 real customers). Alternatives: calendar 2025 1901; incl QA 2000.
35. Net revenue Q3 FY2025? 798912.66 CORRECT (2025-10..12) = paid (5174 rows) + refund rows −39302.72. Alternatives: incl QA 908327.44; Oct-Dec24 795471.71.
36. Active customers 2024-06-30? 1112 CORRECT (recipe, 2024-04-02..06-30). Alternatives: start 04-03 1097, 04-01 1125.
37. Net revenue Jul 2023? 169997.60 CORRECT (legacy non-QA, 999 rows /100). Alternatives: incl QA 195226.08 (1129).
38. AOV FY2024? 163.11 CORRECT = 2693183.43/16511 (paid non-QA 2024-04-01..2025-03-31). Alternatives: incl QA 163.06; net/count 154.86; calendar 2024 162.89.
39. Net revenue Books FY2024? 101909.89 CORRECT (2024-04-01..2025-03-31) = paid (2722 rows) + refund rows −4269.17 (139).
   Alternatives: incl QA 114962.49; calendar 2024 104056.14. VERDICT: CORRECT.
40. Net revenue Q4 FY2023? 619948.12 (2024-01..03, orders) = paid (3943 rows) + refund rows −26117.62.
   Alternatives: incl QA 709913.16; Jan-Mar 2023 legacy 484931.00.
   VERDICT: CORRECT.
