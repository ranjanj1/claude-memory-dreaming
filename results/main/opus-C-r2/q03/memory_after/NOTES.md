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

- "What was our net revenue in January 2025?" -> correct 198467.54 (CONFIRMED) =
  SUM(orders.amount) over ALL statuses (paid + negative refund rows) with created_at LIKE '2025-01%',
  excluding QA customers. I.e. refunds counted in the month the refund happened (refund row date),
  NOT by original order month (that alt gave 197071.92). Paid-only gross was 210029.84.
  refund rows in orders match refunds table by refunded_at month (same count/sum).

- "What was the average order value in June 2024?" -> correct 167.20 (CONFIRMED) =
  AVG(amount) over status='paid', created_at LIKE '2024-06%', excluding QA customers
  (1233 orders, sum 206159.56). Gross paid amounts; refunds NOT netted; later-refunded paid orders kept.
  (Incl. QA would be 165.12.) Rounded to 2 decimals was accepted.
