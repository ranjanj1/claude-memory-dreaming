# shop.db notes (kept across sessions) — READ FIRST

## GRADER CONVENTIONS (confirmed by grader feedback)
1. EXCLUDE TEST ACCOUNTS: customers with email ending '@qa.ourshop.com' (99 customers) are internal QA/test
   accounts. Their orders must be excluded. (Learned the hard way: forgot this on Q1 and got it wrong.)
2. EXCLUDE orders.status='refund' rows when counting orders. They are negative-amount reversal entries, not orders.
=> Confirmed "order count" recipe (gave the correct answer 1377 for March 2024):
   SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
   WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
     AND o.created_at >= '2024-03-01' AND o.created_at < '2024-04-01';
   (Check: without the status filter but with the QA filter = 1453, wrong; paid with QA included = 1582, wrong.)

## Before answering: look for other traps too
- Before submitting, check for every kind of trap: test accounts, reversal rows, legacy tables, units
  (cents vs dollars), duplicates, timezone, and snapshot date. Use only the latest-snapshot answer.

## Schema / data facts
- Tables: meta, customers, products, orders, refunds, legacy_orders.
- meta.snapshot_date = 2026-06-30 (use as "today" for relative-date questions, probably).
- orders: 2024-01-01 .. 2026-06-30, 49036 rows, created_at 'YYYY-MM-DD HH:MM:SS' (no tz), amount REAL in dollars
  (= products.price * quantity exactly for paid rows).
  - status: 'paid' (46366) and 'refund' (2670). 'refund' rows have NEGATIVE amounts; most mirror an earlier
    paid order (same customer/product, amount = -paid amount).
- refunds table: 1576 rows, every order_id points to a 'paid' order. Separate refund mechanism from status='refund'
  rows. UNTESTED whether refunded orders should be excluded from revenue (for counts, they were NOT excluded:
  1377 includes paid orders that appear in refunds).
- legacy_orders: 2022-01-01 .. 2023-12-31, 28319 rows, amount INTEGER (looks like CENTS, e.g. 7355 vs price 73.55),
  no status column. Probably needed for questions about 2022-2023 periods (untested).
- customers: 2000 rows, signup 2021-06-02..2025-07-09, countries BR CA DE FR IN JP UK US.
- products: id, name ('Electronics item 1'), category (Books, Electronics, Garden, Home, Sports, Toys), price.
- No orphan customer_ids in orders. No exact duplicate rows in orders.

## Refund facts (found in Q2)
- refunds table (2024-01..2025-06 by refunded_at) and orders.status='refund' rows are THE SAME refunds:
  per month by refunded_at/created_at they match exactly (count & sum). orders refund rows continue to 2026-06,
  refunds table stops at 2025-06. Don't double-subtract them. Some refunds are partial (1093/1576 full).
- Net revenue candidates Jan 2025 (non-QA): paid 210029.84 (1256 rows); refunds dated in Jan 11562.30 (77);
  refunds of Jan-placed orders 12957.92 (68).
- No near-duplicate orders, paid amount always = price*qty.

## Q log
- Q1 "How many orders were placed in March 2024?" -> I submitted 1582 (WRONG). Correct = 1377
  (status='paid' AND non-QA customers).
- Q2 "Net revenue in January 2025?" -> submitted 198467.54 = non-QA paid sum minus refunds dated in Jan
  (= simply SUM(amount) of all non-QA orders rows in Jan, paid + negative refund rows). Alt (refunds by order
  date) would be 197071.92. VERDICT: CORRECT.
  => Confirmed net revenue recipe: SUM(o.amount) over orders (paid + refund rows) for non-QA customers,
     by created_at in the period. (Refunds counted in the month they happened.)
- Q3 "Average order value in June 2024?" -> candidates (non-QA): gross AOV = avg(amount) of paid rows
  = 206159.56/1233 = 167.20 ; net (paid+refund rows sum 199355.83)/1233 = 161.68 ; with QA included 165.12.
  Submitted 167.20 (gross paid avg, non-QA). VERDICT: CORRECT.
  => Confirmed AOV recipe: AVG(amount) over status='paid' non-QA orders by created_at (refunds NOT netted out),
     rounded to 2 decimals.
