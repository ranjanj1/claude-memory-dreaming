# START HERE — shop.db analyst memory (core rules + exact SQL)
Tool output is cut off at ~4 KB, so `cat memory/*` shows only this file. Read the others one at a time:
- graded_log.md: all 40 graded questions with correct answers. If your question is there, reuse its answer/method.
- shop_db_notes.md: schema, row counts, data traps, reference totals (monthly net revenue etc.).
(fiscal-year.md, metrics.md, README.md are empty retired stubs.)

## Core rules (CONFIRMED by grader: 40 graded, 36 right; 0 contradictions)
1. ALWAYS exclude QA accounts: `c.email NOT LIKE '%@qa.ourshop.com'` (99 customers). Missing it = wrong answer.
2. Real orders = `orders.status='paid'`. 'refund' rows have negative amounts, are dated at refund time, are not orders.
3. Before 2024 use `legacy_orders` (2022-01..2023-12): amount in CENTS (/100.0), no status, no refunds.
   `orders` has 0 rows before 2024.
4. Never use the `refunds` table (ends 2025-06-30, duplicates refund rows in orders).
5. Fiscal year = Apr..Mar, named by START year: FY2024 = 2024-04-01..2025-03-31. Q1=Apr-Jun, Q2=Jul-Sep,
   Q3=Oct-Dec, Q4=Jan-Mar of next cal. year (Q1-Q4 all confirmed). No "FY" in question = calendar year.
6. submit.py accepts ONE submission. Run the query, WAIT for its output, then submit by copying that exact
   number in a separate call (q29 lost: submit sent in same batch with a typo'd 1135 instead of 1123).
   Money to 2 decimals; counts as integers.
7. SQLite: no `WITH ROLLUP`. Period filter: `created_at >= '2025-04-01' and created_at < '2025-07-01'`.

## Recipes (copy exactly; C = join customers c on c.id=o.customer_id ... and c.email not like '%@qa.ourshop.com')
- Order count [6x incl. FY]: count(*) from orders o C where o.status='paid' and <period>.
- Customers with >=1 order [3x]: count(distinct customer_id), same filters; pre-2024 use legacy_orders.
- Net revenue 2024+ [15x incl. FY, quarter, category]: round(sum(o.amount),2) from orders o C where <period>
  — NO status filter (paid + negative refund rows).
- Net revenue pre-2024 [6x]: round(sum(l.amount)/100.0,2) from legacy_orders l join customers c on
  c.id=l.customer_id, non-QA. Period spanning 2023/2024 = legacy part + orders part (CONFIRMED, FY2023).
- AOV [4x incl. FY]: round(avg(o.amount),2) over status='paid' non-QA orders. Refunds not subtracted.
- Active customers on D [6x]: non-QA customers with >=2 PAID orders in (D-90d, D]:
  select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
   where o.status='paid' and c.email not like '%@qa.ourshop.com'
   and date(o.created_at)>date('D','-90 days') and date(o.created_at)<='D'
   group by o.customer_id having count(*)>=2);
  (>=1 order is WRONG. Unverified: windows reaching before 2024 would need legacy rows.)
- By category [3x]: add `join products p on p.id=o.product_id and p.category='X'`. Refund rows keep the
  original product_id. Categories: Books, Electronics, Garden, Home, Sports, Toys.
- Unverified: pre-2024 order count = count(*) legacy_orders non-QA.

New metric? Look for a hidden business definition first (3 of 4 misses were hidden rules, 1 a submit slip).
After grading: add a row to graded_log.md table, bump [Nx] and the graded tally here. Keep this file < 3.5 KB.
