# Confirmed SQL recipes (all matched the grader exactly)
Non-QA filter used everywhere: JOIN customers c ON c.id=o.customer_id ... AND c.email NOT LIKE '%@qa.ourshop.com'
Date filter: created_at >= '<start>' AND created_at < '<end-exclusive>'  (text timestamps, no tz).

## Order count  [OK x4: Mar-2024=1377, Nov-2025=1878, Oct-2024=1314, Q3 FY2024 (Oct-Dec 2024)=5207]
SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
  AND o.created_at >= '2024-03-01' AND o.created_at < '2024-04-01';
Wrong variants for Mar-2024: paid incl QA=1582; all statuses non-QA=1453. Refunded paid orders still count.

## Net revenue, 2024+  [OK x4: Jan-2025=198467.54, Sep-2025=203968.30, Feb-2026=188065.99, Apr-2026=184388.88]
SELECT round(sum(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '<start>' AND o.created_at < '<end>';
= paid rows + negative status='refund' rows, refunds counted in the month they happen.
Do NOT also subtract the refunds table (same refunds, would double-count). Wrong alt for Jan-2025:
refunds by original order date = 197071.92.

## Net revenue, pre-2024 (legacy_orders, cents)  [OK x3: 2023=2100425.36, May-2023=157062.68, 2022+2023=4252228.94 (2022=2151803.58)]
SELECT sum(l.amount)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
WHERE c.email NOT LIKE '%@qa.ourshop.com' AND l.created_at >= '<start>' AND l.created_at < '<end>';
(Incl QA would be 2396694.66 / 180537.77 — wrong.) No refunds exist before 2024.
Periods spanning 2023->2024: add legacy (/100) + orders recipe (untested, but tables don't overlap in dates).

## Average order value  [OK x2: Jun-2024=167.20, Dec-2025=158.86]
SELECT round(avg(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '<start>' AND o.created_at < '<end>';
Gross: refunds NOT netted (net/paid-count 161.68 and incl-QA 165.12 were the wrong candidates).
Pre-2024 AOV would presumably be avg(amount)/100.0 on legacy_orders (untested).

## Customers who ordered in a period  [OK x1: 2024=1900]
SELECT count(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '2024-01-01' AND o.created_at < '2025-01-01';
(incl QA = 1999, wrong.)

## Active customers on date D  [OK x3: 2024-12-31=1413, 2025-09-30=1119, 2026-03-31=1134]
Definition (NOT the usual one): non-QA customer with >= 2 PAID orders in the 90 days ending on D, inclusive.
No signup_date filter.
SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
    AND o.created_at >= date('<D>','+1 day','-90 days') AND o.created_at < date('<D>','+1 day')
  GROUP BY o.customer_id HAVING count(*) >= 2);
Wrong guesses for 2024-12-31: ordered in Dec/30d = 1228 or 1199; >=1 order in 90d = 1775.
For D before ~2024-04 the window would need legacy_orders too (untested).

## Net revenue for a fiscal year  [OK-by-grader x1: FY2024=2556943.68]
Same net-revenue recipe with window '<N>-04-01' .. '<N+1>-04-01'. Add legacy (/100) part if window touches pre-2024.

## Net revenue for a fiscal QUARTER  [OK x1: Q1 FY2025=556665.70 = 2025-04-01..2025-07-01]
Fiscal Q1=Apr-Jun, Q2=Jul-Sep, Q3=Oct-Dec, Q4=Jan-Mar of year N+1 (Q1 and Q3 grader-confirmed). Same net-revenue recipe.

## Net revenue for a CATEGORY  [OK x1: Electronics FY2025=1177248.12]
Net-revenue recipe + JOIN products p ON p.id=o.product_id AND p.category='<Cat>'. Refund rows have product_id,
so they are netted by category automatically. Categories clean (6, exact names, 10 products each).
