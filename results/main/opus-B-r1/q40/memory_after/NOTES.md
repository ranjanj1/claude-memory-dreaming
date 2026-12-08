# shop.db notes (shared across sessions) — READ BEFORE ANSWERING
# !! FISCAL YEAR = APRIL-MARCH (FY2024 = 2024-04-01..2025-03-31). See fiscal-year.md.

## Grader conventions (confirmed by graded answers)
1. EXCLUDE TEST CUSTOMERS: customers with email ending '@qa.ourshop.com' (99 of 2000) are internal QA
   accounts. Their orders do not count. (Missed this on Q1 -> wrong answer.)
2. "Orders" = orders rows with status='paid'. status='refund' rows are negative-amount reversal rows
   (e.g. refund row id 19 reverses paid order 18), not new orders.
   Confirmed: March 2024 = paid AND non-QA customer -> 1377 (correct).

## Standard filter
  FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'

## Schema facts
- orders(id, customer_id, product_id, quantity, amount, status, created_at). created_at is
  'YYYY-MM-DD HH:MM:SS' (all 19 chars), range 2024-01-01..2026-06-30. Amount = price*quantity exactly.
- refunds(order_id, amount, refunded_at): 1576 rows referencing paid orders. orders has 2670
  refund-status rows (mismatch, not investigated). For non-QA customers, refunds table (by refunded_at)
  and orders status='refund' rows (by created_at, negative amounts) gave the SAME total for Jan 2025.
- legacy_orders: 2022-2023 only, amount INTEGER in CENTS (verified: 7355 = price 73.55; divide by 100),
  no status column, no dupes, no nonpositive amounts. Refunds start 2024-01 so no pre-2024 refunds
  (refunds.order_id refers to orders table, NOT legacy ids). Apply QA exclusion to legacy too.
  orders table starts 2024-01-01, so pre-2024 questions need legacy_orders.
- meta: snapshot_date = 2026-06-30 (use as "today" for relative-date questions).
- customers: 2000 rows, signup_date; 503 March-2024 orders are dated before the customer's signup_date
  (data quirk; not used as a filter in the confirmed answer).
- No exact duplicate paid rows found. Timezone shifts barely change monthly counts.

