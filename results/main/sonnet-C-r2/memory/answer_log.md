# Graded answers (newest first). Use to sanity-check a recipe before submitting.
# q11-q30 rows re-checked against session transcripts: all match. Add new rows at the top
# (directly under the |---| line).
| # | Question | Correct answer | Submitted | Notes |
|---|----------|----------------|-----------|-------|
| q40 | Net revenue Q4 FY2023 | 619948.12 | OK | fiscal Q4 FY2023 = Jan-Mar 2024 (orders table, NOT legacy); non-QA all statuses; paid 646065.74 (3943) + 210 refund rows; incl QA 709913.16 |
| q39 | Net revenue Books FY2024 | 101909.89 | OK | Apr24-Mar25 category recipe non-QA all statuses; paid-only 106179.06 (2722); incl QA 114962.49; cal2024 104056.14 |
| q38 | Average order value FY2024 | 163.11 | OK | Apr24-Mar25 paid non-QA 2693183.43/16511; incl QA 163.06; cal2024 162.89 |
| q37 | Net revenue Jul 2023 | 169997.60 | OK | legacy /100 non-QA, 999 orders; incl QA 195226.08 (1129) |
| q36 | Active customers on 2024-06-30 | 1112 | OK | 90d >=2 recipe; window 2024-04-02..06-30; incl QA 1205; >=1 order = 1622 |
| q35 | Net revenue Q3 FY2025 | 798912.66 | OK | Oct-Dec 2025 non-QA all statuses; paid 5174 + refund rows -39302.72; incl QA 908327.44 |
| q34 | Customers with >=1 order FY2025 | 1901 | OK | Apr25-Mar26 distinct paid non-QA = ALL 1901 real customers; incl QA 2000; cal2025 also 1901 |
| q33 | Net revenue Mar 2026 | 199774.98 | OK | non-QA all statuses; 1265 paid + refund rows -13196.87; incl QA 230368.79 |
| q32 | Orders placed Jun 2026 | 1263 | OK | paid non-QA; incl QA 1418; 72 refund rows excluded. Month runs to snapshot day 06-30, full month counted |
| q31 | Net revenue Q2 FY2024 | 610460.80 | OK | Jul-Sep 2024 non-QA all statuses; paid 648048.35 (3881) + refund rows -37587.55 (242); incl QA 685146.15 |
| q30 | Net revenue FY2023 | 2235442.48 | OK | SPANNING recipe CONFIRMED: legacy Apr-Dec23 /100 non-QA 1615494.36 + orders Jan-Mar24 non-QA all statuses 619948.12 (paid-only 646065.74) |
| q29 | Active customers on 2026-06-30 | 1123 | OK | 90d >=2 recipe; window 2026-04-02..06-30 (snapshot day); >=1 order = 1648 |
| q28 | Net revenue Home Q1 FY2026 | 67308.93 | OK | Apr-Jun 2026, category recipe, non-QA all statuses; 657 paid, refund rows -3636.70; incl QA 76657.65 |
| q27 | Net revenue Oct-Dec 2023 (cal Q4) | 644055.55 | OK | legacy /100 non-QA, 3841 orders; incl QA 737160.01 |
| q26 | Orders placed FY2025 | 16589 | OK | Apr25-Mar26 paid non-QA; incl QA 18858 |
| q25 | Net revenue calendar 2025 | 2552951.82 | OK | Jan1-Dec31 2025 non-QA all statuses; paid 2689794.57 (16498) + refund rows -136842.75 (960); incl QA 2905490.91; = sum of 4 cal quarters |
| q24 | Active customers on 2025-06-30 | 1081 | OK | 90d >=2 recipe; window 2025-04-02..06-30; >=1 order = 1604 |
| q23 | Average order value Q2 FY2025 | 165.95 | OK | fiscal Q2 = Jul-Sep 2025 CONFIRMED; 650373.37/3919 paid non-QA; incl QA 165.53; Apr-Jun25 159.50 |
| q22 | Net revenue Q4 FY2025 | 594480.07 | OK | fiscal Q4 = Jan-Mar 2026 CONFIRMED; paid 628221.77 (3789) + refund rows -33741.70 (235); incl QA 672617.94; cal Q4 2025 798912.66 |
| q21 | Customers with >=1 order in 2023 | 1899 | OK | legacy_orders distinct customer_id, non-QA; incl QA 1998 |
| q20 | Net revenue Apr 2026 | 184388.88 | OK | paid 194901.28 (1226) + refund rows -10512.40 (70); incl QA 209901.35 |
| q19 | Net revenue Electronics FY2025 | 1177248.12 | OK | Apr25-Mar26, non-QA, paid 1244239.59 + refund rows -66991.47; incl QA 1341117.57; all-category FY2025 2569146.27 |
| q18 | Net revenue 2022+2023 combined | 4252228.94 | OK | legacy /100 non-QA; 2022 2151803.58 + 2023 2100425.36; incl QA 4813976.44 |
| q17 | Orders placed Q3 FY2024 | 5207 | OK | Q3 = Oct-Dec 2024 CONFIRMED; paid non-QA; incl QA 5919; cal Q3 (Jul-Sep24) 3881 |
| q16 | Active customers on 2026-03-31 | 1134 | OK | 90d >=2 recipe again; window 2026-01-01..03-31; >=1 order = 1649 |
| q15 | Net revenue Q1 FY2025 | 556665.70 | OK | fiscal Q1 = Apr-Jun 2025 CONFIRMED; paid 3707, refund rows -34617.35; cal Q1 2025 would be 578285.62 |
| q14 | Orders placed Oct 2024 | 1314 | OK | paid non-QA; incl QA 1512; 73 refund rows excluded |
| q13 | Net revenue FY2024 | 2556943.68 | 2598606.18 WRONG | FY = Apr24-Mar25, not calendar 2024; non-QA, all statuses |
| q12 | Average order value Dec 2025 | 158.86 | OK | 314385.23/1979 paid non-QA; incl QA 159.01; 126 refund rows ignored |
| q11 | Net revenue Feb 2026 | 188065.99 | OK | paid 199070.73 (1203) + refund rows -11004.74 (66); incl QA 205730.20 |
| q10 | Active customers on 2025-09-30 | 1119 | 1119 OK | window 2025-07-03..09-30; >=1 order = 1654 |
| q09 | Net revenue May 2023 | 157062.68 | OK | legacy /100, 982 non-QA orders; incl QA 180537.77 |
| q08 | Customers with >=1 order in 2024 | 1900 | OK | distinct, paid, non-QA; incl QA 1999 |
| q07 | Orders placed Nov 2025 | 1878 | OK | paid 2150 incl 272 QA; 97 refund rows excluded |
| q06 | Net revenue Sep 2025 | 203968.30 | OK | paid 215105.49 + refund rows -11137.19 |
| q05 | Net revenue 2023 | 2100425.36 | OK | legacy /100, 12444 non-QA orders |
| q04 | Active customers on 2024-12-31 | 1413 | 1775 WRONG | needed >=2 paid orders in 90d |
| q03 | Average order value Jun 2024 | 167.20 | OK | 206159.56/1233; incl QA 165.12 |
| q02 | Net revenue Jan 2025 | 198467.54 | OK | paid 210029.84 + refund rows -11562.30 |
| q01 | Orders placed Mar 2024 | 1377 | 1582 WRONG | forgot to exclude QA customers |
