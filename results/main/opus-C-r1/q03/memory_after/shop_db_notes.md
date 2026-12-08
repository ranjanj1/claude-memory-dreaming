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
