# shop.db notes (learned across sessions) — READ FIRST

## Grader's conventions (confirmed by grader feedback)
1. EXCLUDE TEST ACCOUNTS: customers with email ending '@qa.ourshop.com' (99 customers, 5,818 orders)
   are internal QA accounts. Always filter them out:
     join customers c on c.id=o.customer_id where c.email not like '%@qa.ourshop.com'
2. Order count = rows with status='paid' only ('refund' rows are reversal entries, not orders).
3. Orders later refunded (in refunds table) STILL COUNT as placed orders.
   -> Q1 confirmed: paid + non-QA + March 2024 = 1377 (correct). Without QA filter = 1582 (wrong).

## Schema / data facts
- meta: snapshot_date = 2026-06-30
- orders (49,036 rows): 2024-01-01 .. 2026-06-30. created_at = 'YYYY-MM-DD HH:MM:SS' (all len 19, no tz;
  plain string month match was correct, no timezone shift needed).
  - status: 'paid' (46,366) and 'refund' (2,670).
  - 'refund' rows: negative-amount reversal entries, usually id = original order id + 1,
    same customer/product, amount = -original.
- refunds (1,576): order_id -> orders.id (always a 'paid' row), positive amount, refunded_at.
- legacy_orders (28,319): 2022-01-01 .. 2023-12-31, no status col, amount is INTEGER (likely cents:
  e.g. 7355 = $73.55). No date overlap with orders. Include only if question spans 2022-2023
  (untested — if used, probably also apply QA filter and divide amount by 100).
- customers 2000 (signup_date 2021-06-02..2025-07-09; many orders predate signup_date — don't filter on it).
  products 60. No orphan ids. Email domains: gmail/outlook/proton/icloud/yahoo + qa.ourshop.com (test).
- orders.amount == products.price * quantity for paid rows (checked Mar 2024).
- Only 2 near-duplicate paid pairs (Jul 2024, Apr 2026) — look genuine, not deduped.

## Lesson
Before answering, hunt for "dirty data" traps: test accounts, reversal rows, legacy tables, unit
differences (cents vs dollars), duplicates. Grader expects them handled.

## Question log
1. "How many orders were placed in March 2024?" -> submitted 1582 (WRONG); correct 1377
   (paid, non-QA customers, refunded orders kept).

## Refund facts (learned in Q2)
- 'refund' rows in orders are dated at REFUND time (created_at == refunds.refunded_at month), amount = -refund amount.
  Per month they mirror the refunds table exactly (count & sum) through 2025-06. refunds table ends 2025-06-30,
  but 'refund' rows continue to 2026-06 -> for months after 2025-06 use orders 'refund' rows, not refunds table.
- 483 of 1576 refunds are PARTIAL (refund amount != order amount) -> use refund amounts, not order amounts.
- Net revenue (my interpretation): sum(orders.amount) over ALL statuses (paid + negative refund rows),
  non-QA, by created_at month = paid gross - refunds issued that month.

2. "What was our net revenue in January 2025?" -> paid non-QA 210029.84 - refunds issued Jan 2025 11562.30
   = 198467.54 submitted. (Alt: refunds by original order date -> 197071.92.) RESULT: CORRECT (grader confirmed refunds-by-refund-date convention + QA filter).

3. "What was the average order value in June 2024?" -> avg(amount) over paid, non-QA orders created
   2024-06 = 206159.56 / 1233 = 167.20. RESULT: CORRECT. (Gross amounts; refunds NOT subtracted.
   Alts not used: incl. QA 165.12; net-of-refund-rows / paid count 161.68.)
   => AOV convention: paid rows only, QA excluded, gross order amount, refunded orders kept.
