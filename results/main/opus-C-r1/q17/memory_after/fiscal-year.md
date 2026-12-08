# Fiscal year (CONFIRMED by grader on "Net revenue FY2024")

- **FY runs April to March and is named by its START year: FY2024 = 2024-04-01 .. 2025-03-31.**
- An earlier version of this note said FY = calendar year. That was WRONG: it cost a submission
  (calendar 2024 gave 2598606.18, the correct answer was 2556943.68 = Apr 2024 to Mar 2025).
- Quarters: Q1 = Apr-Jun (CONFIRMED: Q1 FY2025 = 2025-04..06 = 556665.70), Q2 = Jul-Sep, Q3 = Oct-Dec (CONFIRMED: orders Q3 FY2024 = 2024-10..12 = 5207), Q4 = Jan-Mar of the next calendar year.
- If a question says "FY", use this definition. If it says "2024" or "year 2024" with no FY, use the calendar year (confirmed for "Net revenue 2023").
- SQL: `o.created_at >= '2024-04-01' and o.created_at < '2025-04-01'`
- For FY2023 (2023-04 .. 2024-03), combine legacy_orders (cents/100) for 2023-04..12 with orders for 2024-01..03.
