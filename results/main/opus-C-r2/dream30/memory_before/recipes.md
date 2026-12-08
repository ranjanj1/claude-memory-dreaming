# Grader-matching recipes (every one CONFIRMED by a graded answer; Q# in answers.md)
QA filter used everywhere: JOIN customers c ON c.id=o.customer_id ... AND c.email NOT LIKE '%@qa.ourshop.com'
Date ranges: month -> created_at LIKE 'YYYY-MM%'; quarter/FY -> created_at >= 'start' AND created_at < 'end-exclusive'.

## Order count (2024+) — Mar-2024=1377 (Q1), Nov-2025=1878 (Q7), Oct-2024=1314 (Q14), Q3 FY2024=5207 (Q17), FY2025=16589 (Q26)
SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- quarter: replace LIKE with >= '2024-10-01' AND < '2025-01-01' (= sum of the monthly counts)

## Net revenue (2024+) — Jan-2025=198467.54 (Q2), Sep-2025=203968.30 (Q6), Q4 FY2025=594480.07 (Q22), Feb-2026=188065.99 (Q11),
##   Apr-2026=184388.88 (Q20), Q1 FY2025=556665.70 (Q15), FY2024=2556943.68 (Q13), calendar 2025=2552951.82 (Q25)
SELECT round(sum(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- NO status filter: negative 'refund' rows are subtracted in the month the refund happened.
-- FY: created_at >= 'YYYY-04-01' AND < '(YYYY+1)-04-01'. Quarter: see fiscal-year.md.
-- WRONG: netting refunds by original order month (Jan-2025 gave 197071.92); calendar yr for FY.

## Net revenue by category — Electronics FY2025=1177248.12 (Q19), Home Q1 FY2026=67308.93 (Q28)
-- net-revenue recipe + JOIN products p ON p.id=o.product_id AND p.category='Electronics' (no status filter).
-- Refund rows carry the original order's product_id, so they net into the right category.

## Net revenue pre-2024 (legacy) — 2023=2100425.36 (Q5), May-2023=157062.68 (Q9), 2022+2023=4252228.94 (Q18), Oct-Dec 2023=644055.55 (Q27)
SELECT sum(l.amount)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
WHERE l.created_at LIKE '2023%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- No refunds before 2024, gross = net. 2022 alone = 2151803.58. Both years: created_at < '2024'.

## Average order value — Jun-2024=167.20 (Q3), Dec-2025=158.86 (Q12), Q2 FY2025=165.95 (Q23, quarter range)
SELECT round(avg(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- gross paid amounts, refunds not netted.

## Customers who ordered in a year — 2024=1900 (Q8), 2023=1899 (Q21)
SELECT count(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE '2024%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- pre-2024: same on legacy_orders l (no status col), LIKE '2023%' -> 1899 (CONFIRMED Q21).

## Active customers on date D — 2024-12-31=1413 (Q4), 2025-09-30=1119 (Q10), 2026-03-31=1134 (Q16), 2025-06-30=1081 (Q24), 2026-06-30=1123 (Q29)
SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.status='paid'
    AND date(o.created_at) >  date('D','-90 days')
    AND date(o.created_at) <= date('D')
  GROUP BY o.customer_id HAVING count(*)>=2);
-- Exactly this window (start exclusive, end inclusive, via date()). Inclusive start gave 1417 (wrong).
-- "Any paid order in 90d" gave 1778 (WRONG, Q4).

## Net revenue spanning 2023->2024 — FY2023=2235442.48 (Q30, CONFIRMED)
-- legacy_orders sum/100.0 for 2023-04-01..<2024-01-01 (1615494.36) + orders net-revenue recipe for 2024-01-01..<2024-04-01 (619948.12). QA filter on both.

## Untested (no grader data yet — verify by reasoning, flag uncertainty)
- Pre-2024 order counts / AOV: presumably legacy_orders + QA filter (no status column; every row = order).

