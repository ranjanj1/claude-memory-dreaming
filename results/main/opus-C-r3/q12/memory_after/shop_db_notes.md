# shop.db data facts (verified in sessions Q1-Q10)

## Tables
- meta: snapshot_date = 2026-06-30
- orders(id, customer_id, product_id, quantity, amount REAL, status, created_at):
  49036 rows, created_at 'YYYY-MM-DD HH:MM:SS' text, 2024-01-01..2026-06-30.
  status: 'paid' 46366, 'refund' 2670. A refund row has a negative amount, usually has id = paid id + 1,
  and is dated when the refund happened. Paid amount = product price * quantity (checked for Mar 2024).
- refunds(id, order_id, amount>0, refunded_at): 1576 rows, 2024-01-10..2025-06-30 ONLY.
  Each row mirrors an orders 'refund' row (id = order_id+1, amount negated). The 1094 orders 'refund' rows
  from 2025-07 on have NO refunds-table entry. Don't use this table, and don't subtract refunds twice.
- legacy_orders(id, customer_id, product_id, quantity, amount INTEGER, created_at):
  28319 rows, 2022-01-01..2023-12-31. amount = CENTS (quantity*price*100). No status column, no negative
  rows, no duplicate rows. QA customers appear here too (3405 rows). Its ids overlap refunds.order_id
  only by coincidence.
- customers(id, name, email, country, signup_date): 2000 rows, 99 of them QA (@qa.ourshop.com).
  signup_date runs 2021-06-02..2025-07-09 and is often AFTER a customer's order dates. Don't filter on it
  (Q1 and Q4 were right without it).
- products: 60 products, 6 categories (Electronics, Home, Books, Toys, Garden, Sports), 10 each.

## Checks already done (no need to redo)
- No exact duplicate paid orders. Only one near-duplicate pair (same customer, product, amount and day), in 2026-04, which can be ignored. No orphan customer_ids in orders or legacy_orders.
- Nov/Dec 2025 spike (1878 / 1979 paid non-QA orders vs about 1300 in a normal month) is real seasonality.
  Orders are spread evenly by day. Don't "fix" it.
- Monthly paid non-QA counts are about 1250-1400 outside Nov/Dec. QA customers add about 200-270 per month.
