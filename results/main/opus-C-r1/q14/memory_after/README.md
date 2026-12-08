# START HERE — memory index (shop.db analyst)

Tool output gets cut off at about 4 KB. Past sessions ran `cat memory/*` and lost the end of the notes.
Read the files ONE AT A TIME, in this order:

1. README.md (this file): the core rules
2. metrics.md: definition and exact SQL for each metric the grader has checked
3. shop_db_notes.md: schema, table date ranges, and data traps
4. graded_log.md: every graded question with its correct answer and the wrong variants

## Core rules (each confirmed by the grader several times)
1. **Always exclude internal QA customers**: `customers.email LIKE '%@qa.ourshop.com'` (99 customers).
   Every metric checked so far required this. Forgetting it was the cause of the first wrong answer.
2. **Real orders = `orders.status='paid'`**. Rows with `status='refund'` have negative amounts and are not orders.
3. **Before 2024, use `legacy_orders`** (2022-01..2023-12). Its `amount` is in CENTS, so divide by 100.0. It has no status column and no refunds.
4. **Net revenue** = SUM(amount) over ALL `orders` rows (paid + negative refund rows) in the period, non-QA.
   Do NOT use the `refunds` table: it stops at 2025-06-30.
5. **Active customer on date D** = non-QA customer with **>=2** paid orders in (D-90d, D]. One order is not enough.
6. Refunded orders still count as orders (counts and AOV are gross).
7. **Fiscal year = April to March, named by its start year** (FY2024 = 2024-04-01..2025-03-31). See fiscal-year.md. The old note that said 'calendar year' was wrong.
8. submit.py accepts only ONE submission. Give money values to 2 decimal places.

When a question needs a new metric, look in graded_log.md for the closest match. Then add the result to metrics.md and graded_log.md, and keep each file short.
- fiscal-year.md: fiscal year definition (Apr-Mar, CONFIRMED)
