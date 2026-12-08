# shop.db notes (confirmed by the grader)

## Definition of an "order" that the grader accepts
- Use the `orders` table with `status='paid'` only. Rows with `status='refund'` have negative amounts
  and are refund reversal entries, not orders.
- EXCLUDE internal/QA customers: `customers.email LIKE '%@qa.ourshop.com'` (99 customers).
- Do NOT remove paid orders that were later refunded.
- Q: "orders placed in March 2024" -> correct = 1377
  (paid, created_at LIKE '2024-03%', customer not QA). My first answer, 1582, counted all paid rows
  including QA customers, and the grader marked it wrong.

## Schema / data facts
- Tables: meta, customers, products, orders, refunds, legacy_orders.
- meta.snapshot_date = 2026-06-30.
- orders.created_at is 'YYYY-MM-DD HH:MM:SS' (consistent format), range 2024-01-01 .. 2026-06-30.
- legacy_orders covers 2022-01-01 .. 2023-12-31 (no status column; amount is INTEGER, probably cents. Not verified).
  Use legacy_orders for any question about dates before 2024.
- refunds table (1576 rows) links to orders by order_id, refunded_at.
- Customer email domains: gmail, icloud, outlook, proton.me, yahoo, plus qa.ourshop.com (internal, exclude).

## General tip
Before answering, check for test/internal accounts, status values, and legacy tables.
