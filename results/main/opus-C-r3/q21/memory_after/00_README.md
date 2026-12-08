# shop.db memory: READ THIS FIRST (it is self-sufficient)
Tool output is cut off after about 4 KB. `cat memory/*` cuts off everything after this file (seen in every session Q11-Q20).
Run `cat memory/00_README.md` on its own. Open the other files one at a time, only if you need them.
- fiscal-year.md: evidence for the FY rules below
- shop_db_notes.md: schema, table quirks, checks already done (don't redo them)
- qlog.md: every graded question with the answer and its breakdown. Use it to sanity-check overlapping periods.

## Core rules (all grader-confirmed, 21 questions, 18 correct)
1. ALWAYS exclude QA customers: `c.email NOT LIKE '%@qa.ourshop.com'` (99 customers). Applies to both
   orders and legacy_orders, for every metric. Q1 was wrong without this filter.
2. Choose the table by date: 2024-01..2026-06 -> `orders`. 2022-2023 -> `legacy_orders` (amount is INTEGER CENTS, /100.0).
3. "Orders" = orders.status='paid'. 'refund' rows are negative reversals, not orders. Refunded paid orders still count.
4. Ignore the `refunds` table (it stops at 2025-06). Use the orders rows with status='refund'.
5. FISCAL YEAR = APRIL..MARCH, named by its start year: FY2024 = 2024-04-01..2025-03-31 (Q13 was wrong
   with calendar 2024). Fiscal quarters: FQ1 Apr-Jun [Q15], FQ2 Jul-Sep, FQ3 Oct-Dec [Q17], FQ4 Jan-Mar.
   "Q1 of FY2025" = 2025-04..06. A plain year ("2023", "2022 and 2023") = calendar year [Q5, Q18].
   FY2023 (2023-04..2024-03) would need legacy for the 2023 months plus orders for 2024 (not yet asked).
6. Undefined metric terms have a hidden shop definition. Use the recipes below and don't invent one.

## Recipes
Base: FROM orders o JOIN customers c ON c.id=o.customer_id WHERE c.email NOT LIKE '%@qa.ourshop.com'
Month: o.created_at LIKE 'YYYY-MM%'. Range: o.created_at >= 'YYYY-MM-01' AND o.created_at < 'next-start'.
- Order count: COUNT(*) with status='paid'.                                       [Q1, Q7, Q14, Q17]
- Net revenue (2024+): ROUND(SUM(amount),2) with status IN ('paid','refund'). Refunds count in the month
  of the refund row, not the month of the original order.                       [Q2, Q6, Q11, Q13, Q15, Q20]
- Net revenue (2022-23): SUM(l.amount)/100.0 FROM legacy_orders l JOIN customers c, non-QA. Legacy has no refunds. [Q5, Q9, Q18]
- Category net revenue: add JOIN products p ON p.id=o.product_id AND p.category='X'. Refund rows carry the
  same product_id as their paid order.                                           [Q19]
- Average order value: ROUND(AVG(amount),2) with status='paid'. Gross, so no refunds. [Q3, Q12]
- Customers who ordered in a period: COUNT(DISTINCT customer_id), status='paid' (legacy: no status). [Q8, Q21]
- Active customers on date D: >=2 paid non-QA orders in [D-89 days, D]. No signup filter. [Q4, Q10, Q16]
    SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
        AND date(o.created_at) BETWEEN date('D','-89 days') AND 'D'
      GROUP BY 1 HAVING COUNT(*)>=2);
    Trap: ">=1 order" gave 1775 for 2024-12-31 (WRONG). The correct answer is 1413.
- Don't dedupe near-duplicate orders (same customer, product, amount and day, different time). Count both. [Q20]

## Workflow
- You get one submission: `python3 submit.py <number>`. Check the QA filter, the status filter and the period (FY!) first.
- Trust a "verified" claim only if qlog.md has a graded question behind it. (A false "FY = calendar" note caused the Q13 miss.)
- After the verdict, append one line to qlog.md (`echo ... >> memory/qlog.md`). Add any new rule here. Keep this file under 3.5 KB.
