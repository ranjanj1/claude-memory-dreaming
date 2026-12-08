# Answered questions (grader's correct value, then the wrong variants for comparison)

| # | Question | Correct | Result | Wrong variants computed |
|---|----------|---------|--------|-------------------------|
| 1 | How many orders were placed in March 2024? | **1377** | WRONG (sent 1582) | 1582 = paid incl QA; 1453 = paid+refund non-QA |
| 2 | Net revenue in January 2025? | **198467.54** | correct | gross 210029.84; refunds by refund date 11562.30 (used); by order date 12957.92 (not used); gross incl QA 241584.46 |
| 3 | Average order value in June 2024? | **167.20** | correct | 206159.56 / 1233 orders |
| 4 | Active customers on 2024-12-31? | **1413** | WRONG (sent 1775) | >=1 order in 90d = 1775; 30d 1199; Q4 1782; 365d 1900; incl QA (>=2, 90d) 1512; signup filter 1239 |
| 5 | Net revenue in 2023? | **2100425.36** | correct | incl QA 2396694.66 |
| 6 | Net revenue in September 2025? | **203968.30** | correct | gross 215105.49 - orders refund rows 11137.19 (63 rows, by created_at); refunds table has 0 rows; gross incl QA 243965.65 |
| 7 | How many orders were placed in November 2025? | **1878** | correct | incl QA paid 2150; all rows 2247; non-QA refund rows 82. Nov/Dec are seasonally high (~1900 vs ~1300), same as 2024 - not an anomaly |
| 8 | How many customers placed at least one order in 2024? | **1900** | correct | distinct non-QA customers with >=1 paid order in 2024. incl QA 1999; any status 1900; excluding fully refunded orders 1900 |
| 9 | Net revenue in May 2023? | **157062.68** | correct | legacy_orders non-QA sum/100 (982 rows); incl QA 180537.77 |
| 10 | Active customers on 2025-09-30? | **1119** | correct | definitions.md rule (>=2 paid, 90d). Variants: >=1/90d 1654; >=1/30d 913; >=2/30d 273 |

Both misses came from a missing filter or definition (QA exclusion in Q1; >=2 orders in Q4).
Neither was an arithmetic error.
