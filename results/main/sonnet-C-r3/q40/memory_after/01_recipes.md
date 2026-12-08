# Confirmed SQL recipes (each [OK] value matched the grader exactly)
Non-QA filter used everywhere: JOIN customers c ON c.id=o.customer_id ... AND c.email NOT LIKE '%@qa.ourshop.com'
Date filter: created_at >= '<start>' AND created_at < '<end-exclusive>'  (text timestamps, no tz).
For period boundaries (FY, quarters, mixed legacy/orders windows) see fiscal-year.md.

## Order count  [OK x6: Jun-2026=1263, Mar-2024=1377, Nov-2025=1878, Oct-2024=1314, Q3 FY2024 (Oct-Dec 2024)=5207, FY2025 (Apr25-Mar26)=16589]
SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
  AND o.created_at >= '2024-03-01' AND o.created_at < '2024-04-01';
Wrong variants for Mar-2024: paid incl QA=1582; all statuses non-QA=1453. Refunded paid orders still count.

## Net revenue, 2024+  [OK x5: Jan-2025=198467.54, Sep-2025=203968.30, Feb-2026=188065.99, Mar-2026=199774.98, Apr-2026=184388.88]
SELECT round(sum(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '<start>' AND o.created_at < '<end>';
= paid rows + negative status='refund' rows, refunds counted in the month they happen.
Do NOT also subtract the refunds table (same refunds; would double-count). Wrong alt for Jan-2025:
refunds by original order date = 197071.92.
Same recipe confirmed for longer windows: calendar 2025=2552951.82 (Q25), FY2024=2556943.68 (Q13), Q1 FY2025=556665.70 (Q15), Q4 FY2025 (Jan-Mar 2026)=594480.07 (Q22), Q2 FY2024 (Jul-Sep 2024)=610460.80 (Q31), Q3 FY2025 (Oct-Dec 2025)=798912.66 (Q35), Q4 FY2023 (Jan-Mar 2024, orders only)=619948.12 (Q40).

## Net revenue for a CATEGORY  [OK x3: Electronics FY2025=1177248.12, Home Q1 FY2026 (Apr-Jun 2026)=67308.93, Books FY2024=101909.89]
Net-revenue recipe + JOIN products p ON p.id=o.product_id AND p.category='<Cat>'.
Wrong alts: paid-only 1244239.59, incl-QA 1341117.57.

## Net revenue, pre-2024 (legacy_orders, cents)  [OK x5: 2023=2100425.36, May-2023=157062.68, Jul-2023=169997.60, 2022+2023=4252228.94, Oct-Dec 2023=644055.55]
SELECT sum(l.amount)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
WHERE c.email NOT LIKE '%@qa.ourshop.com' AND l.created_at >= '<start>' AND l.created_at < '<end>';
(2022 alone = 2151803.58. Incl-QA alts: 2023=2396694.66, May-2023=180537.77, 2022+23=4813976.44, all wrong.)
No refunds exist before 2024.
FY2023 (crosses into 2024) = legacy + orders sum = 2235442.48 [OK Q30]; recipe in fiscal-year.md.

## Average order value  [OK x4: Jun-2024=167.20, Dec-2025=158.86, Q2 FY2025 (Jul-Sep 2025)=165.95, FY2024 (Apr24-Mar25)=163.11]
SELECT round(avg(o.amount),2) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '<start>' AND o.created_at < '<end>';
Gross: refunds NOT netted. Wrong alts: net/paid-count (Jun-24 161.68, Dec-25 149.97), incl-QA (165.12, 159.01).
UNTESTED: pre-2024 AOV presumably avg(amount)/100.0 on legacy_orders (no status column there).

## Customers who ordered in a period  [OK x3: 2024=1900, FY2025 (Apr25-Mar26)=1901, 2023=1899 (legacy_orders, same filter, no status col)]
SELECT count(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.id=o.customer_id
WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at >= '2024-01-01' AND o.created_at < '2025-01-01';
(incl QA = 1999, wrong.) Pre-2024: same on legacy_orders l, no status filter (2023: incl-QA 1998 and
signup<2024 filter 1201 were both wrong).

## Active customers on date D  [OK x6: 2024-12-31=1413, 2025-09-30=1119, 2026-03-31=1134, 2025-06-30=1081, 2026-06-30=1123, 2024-06-30=1112]
Definition (NOT the usual one): non-QA customer with >= 2 PAID orders in the 90 days ending on D, inclusive.
No signup_date filter.
SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
    AND o.created_at >= date('<D>','+1 day','-90 days') AND o.created_at < date('<D>','+1 day')
  GROUP BY o.customer_id HAVING count(*) >= 2);
(For D=2026-03-31 the window starts 2026-01-01.) Wrong guesses for 2024-12-31: ordered in Dec/30d = 1228
or 1199; >=1 order in 90d = 1775.
UNTESTED: for D before ~2024-04 the window would also need legacy_orders rows.
