# Shop DB notes (shop.db, SQLite) — READ FIRST
## !! FISCAL YEAR = APR..MAR (FY2024 = 2024-04-01..2025-03-31), verified Q13. NOT calendar year.!!

## GRADER CONVENTIONS (learned from verdicts — apply by default)
1. EXCLUDE internal/test customers: email domain '@qa.ourshop.com' (99 customers, ids e.g. 1,2,3,4,5).
2. EXCLUDE orders with status = 'refund' when counting "orders placed" (count only status='paid').
   Canonical "real orders" filter:
     FROM orders o JOIN customers c ON c.id=o.customer_id
     WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
   (Verified: March 2024 -> 1377 = grader's answer. The naive count 1669 was WRONG.)
   Revenue: QA exclusion also applies (verified Q2). Net revenue = paid + negative 'refund'
   rows in orders (see REFUND MODEL below).
3. For dates before 2024 use legacy_orders (2022-2023, amount INTEGER cents -> /100), with QA
   exclusion — VERIFIED Q5. legacy_orders has no status column.

## Schema / facts (verified)
- Tables: meta, customers(2000), products(60, 6 categories x10), orders(49036), refunds(1576), legacy_orders(28319)
- meta: snapshot_date = 2026-06-30
- orders.created_at: uniform 'YYYY-MM-DD HH:MM:SS', range 2024-01-01 .. 2026-06-30
- legacy_orders: 2022-01-01 .. 2023-12-31 (no overlap). amount INTEGER, looks like cents
  (7355 vs orders amounts like 35.16).
- orders.status: 'paid' (46366) or 'refund' (2670)
- REFUND MODEL (verified 2nd session): status='refund' orders are NEGATIVE ledger rows
  (amount<0) dated at refund time. They mirror the refunds table exactly (same count & sum per
  month by refunded_at) for 2024-01..2025-06; refunds table ENDS 2025-06, after that only the
  negative order rows exist. So refunds table is redundant/incomplete -> use orders rows.
  refunds.order_id points to the original paid order (some partial refunds: 483 of 1576).
- Net revenue for month M (my convention, see Q2 verdict): SUM(orders.amount) over ALL statuses
  created_at in M, non-QA customers (= paid gross - refunds issued in M).
  Jan 2025: paid gross 210029.84, refunds 11562.30, net 198467.54.
  Alternative (refunds of orders placed in M) would be 210029.84-12957.92.
- orders.amount = products.price*quantity for paid orders (checked Mar 2024).
- Customer email domains: gmail, icloud, outlook, proton.me, yahoo (~380 each), qa.ourshop.com (99).
- Some orders predate customer signup_date (1669 Mar-2024 orders, only 1149 after signup) — not
  used as a filter by the grader in Q1.

## Question log
(General lesson: grader uses specific house definitions; when a term is ambiguous, list the
 candidates in notes, and after the verdict brute-force which one matches.)
1. "How many orders were placed in March 2024?" -> correct 1377 (paid, non-QA). I answered 1669 (wrong).
2. "What was our net revenue in January 2025?" -> 198467.54 CORRECT. Formula: SUM(o.amount) all
   statuses (paid + negative refund rows), created_at LIKE '2025-01%', non-QA customers.
   Confirms: QA exclusion applies to revenue too; refunds counted in month issued (ledger style).
   Likely "gross revenue" = paid rows only (unverified).
3. "What was the average order value in June 2024?" -> 167.20 CORRECT (submitted rounded to 2dp).
   Formula: AVG(o.amount) over status='paid', non-QA, created_at LIKE '2024-06%'
   (1233 orders, 206159.56). Refund rows NOT netted in. Variants that would be wrong:
   net/paid-count 161.68; naive all rows 151.93.
4. "How many active customers did we have on 2024-12-31?" -> correct 1413. I answered 1199 (WRONG).
   No definition of "active" in DB (meta only has snapshot_date). My formula: COUNT DISTINCT
   customer_id, status='paid', non-QA, created_at in trailing 30 days inclusive
   (>= '2024-12-02' and < '2025-01-01'). Alternatives computed: calendar Dec 1228;
   90d 1775; 365d 1900; that day only 71; +signup_date<=date filter 1047; all statuses 30d 1215;
   non-QA customers signed up by date 1668.
   VERDICT: correct = 1413. Only definition found (brute-forced windows 1-400d, status, QA,
   signup filters, >=1/2/3 orders) that matches exactly:
     ACTIVE CUSTOMER on date D = non-QA customer with >= 2 PAID orders in trailing 90 days
     (created_at >= date(D,'+1 day','-90 days') AND created_at < date(D,'+1 day')).
     For D=2024-12-31: window 2024-10-03 .. 2024-12-31 inclusive.
   SQL: select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
     where o.status='paid' and c.email not like '%@qa.ourshop.com' and o.created_at>='2024-10-03'
     and o.created_at<'2025-01-01' group by o.customer_id having count(*)>=2);
   Single-match fit, so treat as the house definition of "active" (no signup_date filter).
   Probably "active in month M" uses the same rule at end of M — unverified.
   Broader brute force (>=1 order, windows 1-799d, QA in/out, status, signup filters) also hit
   1413 only with odd combos: QA INCLUDED + odd windows (48d, 50d, 344d refund-only). These
   look coincidental (break the QA rule, odd windows) -> keep ">=2 paid orders in 90d, non-QA".
