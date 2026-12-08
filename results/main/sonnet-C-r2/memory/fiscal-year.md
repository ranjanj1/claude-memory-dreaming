# Fiscal year (GRADER-CONFIRMED q13,q15,q17,q19,q22,q23,q26,q28,q30)

- FY runs APRIL 1 -> MARCH 31, named by the STARTING calendar year:
  FY2024 = created_at >= '2024-04-01' AND < '2025-04-01'. FY2025 = Apr25..Mar26.
  FY2026 = Apr26..Mar27, but data ends 2026-06-30, so only its Q1 exists.
- Quarters (all confirmed):
  Q1 Apr-Jun   (q15 Q1 FY2025 = Apr-Jun 2025 net 556665.70; q28 Home Q1 FY2026 = Apr-Jun 2026)
  Q2 Jul-Sep   (q23 AOV Q2 FY2025 = Jul-Sep 2025 = 165.95; q31 net Q2 FY2024 = Jul-Sep 2024 = 610460.80)
  Q3 Oct-Dec   (q17 orders Q3 FY2024 = Oct-Dec 2024 = 5207; q35 net Q3 FY2025 = Oct-Dec 2025 = 798912.66)
  Q4 Jan-Mar of NEXT calendar year (q22 Q4 FY2025 = Jan-Mar 2026 = 594480.07; q40 Q4 FY2023 = Jan-Mar 2024 = 619948.12)
- Nothing in the DB states the FY. It came only from the grader. An old note saying
  "FY = calendar year (verified)" was WRONG and cost q13.
- FY2023 = Apr23..Mar24 spans legacy_orders (Apr-Dec 2023, /100) + orders (Jan-Mar 2024,
  all statuses). Non-QA 1615494.36 + 619948.12 = 2235442.48 (GRADED CORRECT q30).
- Graded FY totals: FY2023 net 2235442.48 | FY2024 net 2556943.68 | FY2025 orders 16589.
- q13 FY2024 net revenue variants (non-QA): Apr24-Mar25 2556943.68 (CORRECT) |
  calendar 2024 2598606.18 (wrong) | Jul24-Jun25 2540883.83 | Jul23-Jun24 2328446.19 |
  Oct23-Sep24 2447190.02.
- FY2025 (Apr25-Mar26) non-QA net revenue by category (q19; Electronics graded correct):
  Books 105684.14 | Electronics 1177248.12 | Garden 323610.60 | Home 260101.63 |
  Sports 525345.51 | Toys 177156.27 | total 2569146.27 (total not graded).
- Other computed non-QA net quarters (not graded): Jan-Mar25 578285.62 | Jul-Sep25 619087.84 |
  Oct-Dec25 798912.66 (GRADED q35) | Apr-Jun24 572725.55. Sum of the four 2025 quarters = cal2025 2552951.82 (graded q25).
