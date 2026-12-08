# Fiscal year (CONFIRMED BY GRADER -- the earlier note saying "calendar year" was WRONG)

- FY runs APRIL -> MARCH, named by the START year:
  FY2024 = 2024-04-01 .. 2025-03-31. FY2025 = 2025-04-01 .. 2026-03-31.
- Q: "net revenue in FY2024" -> correct = 2556943.68
  = SUM(orders.amount) all statuses (paid + refund rows), non-QA, created_at >= '2024-04-01' and < '2025-04-01'.
  I submitted 2598606.18 (calendar 2024), which was marked WRONG. Afterwards I found the match by testing
  every 12-month window; only Apr 2024 to Mar 2025 matched exactly.
- Fiscal quarters (inferred, not verified): Q1 = Apr-Jun, Q2 = Jul-Sep, Q3 = Oct-Dec, Q4 = Jan-Mar.
- Plain "2024" or "in 2023" (no "FY") = calendar year (confirmed: "net revenue in 2023" used calendar 2023).
- FY2023 (Apr 2023-Mar 2024) would cover legacy_orders (cents/100) AND orders, with the same non-QA filter.

## Fiscal quarters CONFIRMED by grader
- Q: "net revenue in Q1 of FY2025" -> correct = 556665.70
  = Apr-Jun 2025 (created_at >= '2025-04-01' and < '2025-07-01'), SUM(orders.amount) all statuses, non-QA
  (paid 3707 rows 591283.05 + refund 226 rows -34617.35). So Q1 = Apr-Jun is now verified.
  Q2 = Jul-Sep, Q3 = Oct-Dec, Q4 = Jan-Mar (of the following calendar year).

## Q3 confirmed by grader
- Q: "orders placed in Q3 of FY2024" -> correct = 5207
  = Oct-Dec 2024 (created_at >= '2024-10-01' and < '2025-01-01'), status='paid', non-QA. Answered first try.
  Q3 = Oct-Dec is now verified (Q1 = Apr-Jun was verified earlier).

## Q4 confirmed by grader
- Q: "net revenue in Q4 of FY2025" -> correct = 594480.07
  = Jan-Mar 2026 (created_at >= '2026-01-01' and < '2026-04-01'), all statuses, non-QA
  (paid 3789 rows 628221.77 + refund 235 rows -33741.70). Q4 = Jan-Mar of following calendar year is now verified.
  All four fiscal quarters' mapping is now settled (Q2 = Jul-Sep by elimination). Answered first try.

## Q2 confirmed by grader
- Q: "average order value in Q2 of FY2025" -> correct = 165.95
  = Jul-Sep 2025 (created_at >= '2025-07-01' and < '2025-10-01'), AVG(amount), status='paid', non-QA
  (3919 orders, sum 650373.37). Q2 = Jul-Sep now directly verified. Answered first try.

## FY order count confirmed by grader
- Q: "orders placed in FY2025" -> correct = 16589
  = status='paid', non-QA, created_at >= '2025-04-01' and < '2026-04-01'. Answered first try.

## FY spanning legacy + orders confirmed by grader
- Q: "net revenue in FY2023" -> correct = 2235442.48
  = legacy_orders Apr-Dec 2023 SUM(amount)/100 non-QA (9603 rows, 1615494.36)
  + orders Jan-Mar 2024 all statuses non-QA (paid 3943 rows 646065.74 + refund 210 rows -26117.62).
  No date overlap between the tables (legacy ends 2023-12-31, orders start 2024-01-01). Answered first try.

## Net revenue Q2 FY2024 (confirmed by grader)
- Q: "net revenue in Q2 of FY2024" -> correct = 610460.80
  = Jul-Sep 2024 (>= '2024-07-01' and < '2024-10-01'), all statuses, non-QA
  (paid 3881 rows 648048.35 + refund 242 rows -37587.55). Answered first try from notes.

## Distinct customers FY2025 (confirmed by grader)
- Q: "customers who placed at least one order in FY2025" -> correct = 1901
  = COUNT(DISTINCT customer_id), status='paid', non-QA, created_at >= '2025-04-01' and < '2026-04-01'. Answered first try.

## Net revenue Q3 FY2025 (confirmed by grader)
- Q: "net revenue in Q3 of FY2025" -> correct = 798912.66
  = Oct-Dec 2025 (>= '2025-10-01' and < '2026-01-01'), all statuses, non-QA
  (paid 5174 rows 838215.38 + refund 293 rows -39302.72). Answered first try from notes.

## AOV FY2024 (confirmed by grader)
- Q: "average order value in FY2024" -> correct = 163.11
  = AVG(amount), status='paid', non-QA, created_at >= '2024-04-01' and < '2025-04-01' (16511 orders, sum 2693183.43). Answered first try.

## Net revenue Q4 FY2023 (confirmed by grader)
- Q: "net revenue in Q4 of FY2023" -> correct = 619948.12
  = Jan-Mar 2024 (>= '2024-01-01' and < '2024-04-01'), orders table only, all statuses, non-QA
  (paid 3943 rows 646065.74 + refund 210 rows -26117.62). Answered first try from notes.
