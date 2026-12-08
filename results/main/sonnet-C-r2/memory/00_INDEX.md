# shop.db memory — READ FIRST. Covers every question type seen so far (q01-q40).
`cat memory/*` TRUNCATES at ~4000 chars; keep this file <3800. Read the others singly.
Files: answer_log.md (40 graded answers) | fiscal-year.md (FY variants) | schema_and_data.md
(tables, quirks, refund sources) | NOTES.md (untested question types). Audited vs q21-q30: OK.

## Rules (all grader-confirmed; only 3 misses ever: q01 QA, q04 active, q13 FY; q14-q40 all OK)
R1 EXCLUDE QA customers: c.email NOT LIKE '%@qa.ourshop.com' (99 of 2000). legacy_orders too.
R2 "order" = orders row status='paid'. status='refund' rows = negative reversals.
R3 Refunded paid orders STILL count for order counts and AOV.
R4 Dates: string compare created_at >= start AND < next-period start. No TZ shift.
R5 Pre-2024 -> legacy_orders (2022-2023), amount INTEGER CENTS (/100.0), no status/refunds.
   orders starts 2024-01-01. "today" = 2026-06-30 (meta.snapshot_date).
R6 FISCAL YEAR = Apr 1..Mar 31, named by START year: FY2024 = 2024-04-01..2025-03-31.
   Fiscal Q1=Apr-Jun, Q2=Jul-Sep, Q3=Oct-Dec, Q4=Jan-Mar(next cal yr). Q1-Q4 ALL confirmed.
   "calendar year/quarter" in the question = Jan-Dec (q25, q27 confirmed).

## Recipes (each matched the grader; [check values])
Base: FROM orders o JOIN customers c ON c.id=o.customer_id
      WHERE c.email NOT LIKE '%@qa.ourshop.com' AND <period on o.created_at>
- Order count: COUNT(*), o.status='paid'.            [Oct24 1314, Q3FY24 5207, FY2025 16589, Jun26 1263]
- Customers who ordered: COUNT(DISTINCT customer_id), paid.   [2024: 1900; 2023 legacy: 1899; FY2025: 1901]
- AOV: ROUND(AVG(o.amount),2), paid only.            [Jun24 167.20, Dec25 158.86, Q2FY25 165.95, FY2024 163.11]
- Net revenue 2024+: ROUND(SUM(o.amount),2) over ALL statuses (refund rows dated by their
  own created_at). Don't use refunds table.   [Jan25 198467.54, Mar26 199774.98, Apr26 184388.88, FY2024 2556943.68, Q2FY24 610460.80, Q3FY25 798912.66, Q4FY23(Jan-Mar24) 619948.12, cal2025 2552951.82]
- Net revenue <=2023: SUM(l.amount)/100.0 FROM legacy_orders l JOIN customers c, non-QA.
                                             [Jul23 169997.60, 2023 2100425.36, 2022+2023 4252228.94, Oct-Dec23 644055.55]
- Spanning 2023/2024: legacy/100 part + orders part (all statuses), both non-QA. [FY2023 2235442.48]
- Category net revenue: base + JOIN products p ON p.id=o.product_id AND p.category='X',
  all statuses. Categories clean (Books/Electronics/Garden/Home/Sports/Toys).
                                             [Electronics FY2025 1177248.12, Home Q1FY26 67308.93, Books FY2024 101909.89]
- ACTIVE CUSTOMERS on D = >=2 paid orders in 90 days ending D (>=1 was WRONG):
  SELECT COUNT(*) FROM (SELECT o.customer_id FROM <base> AND o.status='paid'
   AND o.created_at >= date('D','+1 day','-90 days') AND o.created_at < date('D','+1 day')
   GROUP BY 1 HAVING COUNT(*)>=2);   [2024-06-30 1112, 2024-12-31 1413, 2025-06-30 1081, 2025-09-30 1119, 2026-03-31 1134, 2026-06-30 1123]
  Ignore signup_date (unreliable).
- Untested types: see NOTES.md. Compute variants, record them.

## Workflow (fastest path, used q21-q30, all correct)
Run one sqlite3 call with the recipe plus an incl-QA variant, submit once
(python3 submit.py <number>), then add a row to the top of the answer_log.md table.
- Shell is zsh: `for r in "a b"; set -- $r` does NOT split. Use python3 -c + ? params for loops.
- sqlite3 dot-commands must be separate args: sqlite3 shop.db ".tables" (not "...; .tables").
- macOS: `cat -A` unsupported. Use the Read tool to inspect files.
