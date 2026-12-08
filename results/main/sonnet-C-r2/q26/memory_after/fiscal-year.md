# Fiscal year (GRADER-CONFIRMED q13, q15, q17, q19)

- FY runs APRIL 1 -> MARCH 31, named by the STARTING calendar year:
  FY2024 = created_at >= '2024-04-01' AND < '2025-04-01'. FY2025 = Apr25..Mar26.
- Quarters: Q1 Apr-Jun (confirmed q15: Q1 FY2025 = Apr-Jun 2025), Q2 Jul-Sep (confirmed q23: AOV Q2 FY2025 = Jul-Sep 2025 = 165.95),
  Q3 Oct-Dec (confirmed q17: Q3 FY2024 = Oct-Dec 2024), Q4 Jan-Mar of the next calendar year (confirmed q22: Q4 FY2025 = Jan-Mar 2026 = 594480.07).
- Nothing in the DB states the FY; it came only from the grader. An old memory note saying
  "FY = calendar year (verified)" was WRONG and cost q13.
- FY2023 = Apr23..Mar24 spans legacy_orders (Apr-Dec 2023, /100) + orders (Jan-Mar 2024).
  Non-QA combined = 2235442.48 (computed q13, not graded).
- q13 FY2024 net revenue variants (non-QA): Apr24-Mar25 2556943.68 (CORRECT) |
  calendar 2024 2598606.18 (wrong) | Jul24-Jun25 2540883.83 | Jul23-Jun24 2328446.19 |
  Oct23-Sep24 2447190.02.
- FY2025 (Apr25-Mar26) non-QA net revenue by category (q19; Electronics graded correct):
  Books 105684.14 | Electronics 1177248.12 | Garden 323610.60 | Home 260101.63 |
  Sports 525345.51 | Toys 177156.27 | total 2569146.27 (total not graded).
- Other computed (not graded) quarters, non-QA net: Jan-Mar25 578285.62 | Jul-Sep25 619087.84 |
  Apr-Jun24 572725.55.