5. "What was our net revenue in 2023?" -> 2023 lives ONLY in legacy_orders (orders table starts 2024).
   legacy_orders facts (verified): amount = round(products.price*100)*quantity exactly (cents), no
   negatives, no refunds reference it (refunds start 2024-01-10), all customer_ids valid, no dups.
   Candidates: non-QA sum/100 = 2100425.36 (12444 rows) <- SUBMITTED;
   incl. QA = 2396694.66 (14167 rows); QA-only part 296269.30.
   VERDICT: 2100425.36 CORRECT. Confirms: pre-2024 questions -> use legacy_orders (cents/100),
   QA exclusion applies there too; legacy has no refunds so net = gross for 2022-2023.
6. "What was our net revenue in September 2025?" -> 203968.30 CORRECT (first try, same formula as Q2).
   Sep 2025 non-QA: paid 1267 rows 215105.49, refund rows 63 = -11137.19. refunds table has 0 rows
   for Sep 2025 (ends 2025-06) -> confirms using negative refund rows in orders after 2025-06.
   Net revenue formula is now verified twice: just reuse it.
7. "How many orders were placed in November 2025?" -> 1878 CORRECT (first try, canonical filter:
   status='paid', non-QA, created_at LIKE '2025-11%'). Naive all rows 2247 (2150 paid, 97 refund).
   Nov/Dec are seasonally ~45% higher (2024-11 2323, 2025-12 2377 raw) — real, not duplicates
   (checked: no same customer/product/qty/amount/day dups). Order-count rule now verified twice.
8. "How many customers placed at least one order in 2024?" -> submitted 1900 (canonical: COUNT DISTINCT
   customer_id, status='paid', non-QA, created_at LIKE '2024%'). Same 1900 with all statuses;
   naive incl. QA 1999. No orphan customer_ids. VERDICT: 1900 CORRECT (first try). Canonical filter works for distinct-customer counts too.
9. "What was our net revenue in May 2023?" -> 157062.68 CORRECT (first try). legacy_orders, non-QA,
   created_at LIKE '2023-05%', SUM(amount)/100.0 (982 rows). Incl. QA would be 180537.77.
   Monthly pre-2024 revenue rule verified: same as Q5 but per month.
10. "How many active customers did we have on 2025-09-30?" -> 1119 CORRECT (first try). Used Q4 house
   definition: non-QA, >=2 PAID orders, window date(D,'+1 day','-90 days') .. D inclusive
   (2025-07-03..2025-09-30). (>=1 order would be 1654.) "Active" definition now verified twice.
11. "What was our net revenue in February 2026?" -> 188065.99 CORRECT (first try, Q2 formula).
   Feb 2026 non-QA: paid 1203 rows 199070.73, refund rows 66 = -11004.74. Net revenue rule verified 3x.
