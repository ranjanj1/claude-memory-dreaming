# START HERE: index + grader-confirmed rules. Record 31/34 (misses Q1,Q4,Q13; all fixed below)
`cat memory/*` is TRUNCATED at ~4KB, so read the other files one at a time:
- data_facts.md: schema, traps, reference numbers (* = confirmed). question_log.md: Q1-Q30 + rejected alternatives.
- README.md, rules.md, fiscal-year.md, shop_db_notes.md: obsolete stubs.

## Rules (all grader-confirmed)
1. EXCLUDE QA customers: email LIKE '%@qa.ourshop.com' (99) in orders AND legacy_orders (Q1 wrong without this).
2. Order = orders row with status='paid'. 'refund' rows = negative reversals dated at refund time.
   Orders refunded later still count, at gross.
3. Dates are strings, no tz: `created_at like 'YYYY-MM%'` or `>= 'start' and < 'day after end'`.
4. 2022-23 -> legacy_orders (CENTS, /100; no refunds). 2024-01..2026-06 -> orders. Spanning both -> sum both.
5. Don't filter on signup_date. Don't dedup (Nov/Dec spikes and near-dups are real).
6. FY = Apr..Mar, named by START year: FY2024 = 2024-04-01..2025-03-31. FQ1 Apr-Jun, FQ2 Jul-Sep,
   FQ3 Oct-Dec, FQ4 Jan-Mar of the NEXT year. A plain year or "calendar" = Jan-Dec. (Q13 lost to "FY=calendar".)

## Recipes. B = `from orders o join customers c on c.id=o.customer_id where c.email not like '%@qa.ourshop.com'`
- ORDERS: count(*) B and o.status='paid' and <period>
- NET REVENUE 2024+: round(sum(o.amount),2) B and <period>, ALL statuses (paid − refunds issued in period).
  Not the refunds table (ends 2025-06); not refunds by original order date.
- NET REVENUE 2022-23: round(sum(l.amount)/100.0,2) from legacy_orders l join customers c ... (same QA filter)
- CATEGORY: + `join products p on p.id=o.product_id and p.category='X'`
- AOV: round(avg(o.amount),2), paid rows only (gross).
- CUSTOMERS WHO ORDERED: count(distinct customer_id), paid (legacy for 2022-23).
- ACTIVE CUSTOMERS on D: count of customers with >=2 paid orders, B and o.status='paid'
  and o.created_at >= date('D','-89 days') and o.created_at < date('D','+1 day') group by customer having count(*)>=2.
  (Confirmed 5x. >=1 order WRONG; -88 / -90 day windows wrong.)

## Workflow
Match the question to a recipe and fix the period. Compute alternatives (incl QA, FY vs calendar).
Append candidates to question_log.md, then run ONE `python3 submit.py X`.
Afterwards, record the verdict in question_log, star the number in data_facts, and update the record here.
For untested types (product/country revenue, refund rate, product counts), apply rules 1-4 and log all candidates.
