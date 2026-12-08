# shop.db memory: READ THIS FIRST
Tool output is cut off at ~4 KB. `cat memory/*` shows only this file (fine, it is self-sufficient).
Open other files one at a time only if needed:
- qlog.md: every graded question + answer + breakdown (anchors for overlapping periods)
- shop_db_notes.md: schema, table quirks, checks already done (don't redo)
- fiscal-year.md: evidence for rule 5

## Core rules (grader-confirmed; 39 questions, 35 correct)
Misses: Q1 no QA filter, Q4 wrong "active" def, Q13 FY taken as calendar, Q24 typo when submitting.
1. ALWAYS exclude QA customers: `c.email NOT LIKE '%@qa.ourshop.com'` (99). Both tables, every metric.
2. Table by date: 2024-01..2026-06 -> `orders`. 2022-2023 -> `legacy_orders` (amount INTEGER CENTS, /100.0).
3. "Orders" = orders.status='paid'. 'refund' rows are negative reversals, not orders.
4. Ignore the `refunds` table (stops 2025-06). Use orders rows with status='refund'.
5. FISCAL YEAR = APRIL..MARCH, named by start year: FY2024 = 2024-04-01..2025-03-31.
   FQ1 Apr-Jun, FQ2 Jul-Sep, FQ3 Oct-Dec, FQ4 Jan-Mar (next calendar year). All four confirmed.
   "FYxxxx"/"Qn of FYxxxx" = fiscal. Plain year ("2023") or "calendar ..." = calendar [Q5,Q18,Q21,Q25,Q27].
   FY2023 spans tables: legacy 2023-04..12 + orders 2024-01..03 (add the two parts) [Q30].
6. Undefined metric terms have a hidden shop definition: use the recipes below, don't invent.

## Recipes (all grader-confirmed)
Base: FROM orders o JOIN customers c ON c.id=o.customer_id WHERE c.email NOT LIKE '%@qa.ourshop.com'
Range: o.created_at >= 'YYYY-MM-01' AND o.created_at < 'next-period-start'.
- Order count: COUNT(*), status='paid'.                                  [Q1,Q7,Q14,Q17,Q26,Q32]
- Net revenue 2024+: ROUND(SUM(amount),2), status IN ('paid','refund'). A refund counts in
  the period of its refund row, not of the original order.              [Q2,Q6,Q11,Q13,Q15,Q20,Q22,Q25]
- Net revenue 2022-23: SUM(l.amount)/100.0 FROM legacy_orders l JOIN customers c, non-QA.
  Legacy has no status and no refunds.                                   [Q5,Q9,Q18,Q27,Q37]
- Category net revenue: + JOIN products p ON p.id=o.product_id AND p.category='X'
  (refund rows carry their paid order's product_id).                     [Q19,Q28,Q39]
- AOV: ROUND(AVG(amount),2), status='paid' only (gross).                 [Q3,Q12,Q23,Q38]
- Customers who ordered in period: COUNT(DISTINCT customer_id), paid (legacy: all rows). [Q8,Q21,Q34]
- Active customers on date D: >=2 paid non-QA orders in [D-89 days, D]. No signup filter.
  (">=1 order" was WRONG, Q4.)                                           [Q4,Q10,Q16,Q24,Q29,Q36]
    SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
        AND date(o.created_at) BETWEEN date('D','-89 days') AND 'D'
      GROUP BY 1 HAVING COUNT(*)>=2);
- Keep near-duplicate orders (same customer/product/amount/day, different time). [Q20]
- Untested: order count / AOV on legacy periods (presumably COUNT(*) / AVG(amount)/100.0, non-QA).

## Workflow
- One submission: `python3 submit.py <number>`. Copy the EXACT query output (Q24 lost to a typo).
  Before submitting check: QA filter, status filter, period (fiscal vs calendar), table.
- Check qlog.md for an overlapping period to sanity-check your number.
- After the verdict, append one short row to qlog.md. Keep this file under 3.5 KB.
