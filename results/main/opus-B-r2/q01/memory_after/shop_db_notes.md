# shop.db — notes for answering questions (verified by the grader)

## Counting orders — CONFIRMED rule
Q: "How many orders were placed in March 2024?" -> correct answer 1377.
Correct query:
  SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND o.created_at LIKE '2024-03%'
    AND c.email NOT LIKE '%@qa.ourshop.com';
- I wrongly submitted 1582 the first time because I didn't exclude QA accounts.
- **Exclude internal test customers**: email domain `@qa.ourshop.com` (99 customers).
- **Exclude status='refund' rows**: they are negative-amount reversal rows, not orders.
- Do NOT exclude paid orders that appear in the `refunds` table (that was not the rule).

## Schema facts
- orders: id, customer_id, product_id, quantity, amount, status ('paid'|'refund'), created_at 'YYYY-MM-DD HH:MM:SS'.
  Range 2024-01-01 .. 2026-06-30. All dates are in a consistent format.
- legacy_orders: 2022-01-01 .. 2023-12-31, no status, amount is INTEGER (probably cents — check before using).
  For pre-2024 questions, legacy_orders is likely the source.
- refunds: order_id -> orders.id (points at paid orders), amount, refunded_at.
- meta: snapshot_date = 2026-06-30 (use as "today" for relative-date questions).
- No orphaned customer/product ids and no duplicate orders found in March 2024.
