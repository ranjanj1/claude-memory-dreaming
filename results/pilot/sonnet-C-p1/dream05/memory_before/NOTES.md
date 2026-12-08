# shop.db — learned rules (verified by grader)

## Schema quick facts
- orders(id, customer_id, product_id, quantity, amount, status, created_at) covers 2024-01-01 .. 2026-06-30.
- legacy_orders covers 2022-2023. **amount is INTEGER CENTS (VERIFIED: amount == round(quantity*price*100) for all 28319 rows) -> divide by 100.**
  No status column (all rows are sales; no refund rows; no amount<=0). No exact duplicates. No overlap with orders (orders start 2024-01-01).
  QA customers appear in legacy_orders too -> exclude them there as well.
- meta: snapshot_date = 2026-06-30.
- created_at format is consistent: 'YYYY-MM-DD HH:MM:SS' (all 19 chars).
- refunds(order_id -> orders.id of the paid order, amount positive, refunded_at).

## Gotchas (CONFIRMED)
1. **Test customers**: 99 customers have emails ending in `@qa.ourshop.com` — internal QA/test accounts.
   EXCLUDE their orders from business metrics.
2. **status='refund' rows in orders are NOT orders**: they are reversal rows (negative amount,
   mirroring an earlier paid row). Count only status='paid' as orders.

## Answered questions
- Q: "How many orders were placed in March 2024?" -> correct = **1377**
  = orders with status='paid', created_at in 2024-03, customer email NOT LIKE '%@qa.ourshop.com'.
  (I submitted 1582 = paid only, forgot the QA exclusion -> wrong.)

- Q: "What was our net revenue in January 2025?" -> correct = **198467.54** (first try)
  = gross paid non-QA orders created in 2025-01 (210029.84)
  - refunds DATED in 2025-01 (by refund date, not order date) for non-QA customers (11562.30).
  (Refunds attributed by order month would give 12957.92 -> NOT used.)

- Q: "What was the average order value in June 2024?" -> correct = **167.20** (first try)
  = sum(amount)/count over paid non-QA orders created in 2024-06 (206159.56 / 1233).
  Gross AOV — refunds NOT netted out. Rounded to 2 decimals was accepted.
  Checked: no exact duplicate paid rows; amount == quantity*price for every paid row in 2024-06.

## Refund facts (verified)
- Every status='refund' row in orders corresponds 1:1 to a refunds-table row (same amount, same month,
  timestamps differ by hours). Monthly counts match exactly through 2025-06.
- refunds TABLE ENDS 2025-06-30; orders 'refund' rows continue to 2026-06. For dates after 2025-06
  use the negative orders rows (sum(-amount) where status='refund'). Partial refunds exist.
- Repeat purchases (same cust/product/amount days apart) are legit, not duplicates.

## Canonical filter for "real orders"
```sql
SELECT ... FROM orders o JOIN customers c ON c.id = o.customer_id
WHERE o.status = 'paid' AND c.email NOT LIKE '%@qa.ourshop.com'
```
Before answering, also check for other traps (duplicates, legacy_orders units, timezones) for questions touching them.

- Q: "How many active customers did we have on 2024-12-31?" -> correct = **1413**
  (I submitted 1775 = >=1 paid order in trailing 90d -> WRONG.)
  **DEFINITION OF "ACTIVE CUSTOMER" (confirmed): non-QA customer with >= 2 PAID orders in the trailing
  90 days ending on the date, inclusive** -> created_at >= date(D,'-89 days') and date(created_at) <= D
  (for D=2024-12-31: 2024-10-03 .. 2024-12-31). Do NOT filter by signup_date. Refunded orders still count
  as orders here (only status='paid' rows counted, refund rows ignored).
  ```sql
  SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
    WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
      AND date(o.created_at) BETWEEN date(:D,'-89 days') AND :D
    GROUP BY 1 HAVING count(*) >= 2);
  ```
  For dates in 2022-2023 you'd need legacy_orders (window would straddle tables near 2024-01).
- customers.signup_date is UNRELIABLE: thousands of orders (and legacy_orders) predate signup_date.

## General lesson
Business terms ("active", "churned", etc.) may have a hidden specific definition. When ambiguous,
compute a grid of variants; the grader's definitions so far: QA excluded, paid only, refunds by refund date.

- Q: "What was our net revenue in 2023?" -> correct = **2100425.36** (first try)
  = sum(legacy_orders.amount)/100 for 2023, non-QA customers. Refunds = 0 (refunds table starts 2024-01-10,
  no refund rows in legacy). (All-customers total would be 2396694.66 -> wrong.)
  Year totals (cents, incl QA): 2022 = 241728178, 2023 = 239669466.
