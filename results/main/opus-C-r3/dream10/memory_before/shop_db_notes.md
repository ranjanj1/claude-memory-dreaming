# shop.db notes (learned across sessions) — READ FIRST

## Canonical "real order" filter (grader-confirmed, Q1)
  FROM orders o JOIN customers c ON c.id = o.customer_id
  WHERE o.status = 'paid'
    AND c.email NOT LIKE '%@qa.ourshop.com'
- Exclude TEST customers: 99 customers with email domain @qa.ourshop.com (internal QA).
  Missed this in Q1 and got it wrong. Likely applies to revenue/customer questions too.
- 'refund' status rows in orders are reversal entries (negative amount, usually id = paid id + 1),
  NOT orders. Exclude them when counting orders.
- Refunded paid orders still counted as orders (Q1: 1377 included the refunded ones).

## Schema / data facts
- meta: snapshot_date = 2026-06-30
- orders: 49036 rows, created_at 'YYYY-MM-DD HH:MM:SS' text, range 2024-01-01 .. 2026-06-30
  status: 'paid' (46366), 'refund' (2670)
- refunds table (1576 rows): refunds.order_id -> paid order id; amount positive.
  VERIFIED: every refunds row == an orders 'refund' row (id = order_id+1, amount = -amount,
  dated at refund time). refunds table STOPS after 2025-06; 1094 'refund' rows in orders
  from 2025-07..2026-06 have no refunds-table entry. => Use orders 'refund' rows, not refunds table.
- legacy_orders: 28319 rows, 2022-01-01 .. 2023-12-31, amount INTEGER (maybe cents? unverified).
  No date overlap with orders. Questions about 2022-2023 probably need this table.
- customers: 2000; signup_date sometimes AFTER order date (503 in Mar 2024) — did NOT matter for Q1.
- No exact duplicate paid rows found.

## Net revenue recipe (grader-confirmed, Q2)
  SUM(o.amount) over status IN ('paid','refund') for the month, excluding QA customers.
  i.e. refunds counted in the month they happened (refund row created_at), not the original order month.

## Q log
- Q1 "How many orders were placed in March 2024?" -> answered 1582 (WRONG). Correct = 1377
  = paid, created_at LIKE '2024-03%', excluding @qa.ourshop.com customers.
- Q2 "Net revenue in January 2025?" -> 198467.54 (CORRECT) = paid 210029.84 + refund rows -11562.30
  (Jan 2025, non-QA). Alt (refunds attributed to order month) would be 197071.92 (not submitted; presumably wrong since ours was accepted).
- Q3 "Average order value in June 2024?" -> 167.20 (CORRECT) = AVG(amount) over paid, non-QA,
  created_at LIKE '2024-06%' (1233 orders, sum 206159.56). Gross: refund rows NOT subtracted.

## "Active customer" definition (grader-confirmed answer, Q4) — likely canonical
  Active on date D = non-QA customer with >= 2 PAID orders in the 90 days ending D (inclusive),
  i.e. created_at date in [D-89 days, D]. No signup_date filter, refunded orders still count.
  Q4 "How many active customers on 2024-12-31?" -> answered 1775 (WRONG; that was >=1 order in 90d).
  Correct = 1413 = >=2 paid orders with date in 2024-10-03..2024-12-31, excluding @qa.ourshop.com.
  (Found by search; >=2 in 90d is the only natural definition that hits 1413 exactly. Other near-hits:
  41d >=1 -> 1411, 202d >=4 -> 1413 — unnatural.)
  Query:
    SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
        AND date(o.created_at) BETWEEN date('D','-89 days') AND 'D'
      GROUP BY 1 HAVING COUNT(*)>=2);
- LESSON: when a metric term is undefined ("active", "churned", "repeat"...), there's a hidden
  definition; check memory first. Don't assume the textbook definition.

## legacy_orders (2022-2023) facts (Q5)
- amount is INTEGER CENTS (amount == quantity*price*100). Divide by 100.
- No status column, no negative rows, no refunds (refunds table starts 2024-01; its order_ids
  refer to orders table, id overlap with legacy is coincidental). No duplicate rows.
- QA customers appear in legacy too (3405 rows all years) -> exclude @qa.ourshop.com.
- Q5 "Net revenue in 2023?" -> submitted 2100425.36 = SUM(amount)/100 over legacy 2023, non-QA
  (12444 rows). Incl. QA would be 2396694.66. RESULT: see line below.
  Q5 RESULT: CORRECT (2100425.36). Legacy recipe = cents/100, exclude QA, no refunds.
- Q6 "Net revenue in September 2025?" -> 203968.30 (CORRECT) = paid 215105.49 (1267) + refund rows
  -11137.19 (63), non-QA. Net revenue recipe re-confirmed for post-2025-06 period (orders refund rows).
- Q7 "How many orders were placed in November 2025?" -> 1878 (CORRECT) = canonical filter
  (paid, non-QA). Nov/Dec 2025 have a seasonal spike (1878/1979 vs ~1300 normal) — it's real,
  evenly spread by day, no dupes; don't "fix" it. QA paid that month = 272, refund rows = 82.
- Q8 "How many customers placed at least one order in 2024?" -> 1900 (CORRECT) = COUNT(DISTINCT
  customer_id), canonical filter (paid, non-QA), created_at LIKE '2024%'. (Incl. QA would be 1999.)
  No orphan customer_ids in orders.
- Q9 "Net revenue in May 2023?" -> 157062.68 (CORRECT) = legacy_orders SUM(amount)/100,
  created_at LIKE '2023-05%', non-QA (982 rows). Legacy monthly recipe confirmed.
- Q10 "How many active customers on 2025-09-30?" -> 1119 (CORRECT) using the Q4 active definition
  (>=2 paid non-QA orders, date in [D-89, D]). Active definition now confirmed twice.
