# Shop DB notes (shop.db, SQLite) — READ FIRST

## GRADER CONVENTIONS (learned from verdicts — apply by default)
1. EXCLUDE internal/test customers: email domain '@qa.ourshop.com' (99 customers, ids e.g. 1,2,3,4,5).
2. EXCLUDE orders with status = 'refund' when counting "orders placed" (count only status='paid').
   Canonical "real orders" filter:
     FROM orders o JOIN customers c ON c.id=o.customer_id
     WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
   (Verified: March 2024 -> 1377 = grader's answer. The naive count 1669 was WRONG.)
   Revenue: QA exclusion also applies (verified Q2). Net revenue = paid + negative 'refund'
   rows in orders (see REFUND MODEL below).
3. Probably also consider legacy_orders (2022-2023, amount in INTEGER cents) for questions
   about dates before 2024 — unverified. legacy_orders has no status column.

## Schema / facts (verified)
- Tables: meta, customers(2000), products(60, 6 categories x10), orders(49036), refunds(1576), legacy_orders(28319)
- meta: snapshot_date = 2026-06-30
- orders.created_at: uniform 'YYYY-MM-DD HH:MM:SS', range 2024-01-01 .. 2026-06-30
- legacy_orders: 2022-01-01 .. 2023-12-31 (no overlap). amount INTEGER, looks like cents
  (7355 vs orders amounts like 35.16).
- orders.status: 'paid' (46366) or 'refund' (2670)
- REFUND MODEL (verified 2nd session): status='refund' orders are NEGATIVE ledger rows
  (amount<0) dated at refund time. They mirror the refunds table exactly (same count & sum per
  month by refunded_at) for 2024-01..2025-06; refunds table ENDS 2025-06, after that only the
  negative order rows exist. So refunds table is redundant/incomplete -> use orders rows.
  refunds.order_id points to the original paid order (some partial refunds: 483 of 1576).
- Net revenue for month M (my convention, see Q2 verdict): SUM(orders.amount) over ALL statuses
  created_at in M, non-QA customers (= paid gross - refunds issued in M).
  Jan 2025: paid gross 210029.84, refunds 11562.30, net 198467.54.
  Alternative (refunds of orders placed in M) would be 210029.84-12957.92.
- orders.amount = products.price*quantity for paid orders (checked Mar 2024).
- Customer email domains: gmail, icloud, outlook, proton.me, yahoo (~380 each), qa.ourshop.com (99).
- Some orders predate customer signup_date (1669 Mar-2024 orders, only 1149 after signup) — not
  used as a filter by the grader in Q1.

## Question log
1. "How many orders were placed in March 2024?" -> correct 1377 (paid, non-QA). I answered 1669 (wrong).
2. "What was our net revenue in January 2025?" -> 198467.54 CORRECT. Formula: SUM(o.amount) all
   statuses (paid + negative refund rows), created_at LIKE '2025-01%', non-QA customers.
   Confirms: QA exclusion applies to revenue too; refunds counted in month issued (ledger style).
   Likely "gross revenue" = paid rows only (unverified).
3. "What was the average order value in June 2024?" -> 167.20 CORRECT (submitted rounded to 2dp).
   Formula: AVG(o.amount) over status='paid', non-QA, created_at LIKE '2024-06%'
   (1233 orders, 206159.56). Refund rows NOT netted in. Variants that would be wrong:
   net/paid-count 161.68; naive all rows 151.93.
