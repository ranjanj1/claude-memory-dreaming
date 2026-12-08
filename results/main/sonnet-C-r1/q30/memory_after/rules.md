# Grader conventions + SQL recipes (every item CONFIRMED by a grader verdict; Q# = question_log.md)

## Universal rules
1. EXCLUDE QA TEST ACCOUNTS everywhere (orders AND legacy_orders): customers.email LIKE '%@qa.ourshop.com'
   (99 customers). Q1 was WRONG without it (1582 vs 1377). Applied in every correct answer since.
     ... join customers c on c.id = o.customer_id where c.email not like '%@qa.ourshop.com'
2. An "order" = orders row with status='paid'. status='refund' rows are negative reversal entries, not orders.
3. Orders later refunded STILL count as orders, at full gross amount (Q1, Q3, Q4).
4. Month filter: plain string match `created_at like 'YYYY-MM%'` (no timezone shift). Ranges:
   `created_at >= 'YYYY-MM-DD' and created_at < 'next-day'`.
5. Don't filter on customers.signup_date (many orders predate it). Q4.
6. Nov/Dec spike (~1900-1980 vs ~1300 paid orders/month) is genuine seasonality — no dedup. Q7, Q12.
7. Table by period: 2022-01..2023-12 -> legacy_orders (amount in CENTS, /100). 2024-01..2026-06 -> orders.
   A period spanning both: legacy/100 + orders recipe, summed.

## Periods
- FISCAL YEAR = April..March, named by START year: FY2024 = 2024-04-01..2025-03-31 (Q13; Q19 for FY2025).
  Fiscal Q1=Apr-Jun (Q15), Q2=Jul-Sep (Q23), Q3=Oct-Dec (Q17), Q4=Jan-Mar of the FOLLOWING calendar year (Q22: Q4 FY2025 = 2026-01..03). Q1 FY2026 = 2026-04..06 (Q28).
  FY2023 = 2023-04..2024-03 spans legacy + orders — sum both (Q30 CONFIRMED: 2235442.48).
- Plain years WITHOUT 'FY'/'fiscal' ("net revenue 2023", "across 2022 and 2023", "calendar year 2025") = CALENDAR years (Q5, Q8, Q18, Q25).
- TRAP (cost Q13): an old note said "FY = calendar year, verified" — it was FALSE. Calendar 2024 = 2598606.18 was wrong.

## Recipes (M = 'YYYY-MM' or 'YYYY'; swap the LIKE for a >=/< range for FY/quarters)
- ORDER COUNT (Q1, Q7, Q14, Q17, Q26 FY2025=16589):
    select count(*) from orders o join customers c on c.id=o.customer_id
    where c.email not like '%@qa.ourshop.com' and o.status='paid' and o.created_at like 'M%';
- NET REVENUE, 2024+ (Q2, Q6, Q11, Q13, Q15, Q20): sum of ALL statuses (paid + negative refund rows)
    select round(sum(o.amount),2) from orders o join customers c on c.id=o.customer_id
    where c.email not like '%@qa.ourshop.com' and o.created_at like 'M%';
  = paid gross − refunds ISSUED in the period (by refund date, NOT original order date — Q2).
  Use orders' 'refund' rows, NOT the refunds table (refunds table stops 2025-06-30).
- NET REVENUE, 2022-2023 (Q5, Q9, Q18, Q27 Oct-Dec 2023=644055.55): legacy_orders, CENTS, no refunds exist.
    select round(sum(l.amount)/100.0,2) from legacy_orders l join customers c on c.id=l.customer_id
    where c.email not like '%@qa.ourshop.com' and l.created_at like 'M%';
- CATEGORY NET REVENUE (Q19, Q28 Home Q1 FY2026=67308.93): NET REVENUE recipe + `join products p on p.id=o.product_id and p.category='X'`.
  Refund rows keep the original product_id, so refunds land in the right category.
- AVERAGE ORDER VALUE (Q3, Q12, Q23): round(avg(amount),2) over paid, non-QA rows; gross (refunds NOT subtracted).
- DISTINCT CUSTOMERS WHO ORDERED in period (Q8, Q21): count(distinct customer_id), paid, non-QA.
  2022-2023 -> legacy_orders (Q21: 2023 = 1899). Spanning periods: union customer_ids from both tables.
- ACTIVE CUSTOMERS on date D (Q4 reverse-engineered, re-confirmed Q10, Q16, Q24, Q29):
  non-QA customer with >= 2 PAID orders in the 90 days ending D inclusive (D-89 00:00 .. D 23:59:59).
    select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
      where c.email not like '%@qa.ourshop.com' and o.status='paid'
        and o.created_at >= date('D','-89 days') and o.created_at < date('D','+1 day')
      group by 1 having count(*)>=2);
  (>=1 order in 90d was WRONG in Q4.)

## Untested question types — think before answering
Revenue by product/country, refund rate/refund totals, customer counts not tied to orders, product counts.
Apply universal rules 1-3, compute all plausible candidates, log them before the single submission.
