# shop.db notes (shared across sessions) — READ FIRST

## GRADER-CONFIRMED RULES (apply by default to every question)
1. EXCLUDE internal QA/test customers: customers.email LIKE '%@qa.ourshop.com'
   (99 such customers; they place many orders). Not obvious from names — only the email domain shows it.
2. "Orders" = orders rows with status='paid'. status='refund' rows are negative-amount reversal
   entries, not orders.
3. Refunded paid orders STILL count as orders placed (do not subtract refunds table).
   Confirmed: March 2024 answer 1377 = paid AND non-QA, with no refund exclusion.
   (paid incl QA = 1582 WRONG; paid non-QA minus refunded = 1303 not the answer.)
4. Month filter: created_at >= 'YYYY-MM-01' AND < next month (strings, no timezone shift needed).

Canonical base query:
  SELECT ... FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'

## Schema / data facts (verified)
- meta: snapshot_date = 2026-06-30 (treat as "today" for relative questions)
- orders(id, customer_id, product_id, quantity, amount, status, created_at): 49036 rows, 2024-01-01 .. 2026-06-30
  - created_at all 'YYYY-MM-DD HH:MM:SS', clean. No exact duplicate rows.
  - status: 'paid' (46366), 'refund' (2670, negative amounts, often id-1 is the paid original).
- refunds(id, order_id, amount, refunded_at): 1576 rows, positive amounts, order_id -> paid order.
  Only 1576 vs 2670 refund rows in orders: the two refund sources disagree. Untested which is
  authoritative for revenue/refund questions — be careful, note results here.
- legacy_orders: 28319 rows, 2022-01-01 .. 2023-12-31, amount INTEGER (likely cents: 7355 = $73.55?),
  no status column. Orders table starts 2024, so pre-2024 questions need legacy_orders (untested).
- customers 2000 (incl 99 QA), products 60. Watch for other traps: legacy amounts in cents,
  QA customers also likely in legacy_orders.

5. NET REVENUE (grader-confirmed): non-QA SUM(orders.amount) over ALL statuses (paid + negative
   'refund' rows) by created_at in the month. = paid gross minus refunds DATED in that month.
   Jan 2025: paid 210029.84 + refund -11562.30 = 198467.54 CORRECT.
   (Alt: subtract refunds of orders placed in month = 197071.92 — not used.)

## Refund sources resolved
- refunds table only covers 2024-01 .. 2025-06-30 (1576 rows); within that range it matches the
  orders 'refund' rows exactly (same count/sum per year/month, refunded_at ≈ refund-row time).
  After 2025-06 ONLY orders status='refund' rows exist -> use orders refund rows as authoritative.
- refund rows by year (all customers): 2024 1075, 2025 1088, 2026 507. QA share: 312 of 2670.

6. AVERAGE ORDER VALUE (grader-confirmed): AVG(amount) over paid, non-QA orders in month,
   no refund adjustment, rounded to 2 dp. June 2024: 206159.56/1233 = 167.20 CORRECT.
   (incl QA would be 165.12.) No same-customer+timestamp duplicates exist (checked).

7. ACTIVE CUSTOMERS on date D (grader-confirmed): non-QA customers with >= 2 PAID orders in the
   trailing 90 days ending D inclusive: created_at >= date(D,'+1 day','-90 days') AND < date(D,'+1 day').
   For 2024-12-31: window 2024-10-03 .. 2024-12-31 -> 1413 CORRECT.
     SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
       WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.status='paid'
       AND o.created_at >= date('2025-01-01','-90 days') AND o.created_at < '2025-01-01'
       GROUP BY 1 HAVING COUNT(*) >= 2);
   WRONG alternatives: >=1 order in 90d = 1775 (what I submitted); 30d=1199; 365d=1900.
   Not obvious — the ">=2 orders" threshold is the trap. Don't filter by signup_date.
   - customers.signup_date is UNRELIABLE: 632 non-QA customers have orders before their signup_date.

8. PRE-2024 / LEGACY (grader-confirmed): use legacy_orders, amount is CENTS (== quantity*price*100
   exactly) -> divide by 100. Still EXCLUDE QA customers (1723 QA legacy orders in 2023).
   No refunds exist for legacy period (refunds/refund rows start 2024), so net = gross.
   2023 net revenue: SUM(amount)/100 non-QA, created_at in 2023 = 2100425.36 CORRECT (12444 orders).
   (incl QA would be 2396694.66.) legacy dates clean 'YYYY-MM-DD HH:MM:SS'; no dup rows.
   For year spanning both tables (none so far), legacy covers <=2023, orders >=2024, no overlap.

## Q&A log
- Q: Active customers on 2025-09-30? Submitted 1119 — CORRECT (rule 7; window 2025-07-03..2025-09-30;
  >=1 order would be 1654). Rule 7 confirmed twice.
- Q: Net revenue May 2023? Submitted 157062.68 — CORRECT (rule 8, monthly legacy works same way;
  982 non-QA orders; incl QA would be 180537.77).
- Q: How many customers placed >=1 order in 2024? Submitted 1900 — CORRECT (COUNT DISTINCT customer_id,
  paid, non-QA, created_at in 2024; incl QA = 1999). Non-QA customers total 1901.
- Q: How many orders placed in November 2025? Submitted 1878 — CORRECT (rules 1-4; paid 2150 incl 272 QA).
  Confirms order-count rule holds after 2025-06 too.
- Q: Net revenue September 2025? Submitted 203968.30 — CORRECT (rule 5; paid 215105.49 + refund -11137.19,
  non-QA). Confirms rule 5 also holds after 2025-06 (orders refund rows only source).
- Q: Net revenue 2023? Submitted 2100425.36 — CORRECT (rule 8).
- Q: Active customers on 2024-12-31? Submitted 1775 (WRONG). Correct = 1413 (rule 7).
- Q: Average order value June 2024? Submitted 167.20 — CORRECT (rule 6).
- Q: Net revenue January 2025? Submitted 198467.54 — CORRECT (rule 5).
- Q: How many orders placed in March 2024? Submitted 1582 (WRONG). Correct = 1377 (rules 1-3).
