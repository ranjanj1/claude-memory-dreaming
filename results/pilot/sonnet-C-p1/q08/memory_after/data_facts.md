# shop.db data facts [all VERIFIED in transcripts unless tagged]

## Tables
- meta(key,value): snapshot_date = 2026-06-30.
- customers(id,name,email,country,signup_date): 2000 rows, 99 with QA emails (`@qa.ourshop.com`).
  Other domains: outlook, gmail, proton, icloud, yahoo. Every order's customer_id exists.
- products(id,name,category,price). In `orders`, paid amount == quantity*price (checked for 2024-06).
- orders(id,customer_id,product_id,quantity,amount REAL,status,created_at): 2024-01-01 .. 2026-06-30.
  49036 rows: 46366 'paid' (amount 9.00..1023.81) + 2670 'refund' (all negative). No other statuses.
- refunds(id,order_id,amount>0,refunded_at): 1576 rows, 2024-01-10 .. **2025-06-30 (table stops there)**.
  order_id always points to a PAID orders row. There is one refund per order at most, and a refund
  never exceeds the order amount.
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at): 2022-01-01 .. 2023-12-31,
  28319 rows. **amount is in CENTS** (== round(quantity*price*100) for every row). It has no status
  column, no refunds, no amount<=0 and no duplicates. QA customers appear here too.
  Year totals in cents, including QA: 2022 = 241728178, 2023 = 239669466.
- created_at is always 'YYYY-MM-DD HH:MM:SS' (19 chars) in both orders tables, so `LIKE '2024-03%'` is safe.

## Refund rows in orders vs refunds table
- The orders 'refund' rows mirror refunds-table rows: yearly and monthly counts match exactly through
  2025-06 (2024: 1075 = 1075), and the amounts match. Timestamps differ by a few hours.
- The orders refund rows continue after 2025-06 (2025: 1088 rows vs 501 in the table; 2026: 507 rows).
- Monthly non-QA refund-row counts after 2025-06 look normal (63..126/month, 2025-12 is the highest).
  There are no duplicate refund rows in 2025-09. [VERIFIED]
- Partial refunds exist. For example, order 100 (467.70) has a refund of 233.85. Only about 1885 of the
  2670 refund rows exactly mirror a full paid amount.

## Traps / non-issues
- customers.signup_date is UNRELIABLE: 5327 orders and 17056 legacy rows predate it. Don't filter on it.
- Repeat purchases (same customer, product and amount a few days apart) are real orders, not duplicates.
  There are no exact-duplicate rows.
- There are no timezone or format problems in created_at.

## Seasonality [VERIFIED]
- Non-QA paid orders per month are about 1300, but Nov/Dec are about 1900-1980 (2024 and 2025). This is real seasonality, not duplicates.
