# START HERE — shop.db analyst memory (core rules + exact SQL)
Tool output is cut off at ~4 KB. Every past session ran `cat memory/*`, which showed only the first ~4 KB,
so this file sorts first and holds everything essential. Other files (read them one at a time if needed):
- graded_log.md: every graded question, correct answer, wrong variants. Check it for an identical question.
- shop_db_notes.md: schema, row counts, data traps, monthly net-revenue reference table.
(fiscal-year.md, metrics.md, README.md are retired stubs; their content is merged here.)

## Core rules (all CONFIRMED by grader, 28 graded questions, 0 contradictions)
1. ALWAYS exclude QA accounts: `c.email NOT LIKE '%@qa.ourshop.com'` (99 customers). Missing it = wrong answer.
2. Real orders = `orders.status='paid'`. 'refund' rows have negative amounts, are dated at refund time, are not orders.
3. Before 2024 use `legacy_orders` (2022-01..2023-12): amount in CENTS (/100.0), no status, no refunds.
4. Never use the `refunds` table (ends 2025-06-30, duplicates refund rows in orders).
5. Fiscal year = Apr..Mar, named by START year: FY2024 = 2024-04-01..2025-03-31. Q1=Apr-Jun, Q2=Jul-Sep,
   Q3=Oct-Dec, Q4=Jan-Mar(next cal. year). Q1-Q4 all confirmed. Calendar year if no "FY" in the question
   (e.g. "2023", "2022 and 2023"). Using calendar year for FY2024 cost a submission.
6. submit.py accepts ONE submission. NEVER call submit in the same tool batch as the query; wait, then copy the number (2026-06-30 lost by submitting a guess). Money to 2 decimals. Don't run exploratory variants you won't use.
7. SQLite: no `WITH ROLLUP`. Use ISO date strings: `created_at >= '2025-04-01' and created_at < '2025-07-01'`.

## Recipes (copy exactly; C = join customers c on c.id=o.customer_id ... and c.email not like '%@qa.ourshop.com')
- Order count [5x incl. FY]: count(*) from orders o C where o.status='paid' and <period>.
- Customers with >=1 order [2x]: count(distinct customer_id), same filters; pre-2024 use legacy_orders (2023=1899 ok).
- Net revenue 2024+ [10x incl. FY, quarter, category]: round(sum(o.amount),2) from orders o C where <period>
  — NO status filter (paid + negative refund rows).
- Net revenue pre-2024 [4x]: sum(l.amount)/100.0 from legacy_orders l join customers c on c.id=l.customer_id, non-QA.
  A period spanning 2023/2024 (e.g. FY2023) = legacy part + orders part (unverified but follows the rules).
- AOV [3x]: round(avg(o.amount),2) over status='paid' non-QA orders. Refunds not subtracted.
- Active customers on D [5x]: non-QA customers with >=2 PAID orders in (D-90d, D]:
  select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
   where o.status='paid' and c.email not like '%@qa.ourshop.com'
   and date(o.created_at)>date('D','-90 days') and date(o.created_at)<='D'
   group by o.customer_id having count(*)>=2);
  (>=1 order gave 1775 vs correct 1413 for 2024-12-31. Unverified: windows before 2024 would need legacy rows.)
- By category [2x]: add `join products p on p.id=o.product_id and p.category='X'`. Refund rows keep the
  original product_id. Categories: Books, Electronics, Garden, Home, Sports, Toys.
- Unverified: pre-2024 order count = count(*) legacy_orders non-QA.

New metric? Look for a hidden business definition first (all 3 misses were hidden rules, not SQL bugs).
After grading, add one row to graded_log.md and bump the [Nx] count here. Keep this file < 3.5 KB.
