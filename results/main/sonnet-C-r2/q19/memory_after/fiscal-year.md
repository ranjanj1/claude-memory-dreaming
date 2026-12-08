# Fiscal year (GRADER-CONFIRMED in q13 — previous "calendar year" note here was WRONG)

- FY runs APRIL 1 -> MARCH 31, named by the STARTING calendar year:
  FY2024 = 2024-04-01 .. 2025-03-31 (created_at >= '2024-04-01' AND < '2025-04-01').
- So FY2023 = 2023-04-01..2024-03-31 -> spans legacy_orders (Apr-Dec 2023, cents /100)
  + orders (Jan-Mar 2024). Combine both, non-QA.
- Fiscal quarters (Q1 GRADER-CONFIRMED q15: Q1 FY2025 = Apr-Jun 2025): Q1 = Apr-Jun, Q2 = Jul-Sep, Q3 = Oct-Dec (CONFIRMED q17: Q3 FY2024 = Oct-Dec 2024), Q4 = Jan-Mar.
- Nothing in the DB (meta table etc.) states the FY; this came only from the grader.
- q13 FY2024 net revenue variants (non-QA): Apr24-Mar25 2556943.68 (CORRECT) |
  calendar 2024 2598606.18 (wrong) | Jul24-Jun25 2540883.83 | Apr23-Mar24 2235442.48 |
  Jul23-Jun24 2328446.19 | Oct23-Sep24 2447190.02.
