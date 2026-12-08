# shop.db notes (verified by grader feedback)

## Schema facts
- meta: snapshot_date = 2026-06-30
- orders: 2024-01-01 .. 2026-06-30, created_at 'YYYY-MM-DD HH:MM:SS' (all clean format)
  - status 'paid' = real orders; status 'refund' = separate negative-amount rows mirroring a paid order (NOT orders)
- legacy_orders: 2022-01-01 .. 2023-12-31 (no status col, amount INTEGER — maybe cents? unverified)
- refunds table: 1576 rows with order_id (separate from 'refund' rows in orders)
- customers: 99 are internal test accounts with email ending '@qa.ourshop.com' -> EXCLUDE

## Graded Q&A
- "How many orders in March 2024?" -> correct 1377
  = orders status='paid', created_at LIKE '2024-03%', customer email NOT LIKE '%@qa.ourshop.com'
  (I wrongly submitted 1582 by not excluding QA customers. Refunded orders were NOT excluded.)

## Default rules for counting orders
1. status='paid' only (drop 'refund' rows)
2. exclude customers with @qa.ourshop.com emails
3. don't exclude orders that were later refunded (for counts at least)
4. for pre-2024 periods, legacy_orders likely needed (unverified)

- "What was our net revenue in January 2025?" -> correct 198467.54
  = sum(amount) paid orders in 2025-01 (210029.84) minus refunds dated 2025-01 (11562.30), QA customers excluded.
  Simplest: sum(amount) over ALL orders rows (paid + negative 'refund' rows) with created_at in month, non-QA.
  'refund' rows in orders are dated at refund time and mirror refunds table (refunds.refunded_at, same amounts;
  refunds.order_id points to the ORIGINAL paid order). Do not subtract both (double count).

## Default rules for revenue
- net revenue = paid amounts in period minus refunds dated in period (by refund date), excluding QA customers.

- "What was the average order value in June 2024?" -> correct 167.20 (submitted rounded to 2dp)
  = avg(amount) over status='paid' orders in 2024-06, QA customers excluded (1233 orders, sum 206159.56).
  Gross AOV: refunds NOT subtracted. (Incl. QA would be 165.12; net/count would be 161.68 — both wrong/unused.)

## Default rules for AOV
- avg(amount) of paid, non-QA orders in period; ignore refunds.

- "How many active customers did we have on 2024-12-31?" -> correct 1413 (I wrongly submitted 1775)
  ACTIVE CUSTOMER = non-QA customer with >= 2 paid orders in the trailing 90-day window:
    date(created_at) > date(D,'-90 days') AND date(created_at) <= D   (i.e. 2024-10-03..2024-12-31)
  SQL: select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
       where o.status='paid' and c.email not like '%@qa.ourshop.com' and date(o.created_at)>date(D,'-90 days')
       and date(o.created_at)<=D group by o.customer_id having count(*)>=2);
  Wrong variants: >=1 order in 90d = 1775; 30d=1199; 60d=1657; signup_date filter changes nothing useful
  (note: 5065 paid orders predate the customer's signup_date — signup_date unreliable, don't filter on it).
  Lesson: when a metric is undefined, "active" here meant repeat buyer (>=2 orders/90d), not just any order.

- "What was our net revenue in 2023?" -> correct 2100425.36
  = sum(legacy_orders.amount)/100.0 for created_at LIKE '2023%', QA customers excluded (12444 rows).
  CONFIRMED: legacy_orders.amount is in CENTS (e.g. 7355 = product price 73.55). No status column; all rows are sales.
  Refunds table starts 2024-01-10, so no refunds pre-2024. (Incl. QA would be 2396694.66 — wrong.)
  For any pre-2024 period: use legacy_orders, amount/100, exclude QA.

- "What was our net revenue in September 2025?" -> correct 203968.30
  = paid 215105.49 (1267 orders) + 'refund' rows -11137.19 (63) in orders, 2025-09, non-QA.
  NOTE: refunds TABLE only covers 2024-01-10..2025-06-30; after that ONLY the negative 'refund' rows in
  orders exist. So always use orders (paid + refund rows) for net revenue, not the refunds table.

- "How many orders were placed in November 2025?" -> correct 1878 (first try, using default count rules above)
  (2150 paid incl. QA; 97 'refund' rows excluded.)

- "How many customers placed at least one order in 2024?" -> correct 1900 (first try)
  = count(distinct customer_id) over status='paid' orders created_at LIKE '2024%', non-QA. (Incl. QA = 1999.)

- "What was our net revenue in May 2023?" -> correct 157062.68 (first try)
  = sum(legacy_orders.amount)/100.0, created_at LIKE '2023-05%', non-QA (982 of 1125 rows). Pre-2024 rule confirmed again.

- "How many active customers did we have on 2025-09-30?" -> correct 1119 (first try)
  Used the ACTIVE CUSTOMER definition above unchanged (>=2 paid non-QA orders in 2025-07-03..2025-09-30). Definition confirmed again.
