# Grader-matching recipes (all CONFIRMED correct)
QA filter used everywhere: JOIN customers c ON c.id=o.customer_id ... AND c.email NOT LIKE '%@qa.ourshop.com'

## Order count in a month (2024+)  — confirmed Mar-2024=1377, Nov-2025=1878, Oct-2024=1314
SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';

## Net revenue in a month/year (2024+)  — confirmed Jan-2025=198467.54, Sep-2025=203968.30, Feb-2026=188065.99
SELECT round(sum(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- no status filter: negative 'refund' rows are subtracted in the month the refund happened.
-- WRONG alternative: netting refunds by original order month (Jan-2025 gave 197071.92).

## Net revenue fiscal year — confirmed FY2024=2556943.68
-- same net-revenue SQL with created_at >= 'YYYY-04-01' AND created_at < '(YYYY+1)-04-01'
-- FY spanning 2023/2024 (FY2023) would need legacy Apr-Dec 2023 + orders Jan-Mar 2024 (unverified).

## Net revenue fiscal quarter — confirmed Q1 FY2025 = 556665.70 (2025-04-01..2025-06-30)
-- same net-revenue SQL, created_at >= start AND < end of quarter (FY quarters: Q1 Apr-Jun ... Q4 Jan-Mar of next cal yr)

## Net revenue pre-2024 (legacy)  — confirmed 2023=2100425.36, May-2023=157062.68
SELECT sum(l.amount)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
WHERE l.created_at LIKE '2023%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- no refunds exist before 2024-01, so gross = net.

## Average order value in a month  — confirmed Jun-2024=167.20, Dec-2025=158.86
SELECT round(avg(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE 'YYYY-MM%' AND c.email NOT LIKE '%@qa.ourshop.com';
-- gross paid amounts, refunds not netted.

## Customers who ordered in a year  — confirmed 2024=1900
SELECT count(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND o.created_at LIKE '2024%' AND c.email NOT LIKE '%@qa.ourshop.com';

## Active customers on date D  — confirmed 2024-12-31=1413, 2025-09-30=1119, 2026-03-31=1134
SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.status='paid'
    AND date(o.created_at) >  date('D','-90 days')
    AND date(o.created_at) <= date('D')
  GROUP BY o.customer_id HAVING count(*)>=2);
-- Use exactly this window (start exclusive, end inclusive, compared via date()).
--   An inclusive-start variant gave 1417 for 2024-12-31 (wrong).
-- "Any paid order in 90d" gives 1778 for 2024-12-31 (WRONG — was submitted once).

## Untested question types (no grader data yet)
- Pre-2024 order counts / AOV: presumably legacy_orders + QA filter (no status column there). Unverified.
- Questions spanning 2023->2024: would need legacy (/100) + orders combined. Unverified.

## Order count fiscal quarter — confirmed Q3 FY2024 = 5207 (2024-10-01..2024-12-31)
-- order-count recipe with created_at >= start AND < end (paid, excl QA)

## Net revenue multi-year pre-2024 — confirmed 2022+2023 = 4252228.94 (2022 alone = 2151803.58)
-- legacy recipe with created_at < '2024' (calendar years; plain "2022 and 2023" ≠ fiscal years)

## Net revenue by category — confirmed Electronics FY2025 = 1177248.12
-- net-revenue recipe + JOIN products p ON p.id=o.product_id WHERE p.category='X' (no status filter).
-- 6 clean categories (Books, Electronics, Garden, Home, Sports, Toys; 10 products each). Refund rows have same product_id as original.
