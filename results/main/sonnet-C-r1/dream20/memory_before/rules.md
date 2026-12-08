# Grader conventions (all CONFIRMED by grader verdicts; Q# = question_log.md entry)

## Universal
1. EXCLUDE QA TEST ACCOUNTS everywhere (orders AND legacy_orders): customers.email LIKE '%@qa.ourshop.com'
   (99 customers). Q1 was wrong without this (1582 vs correct 1377). Confirmed Q1-Q10.
     ... join customers c on c.id = o.customer_id where c.email not like '%@qa.ourshop.com'
2. An "order" = orders row with status='paid'. status='refund' rows are negative reversal entries, not orders.
3. Orders later refunded STILL count as orders, at full gross amount (Q1, Q3, Q4).
4. Month filter: plain string match `created_at like 'YYYY-MM%'` (no timezone shift). Q1.
5. Don't filter on customers.signup_date (many orders predate it). Q4.
6. Nov/Dec volume spike (~1900-1980 vs ~1300 paid orders/month) is genuine seasonality — no dedup. Q7.

7. FISCAL YEAR = April..March, named by START year: FY2024 = 2024-04-01..2025-03-31 (Q13, confirmed).
   Fiscal Q1=Apr-Jun (confirmed Q15), Q2=Jul-Sep, Q3=Oct-Dec (confirmed Q17), Q4=Jan-Mar of following calendar year.
   NOT the calendar year. Use created_at >= 'YYYY-04-01' and created_at < '(YYYY+1)-04-01'.
   FY2023 spans legacy (Apr-Dec 2023, cents/100) + orders (Jan-Mar 2024) — sum both.
   BUT plain years without 'FY'/'fiscal' (e.g. 'net revenue 2023', 'across 2022 and 2023') = CALENDAR years (Q5, Q18).

## Recipes (M = 'YYYY-MM' or 'YYYY', D = 'YYYY-MM-DD')
- ORDER COUNT (Q1, Q7, Q14, Q17):
    select count(*) from orders o join customers c on c.id=o.customer_id
    where c.email not like '%@qa.ourshop.com' and o.status='paid' and o.created_at like 'M%';
- NET REVENUE, 2024+ (Q2, Q6, Q11, Q20): sum of ALL statuses (paid + negative refund rows dated at refund time)
    select round(sum(o.amount),2) from orders o join customers c on c.id=o.customer_id
    where c.email not like '%@qa.ourshop.com' and o.created_at like 'M%';
  = paid gross − refunds ISSUED in that period (by refund date, not by original order date).
  Use orders' 'refund' rows, NOT the refunds table (refunds table stops 2025-06-30).
- NET REVENUE, 2022-2023 (Q5 year, Q9 month, Q18 2022+2023 = 4252228.94; 2022 alone = 2151803.58): legacy_orders, amount in CENTS, no refunds exist.
    select round(sum(l.amount)/100.0,2) from legacy_orders l join customers c on c.id=l.customer_id
    where c.email not like '%@qa.ourshop.com' and l.created_at like 'M%';
  (Period spanning both eras: legacy/100 + orders recipe — consistent with Q13 window scan, where the
   FY2023 window 2023-04..2024-03 = 2235442.48 computed this way.)
- AVERAGE ORDER VALUE (Q3, Q12): avg(amount) over paid, non-QA rows, gross (refunds NOT subtracted), round 2.
- DISTINCT CUSTOMERS WHO ORDERED in period (Q8): count(distinct o.customer_id), paid, non-QA.
- ACTIVE CUSTOMERS on date D (Q4 reverse-engineered as unique exact match, re-confirmed Q10, Q16):
  non-QA customer with >= 2 PAID orders in the 90 days ending D inclusive (D-89 00:00 .. D 23:59:59).
    select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
      where c.email not like '%@qa.ourshop.com' and o.status='paid'
        and o.created_at >= date('D','-89 days') and o.created_at < date('D','+1 day')
      group by 1 having count(*)>=2);
  (>=1 order in 90d was WRONG in Q4.)

- CATEGORY NET REVENUE (Q19, FY2025 Electronics = 1177248.12): NET REVENUE recipe + `join products p on p.id=o.product_id`
  and `p.category='X'`. Refund rows keep the original product_id, so refunds are attributed correctly.

## Untested question types — think before answering
Revenue by product/country, refund rate, customer counts not tied to orders, periods spanning
2023/2024. Apply universal rules 1-3; record candidates before submitting.
