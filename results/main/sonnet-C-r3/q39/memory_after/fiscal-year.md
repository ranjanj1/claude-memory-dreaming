# Periods: fiscal year, quarters, calendar years (single source of truth)
CONFIRMED by grader:
- FY<N> = '<N>-04-01' .. '<N+1>-04-01' exclusive (April->March, named by the year it STARTS).
  Q13: FY2024 net = 2556943.68. Calendar 2024 (2598606.18) was WRONG. An older note here claiming "FY = calendar,
  verified" was false and caused that miss.
- Quick table: FY2023=2023-04-01..2024-04-01 (mixed legacy+orders), FY2024=2024-04..2025-04, FY2025=2025-04..2026-04,
  FY2026=2026-04.. (data ends 2026-06-30).
- Fiscal quarters: Q1=Apr-Jun (Q15: Q1 FY2025 = 2025-04..06), Q3=Oct-Dec (Q17: Q3 FY2024 = 2024-10..12).
  Q4=Jan-Mar of N+1 CONFIRMED (Q22: Q4 FY2025 = 2026-01..03 = 594480.07). Q2=Jul-Sep CONFIRMED (Q23: AOV Q2 FY2025 = 2025-07..09 = 165.95).
- Plain years/months without "FY" = calendar (Q5 2023, Q18 2022+2023, Q25 "calendar year 2025"=2552951.82, all monthly questions).
- FY2025 = 2025-04-01..2026-04-01 (Q19 Electronics; calendar 2025 alt 1173245.28 would have been wrong).

CONFIRMED (Q30): windows that cross 2024-01-01 (e.g. FY2023, Q4 FY2023) = legacy part + orders part:
  SELECT (SELECT coalesce(sum(o.amount),0) FROM orders o JOIN customers c ON c.id=o.customer_id
          WHERE c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at>='<s>' AND o.created_at<'<e>')
       + (SELECT coalesce(sum(l.amount),0)/100.0 FROM legacy_orders l JOIN customers c ON c.id=l.customer_id
          WHERE c.email NOT LIKE '%@qa.ourshop.com' AND l.created_at>='<s>' AND l.created_at<'<e>');
  FY2023 net = 2235442.48 CORRECT (Q30; legacy Apr-Dec23 1615494.36 + orders Jan-Mar24 619948.12).
  The tables don't overlap in dates (legacy ends 2023-12-31, orders start 2024-01-01).
- Data ends 2026-06-30, so FY2026 has only fiscal Q1 in the data. Q1 FY2026 = 2026-04-01..2026-07-01 CONFIRMED (Q28 Home=67308.93).
  Whole-FY2026 questions still untested: presumably just sum what exists.
