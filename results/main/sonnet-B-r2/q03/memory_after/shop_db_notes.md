# shop.db notes (from previous sessions)

## Schema
- meta(key,value): snapshot_date = 2026-06-30
- customers(id,name,email,country,signup_date)
- products(id,name,category,price)
- orders(id,customer_id,product_id,quantity,amount REAL,status,created_at) — 2024-01-01 .. 2026-06-30, 49036 rows
- refunds(id,order_id,amount,refunded_at) — 1576 rows, all point to orders with status 'paid'
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER (cents!),created_at) — 2022-01-01 .. 2023-12-31, 28319 rows, no status column

## Data quirks
- orders.status is 'paid' (46366) or 'refund' (2670). 'refund' rows have NEGATIVE amounts;
  they are reversal entries, not real orders (1885 of 2670 exactly mirror an earlier paid order
  with the same customer/product/-amount). Count "orders" as status='paid' only.
- created_at format is uniform 'YYYY-MM-DD HH:MM:SS' (length 19) in orders.
- No exact duplicate rows in orders; no orphan customer_ids.
- **TEST ACCOUNTS: 99 customers have emails @qa.ourshop.com (internal QA). EXCLUDE their orders.**
  (Searching name/email for 'test' finds nothing — check email domains!)
- Do NOT exclude orders that appear in the refunds table when counting orders placed (grader didn't).
- legacy_orders amount is in integer cents (e.g. 7355 = $73.55) — divide by 100 if combining.

## Q&A log
- Q: How many orders were placed in March 2024? -> I answered 1582 (WRONG). Correct = 1377 =
  status='paid' AND created_at in 2024-03 AND customer email NOT LIKE '%@qa.ourshop.com'.
  (Confirmed rule: paid only, exclude QA customers, keep refunded orders.)

## Standard filter for "real orders"
  FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
- Before answering, always look for other hidden quirks (legacy_orders for pre-2024 dates, cents in legacy amounts, refunds).
- Q: What was our net revenue in January 2025? -> 198467.54 (CORRECT).
  = SUM(paid amounts, non-QA, created_at in month) 210029.84 MINUS refunds dated by refunded_at in month 11562.30.
  Equivalently SUM(amount) over paid+refund rows (non-QA) in month — the negative 'refund' rows in orders
  matched the refunds table (by refunded_at) exactly for that month. Revenue = orders.amount (= quantity*price, verified).
  ("Gross revenue" would presumably be the paid-only sum; refunds attributed to refund date, not order date.)
- Q: What was the average order value in June 2024? -> 167.20 (CORRECT).
  = AVG(amount) over standard "real orders" filter (paid, non-QA) for created_at in 2024-06
  (1233 orders, sum 206159.56). Refunds NOT subtracted for AOV. Rounded to 2 decimals was accepted.
