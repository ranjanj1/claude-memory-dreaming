# shop.db schema and data facts (verified in transcripts)

Tables: meta(key,value) · customers(id,name,email,country,signup_date) · products(id,name,category,price)
orders(id,customer_id,product_id,quantity,amount REAL,status,created_at)
refunds(id,order_id,amount,refunded_at) · legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at)

- meta: snapshot_date = 2026-06-30.
- orders: 2024-01-01 .. 2026-06-30, 49036 rows (46366 'paid', 2670 'refund').
  - The amount on a 'refund' row is negative (-1023.81 .. -4.5). The row is dated at refund time and mirrors a paid order.
  - created_at always has the format 'YYYY-MM-DD HH:MM:SS'. There are no orphan customer_ids and no duplicate paid rows.
- legacy_orders: 2022-01-01 .. 2023-12-31, 28319 rows. amount is in **CENTS** (CONFIRMED: 7355 matches price 73.55).
  It has no status column; every row is a sale.
- refunds table: 1576 rows, 2024-01-10 .. **2025-06-30 only**. refunds.order_id points to the original paid order.
  Within that range it duplicates the 'refund' rows in orders (same amounts and dates, though the times of day differ; in 2025-01 both give 77 rows totalling 11562.30), so subtracting both counts refunds twice.
  After 2025-06 refunds exist only as 'refund' rows in orders. **Use orders, not this table.**
- customers: 2000 total. 99 QA test accounts have emails ending `@qa.ourshop.com`; ALWAYS exclude them.
  The other email domains are gmail, icloud, outlook, proton.me, and yahoo. There are 8 countries.
- signup_date is UNRELIABLE: 5065 paid orders are dated before the customer's signup_date. Don't filter on it.
