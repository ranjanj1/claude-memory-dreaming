# shop.db memory: READ THIS FIRST
Tool output gets cut off after about 4 KB. Earlier sessions that ran `cat memory/*` lost the end of the file.
Read each file on its own if you need more than this one.

Files:
- 00_README.md  (this file) core rules and recipes. Usually enough to answer.
- shop_db_notes.md  schema, table quirks, and checks already done (no need to redo them)
- qlog.md        every past question, its answer, and the grader verdict (use it to sanity-check)

## Core rules (all confirmed by the grader)
1. ALWAYS exclude QA test customers: `c.email NOT LIKE '%@qa.ourshop.com'` (99 customers).
   Applies to orders, revenue, customer counts and active customers, in both orders and legacy_orders.
   (Q1 was wrong because this filter was missing.)
2. Pick the table by date: 2024-01..2026-06 -> `orders`. 2022-2023 -> `legacy_orders` (amount is INTEGER CENTS, /100).
3. "Orders" = orders.status='paid'. 'refund' rows are negative reversal entries, not orders.
   Paid orders that were later refunded still count.
4. Ignore the `refunds` table. It stops at 2025-06. Use orders.status='refund' rows instead.
5. FY is NOT the calendar year: FYxxxx = Apr xxxx .. Mar xxxx+1 (Q13). See fiscal-year.md.
6. Undefined metric terms have a hidden shop definition. Look here first and don't assume.

## Recipes (date filter: created_at LIKE 'YYYY-MM%')
Base: FROM orders o JOIN customers c ON c.id=o.customer_id WHERE c.email NOT LIKE '%@qa.ourshop.com'
- Order count: COUNT(*) with status='paid'.                                     [Q1, Q7, Q14]
- Net revenue (2024+): SUM(amount) with status IN ('paid','refund'), so refunds land in the
  month the refund row is dated, not the original order's month.                 [Q2, Q6]
- Net revenue (2022-23): SUM(l.amount)/100.0 over legacy_orders l joined to customers, non-QA.
  Legacy has no refunds or status.                                                [Q5, Q9]
- Category revenue: add JOIN products p ON p.id=o.product_id AND p.category='X' to the net recipe. Refund rows have product_id. [Q19]
- Average order value: AVG(amount) with status='paid'. Gross, so refunds are not subtracted. Round to 2dp. [Q3, Q12]
- Customers who ordered in a period: COUNT(DISTINCT customer_id) with status='paid'.  [Q8]
- Active customers on date D: >=2 paid non-QA orders dated in [D-89 days, D]. No signup filter. [Q4, Q10]
    SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
        AND date(o.created_at) BETWEEN date('D','-89 days') AND 'D'
      GROUP BY 1 HAVING COUNT(*)>=2);
    Trap: ">=1 order in 90 days" gives 1775 for 2024-12-31. That is wrong; the correct answer is 1413.

## Workflow
- Submit once only: `python3 submit.py <number>`. Check the filters before submitting. Only trust a memory 'verified' claim if qlog has a matching graded question.
- After the verdict, add one line to qlog.md. Put any new rule or recipe here, and keep this file under about 3.5 KB.
- fiscal-year.md: FISCAL YEAR = APR-MAR (FY2024 = 2024-04..2025-03), Q13. Fiscal Q1 = Apr-Jun, Q15.
