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

## Q&A log
- Q: Average order value June 2024? Submitted 167.20 — CORRECT (rule 6).
- Q: Net revenue January 2025? Submitted 198467.54 — CORRECT (rule 5).
- Q: How many orders placed in March 2024? Submitted 1582 (WRONG). Correct = 1377 (rules 1-3).
