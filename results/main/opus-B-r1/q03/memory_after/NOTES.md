# shop.db notes (shared across sessions) — READ BEFORE ANSWERING

## Grader conventions (confirmed by graded answers)
1. EXCLUDE TEST CUSTOMERS: customers with email ending '@qa.ourshop.com' (99 of 2000) are internal QA
   accounts. Their orders do not count. (Missed this on Q1 -> wrong answer.)
2. "Orders" = orders rows with status='paid'. status='refund' rows are negative-amount reversal rows
   (e.g. refund row id 19 reverses paid order 18), not new orders.
   Confirmed: March 2024 = paid AND non-QA customer -> 1377 (correct).

## Standard filter
  FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'

## Schema facts
- orders(id, customer_id, product_id, quantity, amount, status, created_at). created_at is
  'YYYY-MM-DD HH:MM:SS' (all 19 chars), range 2024-01-01..2026-06-30. Amount = price*quantity exactly.
- refunds(order_id, amount, refunded_at): 1576 rows referencing paid orders. orders has 2670
  refund-status rows (mismatch, not investigated). For non-QA customers, refunds table (by refunded_at)
  and orders status='refund' rows (by created_at, negative amounts) gave the SAME total for Jan 2025.
- legacy_orders: 2022-2023 only, amount INTEGER (maybe cents? unverified), no status column.
  orders table starts 2024-01-01, so pre-2024 questions need legacy_orders.
- meta: snapshot_date = 2026-06-30 (use as "today" for relative-date questions).
- customers: 2000 rows, signup_date; 503 March-2024 orders are dated before the customer's signup_date
  (data quirk; not used as a filter in the confirmed answer).
- No exact duplicate paid rows found. Timezone shifts barely change monthly counts.

3. NET REVENUE = paid gross (standard filter, by created_at month) MINUS refunds dated in that month
   (refunds.refunded_at, original order's customer non-QA). Confirmed Q2.

## Q log
- Q1 "How many orders were placed in March 2024?" Submitted 1582 (paid only) -> WRONG; correct 1377
  (paid + exclude QA emails). Other counts for reference: all statuses 1669, all statuses non-QA 1453.
- Q2 "Net revenue January 2025?" paid gross non-QA 210029.84 - refunds refunded in Jan 11562.30
  = 198467.54 -> CORRECT. (Alt: refunds by order date 12957.92 — not used.)
- Q3 "Average order value June 2024?" standard filter (paid, non-QA), created_at June 2024:
  sum 206159.56 / 1233 orders = 167.20 -> CORRECT. (AOV = gross paid avg, no refund netting.)