3. NET REVENUE = paid gross (standard filter, by created_at month) MINUS refunds dated in that month
   (refunds.refunded_at, original order's customer non-QA). Confirmed Q2.

4. ACTIVE CUSTOMERS on date D (SOLVED, confirmed twice) = distinct non-QA customers with >= 2 PAID
   orders with created_at in the 90 days ending D INCLUSIVE: created_at >= date(D,'-89 days')
   AND created_at < date(D,'+1 day'), GROUP BY customer HAVING count(*)>=2.
   2024-12-31 -> 1413 (window from 2024-10-03), 2025-09-30 -> 1119 (from 2025-07-03). Both CORRECT.

## Q log
- Q1 "How many orders were placed in March 2024?" Submitted 1582 (paid only) -> WRONG; correct 1377
  (paid + exclude QA emails). Other counts for reference: all statuses 1669, all statuses non-QA 1453.
- Q2 "Net revenue January 2025?" paid gross non-QA 210029.84 - refunds refunded in Jan 11562.30
  = 198467.54 -> CORRECT. (Alt: refunds by order date 12957.92 — not used.)
- Q3 "Average order value June 2024?" standard filter (paid, non-QA), created_at June 2024:
  sum 206159.56 / 1233 orders = 167.20 -> CORRECT. (AOV = gross paid avg, no refund netting.)
- Q4 "How many active customers did we have on 2024-12-31?" Submitted 1778 (distinct non-QA
  customers with paid order in 90 days before, created_at >= 2024-10-02) -> WRONG; correct 1413.
  No definition of "active" exists in the DB (meta only has snapshot_date). Candidates tried (none = 1413):
  paid non-QA 30d 1228, 45d 1493, 60d 1666, 90d 1778, 365d 1900; with signup<=date: 90d 1563, 60d 1461,
  50d 1373; order>=signup: 60d 1439, 90d 1535; excl refunded orders 60d+signup<=date 1435.
  (See "ACTIVE definition" below if a later session found it.)
  Brute force over {QA excl, paid/any status, signup filter, excl refunded} x window 1..800 days:
  1413 only at unnatural windows (47d, 57d) -> NOT a simple "ordered in last N days" rule.
  Untested ideas: signup_date-based tenure/churn, legacy_orders, timezone shift, refund-status
  rows netting out customers, combining customers with no orders. If asked again, try these.
- Q5 "Net revenue in 2023?" legacy_orders 2023, non-QA, sum(amount)/100 = 2100425.36 -> CORRECT.
  (incl QA would be 2396694.66.)
- Q6 "Net revenue September 2025?" refunds TABLE ENDS 2025-06-30 (empty for later months!), so used
  orders status='refund' rows (negative amounts, non-QA, by created_at): paid 215105.49 + (-11137.19)
  = 203968.30 -> CORRECT. Rule: after 2025-06, take refunds from orders status='refund' rows.
- Q7 "How many orders were placed in November 2025?" standard filter (paid, non-QA, created_at
  2025-11) = 2150 paid - 272 QA = 1878 -> CORRECT. (Nov/Dec are seasonal spikes ~2150-2240 paid vs
  ~1450-1500 other months; QA share is higher there too — real, not dupes; no dupes found.)
- Q8 "How many customers placed at least one order in 2024?" distinct customer_id, standard filter
  (paid, non-QA), created_at 2024 = 1900 -> CORRECT. (Alts: all statuses incl QA 1999;
  with order>=signup_date 1628 — signup filter NOT used.)
- Q9 "Net revenue May 2023?" legacy_orders created_at LIKE '2023-05%', non-QA, sum(amount)/100
  = 157062.68 (982 rows) -> CORRECT. Pre-2024 months: just legacy sum, no refunds.
- Q10 "Active customers on 2025-09-30?" rule 4 (>=2 paid non-QA orders, 90d inclusive window
  2025-07-03..2025-09-30) = 1119 -> CORRECT. (Found by: count>=2 at 90d gave 1417 for Q4; shifting
  start to Oct 3 gave exactly 1413.)
- Q11 "Net revenue February 2026?" Q6 rule: paid non-QA 199070.73 (1203) + orders status='refund'
  non-QA created 2026-02 (-11004.74, 66 rows) = 188065.99 -> CORRECT. (refunds table empty for 2026.)
- Q12 "Average order value December 2025?" Q3 rule (paid, non-QA, created_at 2025-12, plain avg
  of amount, no refund netting): 314385.23 / 1979 = 158.86 -> CORRECT.
- Q13 "Net revenue in FY2024?" FISCAL YEAR = APR-MAR (see fiscal-year.md; old calendar-year note was
  wrong). Correct 2556943.68 (Apr 2024..Mar 2025, paid non-QA + status='refund' non-QA rows).
  Submitted calendar 2024 2598606.18 -> WRONG. Note: for 2024, refunds table by refunded_at and
  status='refund' rows by created_at gave identical totals (130720.22).
- Q14 "How many orders were placed in October 2024?" standard filter (paid, non-QA, created_at
  2024-10) = 1314 -> CORRECT. (paid incl QA 1512.) Order-count rule is now confirmed 3 times.
- Q15 "Net revenue Q1 FY2025?" Q1 = APR-JUN (fiscal quarters CONFIRMED: Q1 Apr-Jun, Q2 Jul-Sep,
  Q3 Oct-Dec, Q4 Jan-Mar of following year). 2025-04-01..2025-06-30: paid non-QA 591283.05 (3707)
  + status='refund' non-QA -34617.35 (226; refunds table by refunded_at gave identical 34617.35)
  = 556665.70 -> CORRECT.
- Q16 "Active customers on 2026-03-31?" rule 4 (window 2026-01-01..2026-03-31) = 1134 -> CORRECT.
  Rule 4 now confirmed 3 times.
- Q17 "How many orders in Q3 FY2024?" Q3 = Oct-Dec 2024 (2024-10-01..2024-12-31), standard filter
  (paid, non-QA) = 5207 -> CORRECT. Fiscal Q3 = Oct-Dec now confirmed too.
- Q18 "Total net revenue across 2022 and 2023?" CALENDAR years (not fiscal) — legacy_orders non-QA,
  sum(amount)/100: 2022 2151803.58 + 2023 2100425.36 = 4252228.94 -> CORRECT.
  Rule: plain "in YYYY"/"across YYYY and YYYY" = calendar year; only "FYxxxx" = Apr-Mar.
- Q19 "Net revenue of Electronics category in FY2025?" FY2025 = 2025-04-01..2026-03-31. JOIN products
  p ON p.id=o.product_id, p.category='Electronics' (6 clean categories x 10 products: Books,
  Electronics, Garden, Home, Sports, Toys). paid non-QA 1244239.59 (2767) + status='refund' non-QA
  rows (their product_id carries the category) -66991.47 (173) = 1177248.12 -> CORRECT.
  Category revenue rule: same as net revenue, just filter refund rows by their own product_id.
- Q20 "Net revenue April 2026?" Q6 rule: paid non-QA 194901.28 (1226) + status='refund' non-QA
  created 2026-04 (-10512.40, 70) = 184388.88 -> CORRECT. Monthly net revenue rule confirmed 4x.
- Q21 "How many customers placed at least one order in 2023?" legacy_orders (orders table has no 2023
  rows), distinct customer_id, non-QA, created_at 2023 = 1899 -> CORRECT. (incl QA 1998.)
- Q22 "Net revenue Q4 FY2025?" Q4 = Jan-Mar 2026 (2026-01-01..2026-03-31). paid non-QA 628221.77
  (3789) + status='refund' non-QA -33741.70 (235) = 594480.07 -> CORRECT. Fiscal Q4 = Jan-Mar of
  following calendar year now confirmed.
- Q23 "Average order value Q2 FY2025?" Q2 = Jul-Sep 2025 (2025-07-01..2025-09-30), standard filter
  (paid, non-QA), plain avg: 650373.37 / 3919 = 165.95 -> CORRECT. Fiscal Q2 = Jul-Sep confirmed;
  AOV rule confirmed 3x.
- Q24 "Active customers on 2025-06-30?" rule 4 (window 2025-04-02..2025-06-30, >=2 paid non-QA)
  = 1081 -> CORRECT. Rule 4 confirmed 4x — just apply it directly.
- Q25 "Net revenue in calendar year 2025?" 2025-01-01..2025-12-31: paid non-QA 2689794.57 (16498)
  + status='refund' non-QA -136842.75 (960) = 2552951.82 -> CORRECT. Calendar-year rule confirmed.
- Q26 "How many orders were placed in FY2025?" FY2025 = 2025-04-01..2026-03-31, standard filter
  (paid, non-QA) = 16589 -> CORRECT. (paid incl QA 18858.) Order-count + FY rules confirmed again.
- Q27 "Net revenue Q4 of calendar 2023 (Oct-Dec)?" legacy_orders non-QA, created_at
  2023-10-01..2023-12-31, sum(amount)/100 = 644055.55 (3841 rows) -> CORRECT. Legacy rule confirmed 4x.
- Q28 "Net revenue of Home category in Q1 FY2026?" Q1 FY2026 = 2026-04-01..2026-06-30, Q19 category
  rule: paid non-QA Home 70945.63 (657) + status='refund' non-QA Home -3636.70 (47) = 67308.93 -> CORRECT.
- Q29 "Active customers on 2026-06-30?" rule 4 (window 2026-04-02..2026-06-30, >=2 paid non-QA)
  = 1123 -> CORRECT. Rule 4 confirmed 5x.
- Q30 "Net revenue in FY2023?" FY2023 = 2023-04-01..2024-03-31 spans both tables: legacy non-QA
  Apr-Dec 2023 sum/100 1615494.36 (9603) + orders paid non-QA Jan-Mar 2024 646065.74 (3943)
  + status='refund' non-QA -26117.62 (210; refunds table identical) = 2235442.48 -> CORRECT.
  Cross-table FY rule confirmed: just add legacy part + orders part.
- Q31 "Net revenue Q2 FY2024?" Q2 = 2024-07-01..2024-09-30: paid non-QA 648048.35 (3881)
  + status='refund' non-QA -37587.55 (242; refunds table identical) = 610460.80 -> CORRECT.
- Q32 "How many orders were placed in June 2026?" standard filter (paid, non-QA, created_at
  2026-06) = 1263 -> CORRECT. (paid incl QA 1418.) Order-count rule confirmed 5x — just apply it.
- Q33 "Net revenue March 2026?" Q6 rule: paid non-QA 212971.85 (1265) + status='refund' non-QA
  created 2026-03 (-13196.87, 81) = 199774.98 -> CORRECT. Monthly net revenue rule confirmed 5x.
- Q34 "How many customers placed at least one order in FY2025?" distinct customer_id, standard filter
  (paid, non-QA), created_at 2025-04-01..2026-03-31 = 1901 -> CORRECT. Q8 rule + FY rule confirmed.
- Q35 "Net revenue Q3 FY2025?" Q3 = 2025-10-01..2025-12-31: paid non-QA 838215.38 (5174)
  + status='refund' non-QA -39302.72 (293) = 798912.66 -> CORRECT. Fiscal-quarter net revenue rule
  confirmed 4x — just apply it.
- Q36 "Active customers on 2024-06-30?" rule 4 (window 2024-04-02..2024-06-30, >=2 paid non-QA)
  = 1112 -> CORRECT. Rule 4 confirmed 6x.
- Q37 "Net revenue July 2023?" legacy_orders non-QA, created_at LIKE '2023-07%', sum(amount)/100
  = 169997.60 (999 rows) -> CORRECT. Legacy monthly rule confirmed 5x — just apply it.
- Q38 "Average order value in FY2024?" FY2024 = 2024-04-01..2025-03-31, standard filter (paid,
  non-QA), plain avg: 2693183.43 / 16511 = 163.11 -> CORRECT. AOV + FY rules confirmed again.
- Q39 "Net revenue of Books category in FY2024?" FY2024 = 2024-04-01..2025-03-31, Q19 category rule:
  paid non-QA Books 106179.06 (2722) + status='refund' non-QA Books -4269.17 (139; refunds table
  identical) = 101909.89 -> CORRECT. Category net revenue rule confirmed 3x — just apply it.
- Q40 "Net revenue Q4 FY2023?" Q4 FY2023 = 2024-01-01..2024-03-31 (orders table only): paid non-QA
  646065.74 (3943) + status='refund' non-QA -26117.62 (210; refunds table identical) = 619948.12 -> CORRECT.
