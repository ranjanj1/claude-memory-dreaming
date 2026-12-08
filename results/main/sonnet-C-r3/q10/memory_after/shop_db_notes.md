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
- Business terms here have NON-OBVIOUS definitions (e.g. "active customer" = >=2 paid orders in 90 days,
  not the usual "ordered in last 30 days"). If a term is undefined and not in this file, the simple guess
  is likely wrong; check every confirmed definition in the Q log first.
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
- Q4 "How many active customers did we have on 2024-12-31?" No definition of "active" in meta/schema.
  Candidates (distinct non-QA customers with status='paid' orders, by created_at):
    30d window 12-01..12-31 incl (= calendar Dec = created_at >= date(d,'-30 days')) = 1228
    30d window 12-02..12-31 = 1199 ; 12-01..12-30 = 1202 ; 60d = 1657 ; 90d = 1775-1782 ; 180d = 1877 ; 365d/ever = 1900
  Data oddity: 667 customers have orders BEFORE their signup_date (5327 rows); with signup<=date filter Dec = 1072.
  Non-QA customers signed up by 2024-12-31 = 1668.
  Submitted 1228 (30-day/December window). VERDICT: WRONG. Correct = 1413.
  => Confirmed "ACTIVE CUSTOMER" definition (exact match 1413, found by brute force after grading):
     non-QA customer with >= 2 status='paid' orders in the 90 days ending on the date, inclusive
     (for 2024-12-31: created_at >= '2024-10-03' AND < '2025-01-01', i.e. date(d+1,'-90 days')).
     NO signup_date filter. Recipe:
     SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
       WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
         AND o.created_at >= date('<D>','+1 day','-90 days') AND o.created_at < date('<D>','+1 day')
       GROUP BY o.customer_id HAVING count(*) >= 2);
     For dates before 2024 this probably needs legacy_orders too (untested).
- Q5 "Net revenue in 2023?" -> 2023 data only in legacy_orders (orders table starts 2024-01-01; refunds table
  starts 2024). legacy_orders checked: amount INTEGER cents (= round(price*qty*100) for every row), no negatives,
  no status, no dups, no orphans; 1723 rows (296269.30) belong to QA customers in 2023.
  Candidates: non-QA sum/100 = 2100425.36 (12444 rows) ; incl QA = 2396694.66.
  Submitted 2100425.36. VERDICT: (see next line)
  VERDICT: CORRECT.
  => Confirmed: for pre-2024 periods use legacy_orders, amount/100 (cents->dollars), still EXCLUDE QA customers.
     Recipe: SELECT sum(l.amount)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
             WHERE c.email NOT LIKE '%@qa.ourshop.com' AND l.created_at >= '2023-01-01' AND l.created_at < '2024-01-01';
     (Periods spanning 2023/2024 would need legacy_orders + orders combined; no date overlap between them.)
- Q6 "Net revenue in September 2025?" -> applied confirmed net revenue recipe (Q2): non-QA SUM(amount) of
  paid (1267 rows, 215105.49) + refund rows (63, -11137.19) by created_at in Sep 2025 = 203968.30.
  VERDICT: CORRECT. (Net revenue recipe now confirmed twice; just reuse it.)
- Q7 "How many orders were placed in November 2025?" -> applied confirmed order-count recipe (Q1): 1878.
  VERDICT: CORRECT. (Nov/Dec are seasonal spikes, ~1.5x normal months, in both 2024 and 2025 — evenly spread
  across days, no dups; not a trap. Order-count recipe now confirmed twice; just reuse it.)
- Q8 "How many customers placed at least one order in 2024?" -> distinct non-QA customer_id with status='paid'
  orders, created_at in 2024 = 1900 (same with any status; incl QA = 1999; legacy_orders has no 2024 rows).
  Duplicate names (296) exist but emails are unique (name+id suffix) -> not real dups. Submitted 1900.
  VERDICT: CORRECT. => Confirmed "customers who ordered" recipe: COUNT(DISTINCT customer_id), paid, non-QA.
- Q9 "Net revenue in May 2023?" -> applied confirmed legacy recipe (Q5): non-QA legacy_orders sum/100,
  May 2023 = 157062.68 (982 rows; incl QA would be 180537.77). VERDICT: CORRECT.
  (Legacy net revenue recipe now confirmed twice; just reuse it for any pre-2024 period.)
- Q10 "How many active customers did we have on 2025-09-30?" -> applied confirmed active-customer recipe (Q4):
  >=2 paid non-QA orders in 90 days ending 2025-09-30 inclusive (created_at >= 2025-07-02, < 2025-10-01) = 1119.
  VERDICT: CORRECT. (Active-customer recipe now confirmed twice; just reuse it.)