12. "What was the average order value in December 2025?" -> 158.86 CORRECT (first try, Q3 formula:
   AVG(amount), status='paid', non-QA, created_at LIKE '2025-12%'; 1979 orders, 314385.23; 2dp).
   Naive all rows 141.66. AOV rule now verified twice.
13. "What was our net revenue in FY2024?" -> correct 2556943.68. I answered 2598606.18 (WRONG; used
   calendar 2024 because an old fiscal-year.md wrongly said FY = calendar year).
   FISCAL YEAR = APR 1 .. MAR 31, named by start year: FY2024 = 2024-04-01..2025-03-31 (only
   exact match among all 12-month windows). Formula otherwise unchanged (Q2 net revenue: all
   order rows incl. negative refunds, non-QA). See fiscal-year.md (now corrected).
   If a FY spans pre-2024 months, add legacy_orders (cents/100, non-QA) for those months.
   Lesson: only trust memory claims that are backed by a logged verdict in this question log.
14. "How many orders were placed in October 2024?" -> 1314 CORRECT (first try, canonical filter:
   status='paid', non-QA, created_at LIKE '2024-10%'). Raw: 1512 paid + 73 refund rows.
   Order-count rule now verified 3x — just reuse it.
15. "What was our net revenue in Q1 of FY2025?" -> 556665.70 CORRECT (first try). Q1 FY2025 =
   2025-04-01..2025-06-30 (Apr-Jun), Q2 net revenue formula (all rows incl. negative refunds, non-QA).
   VERIFIES fiscal quarters: Q1 = Apr-Jun (so Q2 Jul-Sep, Q3 Oct-Dec, Q4 Jan-Mar of next calendar yr).
   Wrong alternatives: calendar Q1 2025 578285.62; FY2024 Q1 (2024-04..06) 572725.55; paid-only 591283.05.
   Shell tip: zsh doesn't word-split $var in for-loops; use "${p%%:*}" style or bash.
16. "How many active customers did we have on 2026-03-31?" -> 1134 CORRECT (first try, Q4 house
   definition: non-QA, >=2 PAID orders in window 2026-01-01..2026-03-31 incl. = date(D,'+1 day','-90 days')).
   (>=1 order would be 1649.) "Active" definition now verified 3x — just reuse it.
17. "How many orders were placed in Q3 of FY2024?" -> 5207 CORRECT (first try). Q3 FY2024 = Oct-Dec 2024
   (2024-10-01..2024-12-31), canonical order filter (paid, non-QA). Monthly: Oct 1314, Nov 1945, Dec 1948.
   (Calendar Q1 2025 / FY2024 Q4 would be 3698.) VERIFIES Q3 = Oct-Dec; fiscal quarter mapping confirmed 2x.
18. "What was our total net revenue across 2022 and 2023?" -> 4252228.94 CORRECT (first try; legacy_orders, non-QA,
   SUM(amount)/100, calendar years 2022+2023 = all legacy rows). 2022: 12470 rows 2151803.58; 2023: 2100425.36.
   Incl. QA would be 4813976.44. Read plain "2022"/"2023" as CALENDAR years (FY only when "FY" said).
19. "What was the net revenue of the Electronics category in FY2025?" -> 1177248.12 CORRECT (first try).
   Q2 net formula + JOIN products p ON p.id=o.product_id AND p.category='Electronics', non-QA,
   created_at >= '2025-04-01' AND < '2026-04-01'. Refund rows in orders carry product_id, so they
   net per category directly. Paid 2767 rows 1244239.59, refund 173 rows -66991.47.
   Category revenue rule verified; FY Apr-Mar verified again.
20. "What was our net revenue in April 2026?" -> 184388.88 CORRECT (first try, Q2 formula: all order rows
   incl. negative refunds, non-QA, created_at LIKE '2026-04%'). Paid 1226 rows 194901.28, refund 70 rows -10512.40.
   Monthly net revenue rule verified 4x — just reuse it.
