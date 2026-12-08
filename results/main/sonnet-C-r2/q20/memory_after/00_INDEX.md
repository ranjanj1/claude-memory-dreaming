# shop.db memory — READ THIS FILE FIRST (kept short on purpose)
WARNING: `cat memory/*` output gets TRUNCATED after ~4000 chars. Read each file by itself.
Files: 00_INDEX.md (rules + queries, enough for most questions) | schema_and_data.md (tables,
refund sources, data quirks) | answer_log.md (20 graded answers to sanity-check against).

## Default rules (all grader-confirmed, apply to EVERY question)
R1 EXCLUDE QA test customers: c.email LIKE '%@qa.ourshop.com' (99 customers, normal-looking
   names; only the email domain gives them away). Applies to legacy_orders too. Every missed
   question so far was a missed trap like this.
R2 An "order" = orders row with status='paid'. status='refund' rows are negative reversals.
R3 Refunded paid orders STILL count as orders (don't subtract refunds for counts or AOV).
R4 Dates: string compare, created_at >= 'YYYY-MM-01' AND < next period start. No TZ shift.
R6 FISCAL YEAR = Apr 1 - Mar 31, named by start year (FY2024 = Apr24-Mar25). See fiscal-year.md.
R5 Pre-2024 -> legacy_orders (2022-2023), amount in CENTS (/100), no status, no refunds.
   orders table starts 2024-01-01. Snapshot "today" = 2026-06-30 (meta table).

## Metric recipes (each matched the grader)
Base: FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE c.email NOT LIKE '%@qa.ourshop.com' AND <period on o.created_at>
- Order count:      COUNT(*) with o.status='paid'.                   [Mar24 1377, Nov25 1878, Oct24 1314, Q3FY24 5207]
- Customers who ordered: COUNT(DISTINCT o.customer_id), status='paid'.  [2024: 1900]
- Net revenue (2024+): SUM(o.amount) over ALL statuses (paid + negative refund rows,
  refunds dated by refund row created_at in period). Don't use refunds table.
                                                       [Jan25 198467.54, Sep25 203968.30, Feb26 188065.99, Apr26 184388.88]
- Net revenue (<=2023): SUM(l.amount)/100.0 FROM legacy_orders l JOIN customers c ...
  non-QA; net = gross.     [2023 2100425.36, May23 157062.68, 2022+2023 4252228.94, 2022 2151803.58]
- Average order value: ROUND(AVG(o.amount),2), status='paid', no refund adjust. [Jun24 167.20, Dec25 158.86]
- ACTIVE CUSTOMERS on date D (TRAP: needs >=2 orders, not >=1):
    SELECT COUNT(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.status='paid'
        AND o.created_at >= date('D','+1 day','-90 days') AND o.created_at < date('D','+1 day')
      GROUP BY 1 HAVING COUNT(*) >= 2);                [2024-12-31 1413, 2025-09-30 1119, 2026-03-31 1134]
  Don't filter on signup_date (unreliable).
- FY net revenue: same recipe over FY range.            [FY2024 2556943.68]
- Fiscal quarter: Q1=Apr-Jun of FY start year, Q2=Jul-Sep, Q3=Oct-Dec, Q4=Jan-Mar next yr. [Q1 FY2025 556665.70; Q3 FY2024 orders 5207 = Oct-Dec 2024]
- CATEGORY net revenue: base recipe + JOIN products p ON p.id=o.product_id AND p.category='X',
  all statuses (refund rows carry the same product_id as the paid order). Categories are clean:
  Books/Electronics/Garden/Home/Sports/Toys, 10 products each. [Electronics FY2025 1177248.12]
- Untested so far: periods spanning 2023/2024 (would = legacy part /100 + orders part),
  refund-count/refund-rate questions, per-product/country breakdowns.

## Workflow tips
- One submission only (python3 submit.py <number>). Compute, sanity-check vs answer_log, submit.
- For a new metric type: compute the plausible variants first (QA in/out, thresholds,
  windows) and note them; after the verdict, record the winning query here.
- fiscal-year.md: FY = APRIL-MARCH, FY2024 = 2024-04-01..2025-03-31 (grader-confirmed q13).
  An older note claiming FY = calendar year was WRONG. Don't trust 'verified' claims that
  have no matching row in answer_log.md.
