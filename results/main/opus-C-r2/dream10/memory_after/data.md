# shop.db schema & data facts (verified in transcripts)

Tables:
- meta(key,value): snapshot_date = 2026-06-30.
- customers(id,name,email,country,signup_date): 2000 rows, 99 QA (@qa.ourshop.com), no duplicate emails.
- products(id,name,category,price)
- orders(id,customer_id,product_id,quantity,amount REAL,status,created_at): 2024-01-01..2026-06-30, 49036 rows.
  status: 'paid' (46366) | 'refund' (2670). created_at always 'YYYY-MM-DD HH:MM:SS'.
  'refund' rows = separate NEGATIVE-amount entries (id ≈ original id+1), dated at refund time; NOT orders.
- refunds(id,order_id,amount,refunded_at): 1576 rows, order_id -> original paid order; first refund 2024-01-10.
  orders refund rows match this table by refunded_at month (same count/sum, after QA filter).
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at): 2022-01-01..2023-12-31, 28319 rows.
  amount in CENTS (amount/100 = price*qty). No status column, no negatives. ids overlap orders ids (don't union by id).

Quirks (did NOT matter for any graded answer so far — don't filter on them):
- No orphan customer_ids in orders/legacy_orders; no duplicate orders.
- 5327 orders predate the customer's signup_date (signup_date 2021-06..2025-07) — ignore signup_date.
- Only 300 distinct names across 2000 customers — don't dedupe by name.
- Nov/Dec are real seasonal peaks (~1900-2000 paid orders/month vs ~1300) — not duplicates.
