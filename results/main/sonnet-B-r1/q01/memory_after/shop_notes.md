# Shop DB notes (shop.db, SQLite) — READ FIRST

## GRADER CONVENTIONS (learned from verdicts — apply by default)
1. EXCLUDE internal/test customers: email domain '@qa.ourshop.com' (99 customers, ids e.g. 1,2,3,4,5).
2. EXCLUDE orders with status = 'refund' when counting "orders placed" (count only status='paid').
   Canonical "real orders" filter:
     FROM orders o JOIN customers c ON c.id=o.customer_id
     WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
   (Verified: March 2024 -> 1377 = grader's answer. The naive count 1669 was WRONG.)
   Note: both rules were confirmed together by one verdict; whether e.g. revenue questions
   also want refunds subtracted (refunds table) is not yet verified.
3. Probably also consider legacy_orders (2022-2023, amount in INTEGER cents) for questions
   about dates before 2024 — unverified. legacy_orders has no status column.

## Schema / facts (verified)
- Tables: meta, customers(2000), products(60, 6 categories x10), orders(49036), refunds(1576), legacy_orders(28319)
- meta: snapshot_date = 2026-06-30
- orders.created_at: uniform 'YYYY-MM-DD HH:MM:SS', range 2024-01-01 .. 2026-06-30
- legacy_orders: 2022-01-01 .. 2023-12-31 (no overlap). amount INTEGER, looks like cents
  (7355 vs orders amounts like 35.16).
- orders.status: 'paid' (46366) or 'refund' (2670)
- Oddity: all 1576 refunds rows join to orders with status='paid'; status='refund' orders
  have no refunds row. Partial refunds on paid orders? Unverified.
- orders.amount = products.price*quantity for paid orders (checked Mar 2024).
- Customer email domains: gmail, icloud, outlook, proton.me, yahoo (~380 each), qa.ourshop.com (99).
- Some orders predate customer signup_date (1669 Mar-2024 orders, only 1149 after signup) — not
  used as a filter by the grader in Q1.

## Question log
1. "How many orders were placed in March 2024?" -> correct 1377 (paid, non-QA). I answered 1669 (wrong).