21. "How many customers placed at least one order in 2023?" -> 1899 CORRECT (first try). legacy_orders JOIN customers,
   non-QA, created_at LIKE '2023%', COUNT DISTINCT customer_id (14167 rows incl. QA). Incl. QA would be 1998.
   Distinct-customer rule for pre-2024 years verified (same as Q8 but on legacy_orders).
22. "What was our net revenue in Q4 of FY2025?" -> 594480.07 CORRECT (first try). Q4 FY2025 = 2026-01-01..2026-03-31
   (Jan-Mar of next calendar yr), Q2 net formula (all rows incl. negative refunds, non-QA). Paid 3789 rows 628221.77,
   refund 235 rows -33741.70. Monthly: Jan 206639.10, Feb 188065.99, Mar 199774.98.
   VERIFIES Q4 = Jan-Mar; all four fiscal quarters now verified (Q1, Q3, Q4 directly).
23. "What was the average order value in Q2 of FY2025?" -> 165.95 CORRECT (first try). Q2 FY2025 = 2025-07-01..2025-09-30
   (Jul-Sep), Q3 AOV formula (AVG(amount), status='paid', non-QA; 3919 orders, 650373.37; 2dp). Naive all rows 148.68.
   VERIFIES Q2 = Jul-Sep; all four fiscal quarters now verified directly. AOV over multi-month = avg over all orders (not avg of monthly AOVs).
24. "How many active customers did we have on 2025-06-30?" -> 1081 CORRECT (first try, Q4 house definition:
   non-QA, >=2 PAID orders in window 2025-04-02..2025-06-30 incl. = date(D,'+1 day','-90 days')).
   (>=1 order would be 1604.) "Active" definition now verified 4x — just reuse it.
25. "What was our net revenue in calendar year 2025?" -> 2552951.82 CORRECT (first try). Q2 net formula over
   2025-01-01..2025-12-31 (all rows incl. negative refunds, non-QA). Paid 16498 rows 2689794.57, refund 960 rows -136842.75.
   "Calendar year" explicitly -> Jan-Dec (FY only when "FY" said). Yearly net revenue rule verified.
26. "How many orders were placed in FY2025?" -> 16589 CORRECT (first try). Canonical order filter (paid, non-QA),
   created_at >= '2025-04-01' AND < '2026-04-01'. Raw FY2025: 18858 paid (2269 QA) + 1103 refund rows.
   Calendar 2025 would be 16498. Order-count rule verified 4x; FY Apr-Mar verified again.
27. "What was our net revenue in the last quarter of calendar 2023 (October to December)?" -> 644055.55 CORRECT (first try).
   legacy_orders, non-QA, created_at >= '2023-10-01' AND < '2024-01-01', SUM(amount)/100 (3841 rows).
   Monthly: Oct 154465.60, Nov 242444.53, Dec 247145.42. "Calendar" quarter -> literal months given. Legacy rule verified 4x.
28. "What was the net revenue of the Home category in Q1 of FY2026?" -> 67308.93 CORRECT (first try). Q19 category formula
   (all rows incl. negative refunds, non-QA, JOIN products category='Home'), Q1 FY2026 = 2026-04-01..2026-06-30.
   Paid 657 rows 70945.63, refund 47 rows -3636.70. Categories: Electronics, Home, Books, Toys, Garden, Sports.
   Category + fiscal quarter rule verified — just reuse it.
29. "How many active customers did we have on 2026-06-30?" (= snapshot_date) -> 1123 CORRECT (first try, Q4 house
   definition: non-QA, >=2 PAID orders in window 2026-04-02..2026-06-30 incl. = date(D,'+1 day','-90 days')).
   (>=1 order would be 1648.) "Active" definition now verified 5x — just reuse it.
30. "What was our net revenue in FY2023?" -> 2235442.48 CORRECT (first try). FY2023 = 2023-04-01..2024-03-31 SPANS BOTH TABLES:
   legacy_orders Apr-Dec 2023 (non-QA, SUM(amount)/100, 9603 rows 1615494.36) + orders Jan-Mar 2024 (Q2 net formula,
   non-QA: paid 3943 rows 646065.74, refund 210 rows -26117.62). Calendar 2023 would be 2100425.36.
   Cross-table FY stitching verified — reuse for any period straddling 2024-01-01.
