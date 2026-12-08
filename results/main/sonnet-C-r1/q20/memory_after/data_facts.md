# shop.db data facts (verified in sessions Q1-Q10)

## Tables
meta(key,value): only snapshot_date = 2026-06-30. No metric definitions stored anywhere.
customers(id,name,email,country,signup_date) 2000 rows; 99 are QA (@qa.ourshop.com) -> 1901 real.
  Other domains: gmail/outlook/proton/icloud/yahoo. signup_date 2021-06-02..2025-07-09 (unreliable).
  8 countries: BR CA DE FR IN JP UK US.
products(id,name,category,price REAL) 60 rows.
orders(id,customer_id,product_id,quantity,amount REAL,status,created_at) 49,036 rows,
  2024-01-01 .. 2026-06-30. created_at 'YYYY-MM-DD HH:MM:SS' (all length 19, no tz).
  status only 'paid' (46,366) / 'refund' (2,670). QA customers own 5,818 orders rows.
refunds(id,order_id,amount,refunded_at) 1,576 rows, refunded_at 2024-01-10 .. 2025-06-30 ONLY.
legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at) 28,319 rows,
  2022-01-01 .. 2023-12-31 (2023: 14,167 rows). No status column. No date overlap with orders.

## Quirks / traps (already checked — don't re-investigate)
- 'refund' rows in orders: amount = −(refund amount), dated at REFUND time, usually id = original id + 1,
  same customer/product. Through 2025-06 they mirror the refunds table exactly (count & sum per month);
  after 2025-06 only the orders 'refund' rows exist.
- 483 of 1,576 refunds are PARTIAL (refund amount < order amount). refunds.order_id always -> a 'paid' row.
- refunds.order_id refers to orders.id, never legacy_orders (ids overlap numerically — don't join them).
- legacy amount = round(price*qty*100) for ALL rows -> cents. Comparing with `!= p.price*qty*100` shows
  false mismatches (REAL float error); use cast(round(p.price*l.quantity*100) as int).
- orders.amount = price*quantity for paid rows (0 mismatches in 2024-03, 2024-06, 2025-09, 2025-11).
- No orphan customer/product ids. No exact duplicate rows in orders or legacy.
  Only 2 near-dup paid pairs (2024-07-04 cust 1643; 2026-04-06 cust 685) — genuine, keep them.

## Reference numbers (non-QA, paid, orders)
Monthly paid counts: 2024-03 1377, 2024-06 1233, 2024-10 1314, 2024-11 1945, 2024-12 1948,
2025-01 1256, 02 1164, 03 1278, 04 1240, 05 1232, 06 1235, 07 1330, 08 1322, 09 1267, 10 1317,
11 1878, 12 1979, 2026-01 1321, 2026-02 1203.
Legacy non-QA monthly counts: 2023-03 1020, 04 970, 05 982, 06 908, 07 999.
