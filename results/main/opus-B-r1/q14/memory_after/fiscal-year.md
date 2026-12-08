# Fiscal year (VERIFIED BY GRADER, Q13)

- FY runs APRIL 1 -> MARCH 31, named by the START year:
  FY2024 = 2024-04-01 .. 2025-03-31 (created_at >= '2024-04-01' AND < '2025-04-01').
- Q13 "Net revenue FY2024?" correct = 2556943.68 = paid non-QA (Apr24-Mar25) + orders status='refund'
  non-QA rows in same window. I submitted calendar-2024 2598606.18 -> WRONG.
- An earlier note here claimed "FY = calendar year, checked against grader" — that was FALSE. Ignore it.
- Fiscal quarters therefore presumably: Q1 = Apr-Jun, Q2 = Jul-Sep, Q3 = Oct-Dec, Q4 = Jan-Mar (not yet graded).
- FY2023 would be 2023-04-01..2024-03-31 -> spans legacy_orders (cents/100) + orders table.