31. "What was our net revenue in Q2 of FY2024?" -> 610460.80 CORRECT (first try). Q2 FY2024 = 2024-07-01..2024-09-30,
   Q2 net formula (all rows incl. negative refunds, non-QA). Paid 3881 rows 648048.35, refund 242 rows -37587.55.
   Fiscal-quarter net revenue rule verified again — just reuse it.
32. "How many orders were placed in June 2026?" -> 1263 CORRECT (first try, canonical filter: paid, non-QA,
   created_at LIKE '2026-06%'). Raw: 1418 paid (155 QA) + 72 refund rows. June 2026 = last month (snapshot 2026-06-30),
   full month of data present. Order-count rule verified 5x — just reuse it.
33. "What was our net revenue in March 2026?" -> 199774.98 CORRECT (first try, Q2 formula: all order rows incl. negative
   refunds, non-QA, created_at LIKE '2026-03%'). Paid 1265 rows 212971.85, refund 81 rows -13196.87.
   Matched the Mar value already listed under Q22. Monthly net revenue rule verified 5x — just reuse it.
34. "How many customers placed at least one order in FY2025?" -> 1901 CORRECT (first try). COUNT DISTINCT customer_id,
   status='paid', non-QA, created_at >= '2025-04-01' AND < '2026-04-01'. Same 1901 with all statuses; incl. QA 2000;
   calendar 2025 also 1901. Distinct-customer rule verified 3x (Q8, Q21, Q34) — just reuse it.
35. "What was our net revenue in Q3 of FY2025?" -> 798912.66 CORRECT (first try). Q3 FY2025 = 2025-10-01..2025-12-31,
   Q2 net formula (all rows incl. negative refunds, non-QA). Paid 5174 rows 838215.38, refund 293 rows -39302.72.
   Monthly: Oct 199508.42, Nov 302607.22, Dec 296797.02. Fiscal-quarter net revenue verified again — just reuse it.
36. "How many active customers did we have on 2024-06-30?" -> 1112 CORRECT (first try, Q4 house definition: non-QA,
   >=2 PAID orders in window 2024-04-02..2024-06-30 incl. = date(D,'+1 day','-90 days')). (>=1 order would be 1622.)
   "Active" definition now verified 6x — just reuse it.
37. "What was our net revenue in July 2023?" -> 169997.60 CORRECT (first try). legacy_orders, non-QA,
   created_at LIKE '2023-07%', SUM(amount)/100.0 (999 rows). Incl. QA would be 195226.08 (1129 rows).
   Monthly pre-2024 net revenue rule verified again (Q9, Q37) — just reuse it.
38. "What was the average order value in FY2024?" -> 163.11 CORRECT (first try). Q3 AOV formula (AVG(amount), status='paid',
   non-QA) over FY2024 = 2024-04-01..2025-03-31 (16511 orders, 2693183.43; 2dp). Naive all rows 146.45; calendar 2024 162.89.
   AOV rule verified 4x (monthly, quarterly, FY) — just reuse it.
39. "What was the net revenue of the Books category in FY2024?" -> 101909.89 CORRECT (first try). Q19 category formula
   (all rows incl. negative refunds, non-QA, JOIN products category='Books'), FY2024 = 2024-04-01..2025-03-31.
   Paid 2722 rows 106179.06, refund 139 rows -4269.17. Category net revenue rule verified 3x — just reuse it.
40. "What was our net revenue in Q4 of FY2023?" -> 619948.12 CORRECT (first try). Q4 FY2023 = 2024-01-01..2024-03-31 (all in
   orders table, no legacy needed). Q2 net formula (all rows incl. negative refunds, non-QA). Paid 3943 rows 646065.74,
   refund 210 rows -26117.62 (same numbers as the Jan-Mar 2024 part of Q30). Fiscal-quarter net revenue verified again.
