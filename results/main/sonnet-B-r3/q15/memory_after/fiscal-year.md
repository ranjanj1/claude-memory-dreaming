# Fiscal year (GRADER-CONFIRMED — previous note here was WRONG)

- Fiscal year runs APRIL 1 -> MARCH 31, named by the START year.
  FY2024 = 2024-04-01 .. 2025-03-31 (created_at >= '2024-04-01' AND < '2025-04-01').
  FY2025 = 2025-04-01 .. 2026-03-31, etc.
- Confirmed: "net revenue in FY2024" correct = 2556943.68 (rule 4 net: paid + negative refund rows, non-QA,
  over Apr 2024 - Mar 2025). I submitted 2598606.18 (calendar 2024) -> WRONG.
- An earlier version of this file claimed "FY = calendar year, checked against the grader" — that was false
  (no question log entry ever backed it). Don't trust unlogged claims; check the question log in shop_db_notes.md.
- Fiscal quarters: Q1 = Apr-Jun, Q2 = Jul-Sep, Q3 = Oct-Dec, Q4 = Jan-Mar. GRADER-CONFIRMED:
  'net revenue Q1 FY2025' = 556665.70 (rule 4 over 2025-04-01..2025-06-30).
- "Calendar year 2024" / "in 2024" questions still use Jan-Dec (e.g. customers in 2024 = 1900 confirmed).
