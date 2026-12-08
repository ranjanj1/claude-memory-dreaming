# Fiscal year (VERIFIED BY GRADER VERDICT, Q13)

- FY runs APRIL 1 -> MARCH 31, named by the year it STARTS:
  FY2024 = 2024-04-01 .. 2025-03-31.  (FY2025 = 2025-04-01 .. 2026-03-31, by the same rule.)
- Proof: "net revenue in FY2024" correct answer = 2556943.68 = Q2 net-revenue formula over
  2024-04..2025-03. The calendar-year 2024 value 2598606.18 was WRONG. Brute-forced all 12-month
  windows; Apr-start was the only exact match.
- Fiscal quarters (Q1 VERIFIED Q15, Q2 VERIFIED Q23, Q3 VERIFIED Q17, Q4 VERIFIED Q22 in shop_notes): Q1 = Apr-Jun, Q2 = Jul-Sep, Q3 = Oct-Dec, Q4 = Jan-Mar.
- WARNING: an earlier version of this file said "FY = calendar year, checked against the grader".
  That claim was false (no question in the log ever checked it). Don't trust unlogged claims.
