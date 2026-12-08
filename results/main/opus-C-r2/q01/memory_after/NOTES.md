# shop.db notes (learned from graded answers)

## Schema facts
- orders(id, customer_id, product_id, quantity, amount, status, created_at). created_at = 'YYYY-MM-DD HH:MM:SS' (consistent format), range 2024-01-01..2026-06-30.
- meta.snapshot_date = 2026-06-30.
- orders.status: 'paid' or 'refund'. 'refund' rows are NEGATIVE-amount refund entries (a separate row with id ≈ original order id+1), NOT real orders.
- refunds table (order_id -> original paid order). ~1576 rows.
- legacy_orders: 2022-2023 only, amount INTEGER (probably cents? unverified). ids overlap with orders ids.
- customers: 99 internal QA/test accounts with email ending '@qa.ourshop.com'.

## Grader conventions (CONFIRMED)
- "How many orders were placed in March 2024?" -> correct 1377 =
  status='paid' AND created_at LIKE '2024-03%' AND customer email NOT LIKE '%@qa.ourshop.com'.
  * EXCLUDE QA test customers (@qa.ourshop.com)  <- I missed this, submitted 1582 (wrong).
  * EXCLUDE status='refund' rows.
  * Paid orders that were later refunded (in refunds table) are STILL counted.
- Always check for test/QA accounts before answering.
