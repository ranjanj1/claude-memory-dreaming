# shop.db notes (learned across sessions) — READ FIRST

## Canonical "real order" filter (grader-confirmed, Q1)
  FROM orders o JOIN customers c ON c.id = o.customer_id
  WHERE o.status = 'paid'
    AND c.email NOT LIKE '%@qa.ourshop.com'
- Exclude TEST customers: 99 customers with email domain @qa.ourshop.com (internal QA).
  Missed this in Q1 and got it wrong. Likely applies to revenue/customer questions too.
- 'refund' status rows in orders are reversal entries (negative amount, usually id = paid id + 1),
  NOT orders. Exclude them when counting orders.
- Refunded paid orders still counted as orders (Q1: 1377 included the refunded ones).

## Schema / data facts
- meta: snapshot_date = 2026-06-30
- orders: 49036 rows, created_at 'YYYY-MM-DD HH:MM:SS' text, range 2024-01-01 .. 2026-06-30
  status: 'paid' (46366), 'refund' (2670)
- refunds table (1576 rows): refunds.order_id -> paid order id; amount positive.
  (Overlaps the 'refund' rows in orders — don't double-subtract refunds for net revenue; verify.)
- legacy_orders: 28319 rows, 2022-01-01 .. 2023-12-31, amount INTEGER (maybe cents? unverified).
  No date overlap with orders. Questions about 2022-2023 probably need this table.
- customers: 2000; signup_date sometimes AFTER order date (503 in Mar 2024) — did NOT matter for Q1.
- No exact duplicate paid rows found.

## Q log
- Q1 "How many orders were placed in March 2024?" -> answered 1582 (WRONG). Correct = 1377
  = paid, created_at LIKE '2024-03%', excluding @qa.ourshop.com customers.
