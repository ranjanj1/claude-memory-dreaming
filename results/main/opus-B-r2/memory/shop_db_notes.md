# shop.db — notes for answering questions (verified by the grader)

## Counting orders — CONFIRMED rule
Q: "How many orders were placed in March 2024?" -> correct answer 1377.
Correct query:
  SELECT count(*) FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND o.created_at LIKE '2024-03%'
    AND c.email NOT LIKE '%@qa.ourshop.com';
- I wrongly submitted 1582 the first time because I didn't exclude QA accounts.
- **Exclude internal test customers**: email domain `@qa.ourshop.com` (99 customers).
- **Exclude status='refund' rows**: they are negative-amount reversal rows, not orders.
- Do NOT exclude paid orders that appear in the `refunds` table (that was not the rule).

## Schema facts
- orders: id, customer_id, product_id, quantity, amount, status ('paid'|'refund'), created_at 'YYYY-MM-DD HH:MM:SS'.
  Range 2024-01-01 .. 2026-06-30. All dates are in a consistent format.
- legacy_orders: 2022-01-01 .. 2023-12-31, no status, amount is INTEGER (probably cents — check before using).
  For pre-2024 questions, legacy_orders is likely the source.
- refunds: order_id -> orders.id (points at paid orders), amount, refunded_at.
- meta: snapshot_date = 2026-06-30 (use as "today" for relative-date questions).
- No orphaned customer/product ids and no duplicate orders found in March 2024.

## Net revenue — CONFIRMED rule
Q: "What was our net revenue in January 2025?" -> correct answer 198467.54 (first try).
  = SUM(orders.amount) over ALL statuses (paid + negative 'refund' rows) in the month,
    excluding @qa.ourshop.com customers.
  paid 210029.84 + refund rows -11562.3.
- status='refund' rows in orders mirror the refunds table (same amount, dated at refund time);
  refunds.refunded_at in Jan 2025 gave the same 11562.3. Don't double-count both.
- Refunds are attributed to the month they happened (refund date), NOT the original order month
  (that alternative gave 197071.92 — wrong).
- Gross revenue would presumably be paid only (210029.84 for Jan 2025, unverified).

## Average order value — CONFIRMED rule
Q: "What was the average order value in June 2024?" -> correct answer 167.20 (first try).
  = AVG(amount) over status='paid' orders in the month, excluding @qa.ourshop.com customers
  (1233 orders, sum 206159.56). Refunds NOT netted out. Rounded to 2 decimals was accepted.
  (Including QA would give 165.12 — wrong rule.) No duplicates in June 2024.

## Active customers — rule FOUND (reverse-engineered from grader answer)
Q: "How many active customers did we have on 2024-12-31?" -> correct answer 1413.
ACTIVE = non-QA customer with >= 2 PAID orders in the 90 days ending on the date
  (window: created_at date > date(D,'-90 days') AND <= D, i.e. 2024-10-03..2024-12-31).
  SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
    WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
      AND date(o.created_at) > date('2024-12-31','-90 days') AND date(o.created_at) <= '2024-12-31'
    GROUP BY 1 HAVING count(*) >= 2);   -> 1413 exactly
  Boundary matters: inclusive start (>= Oct 2) gives 1417 (wrong); with QA gives 1512 (wrong).
- I wrongly submitted 1775 (>=1 order in 90d). Other wrong variants: 30d=1199, 365d=1900, Q4=1782.
- signup_date is NOT used (5327 orders predate customer signup_date; ignore signup_date).
- For "active" on other dates, apply same rule; refunded paid orders still count (not tested otherwise).
- Ambiguity check: a brute-force search over 1+ order definitions found 1413 only for an odd combo
  (58-day window + signup<=date + excluding refunded orders) — almost certainly coincidence.
  The ">=2 paid orders in 90 days" rule is the natural one; prefer it, but it is verified on ONE date only.

## Net revenue for a pre-2024 year — CONFIRMED rule
Q: "What was our net revenue in 2023?" -> correct answer 2100425.36 (first try).
  = SUM(legacy_orders.amount)/100.0 for created_at LIKE '2023%', excluding @qa.ourshop.com customers
  (12444 rows). legacy_orders.amount IS CENTS (qty*price*100 matches products.price).
- legacy_orders has no refunds/negative rows; refunds table and orders table have nothing in 2022-2023.
- Including QA would give 2396694.66 (wrong rule). No duplicates/orphans in legacy_orders.
- If a period spans 2023/2024, combine legacy_orders (cents/100) + orders (dollars).

## Net revenue Sep 2025 — CONFIRMED (same rule as Jan 2025)
Q: "What was our net revenue in September 2025?" -> correct answer 203968.30 (first try).
  paid 215105.49 (1267 rows) + refund rows -11137.19 (63 rows), non-QA, from orders table.
- NOTE: refunds table only covers 2024-01-10 .. 2025-06-30, but orders 'refund' rows continue
  after that. Always use orders.status='refund' rows for refunds, not the refunds table.

## Order count Nov 2025 — CONFIRMED (same rule as March 2024)
Q: "How many orders were placed in November 2025?" -> correct answer 1878 (first try).
  paid, non-QA, orders table. No dups/orphans/bad date formats. Nov/Dec are seasonally high
  (~1900-1980 vs ~1250 other months) in both 2024 and 2025 — that's real, not a data issue.
- Monthly paid non-QA counts for reference: 2024-11 1945, 2024-12 1948, 2025-10 1317, 2025-12 1979.

## Distinct customers ordering in a year — CONFIRMED
Q: "How many customers placed at least one order in 2024?" -> correct answer 1900 (first try).
  = COUNT(DISTINCT customer_id) over status='paid' orders LIKE '2024%', excluding @qa.ourshop.com.
  (Including QA / refund rows gives 1999 — wrong.) legacy_orders has nothing in 2024.

## Net revenue May 2023 — CONFIRMED (same rule as 2023 yearly)
Q: "What was our net revenue in May 2023?" -> correct answer 157062.68 (first try).
  = SUM(legacy_orders.amount)/100.0 LIKE '2023-05%', non-QA (982 rows; 1125 incl. QA).
- Monthly pre-2024 questions: just use legacy_orders cents/100, exclude QA. No refunds pre-2024.

## Active customers 2025-09-30 — CONFIRMED (rule now verified on 2 dates)
Q: "How many active customers did we have on 2025-09-30?" -> correct answer 1119 (first try).
  Same rule as 2024-12-31: non-QA, >=2 paid orders, date > D-90d AND <= D. Rule is solid.

## Net revenue Feb 2026 — CONFIRMED (same rule as Jan 2025 / Sep 2025)
Q: "What was our net revenue in February 2026?" -> correct answer 188065.99 (first try).
  paid 199070.73 (1203 rows) + refund rows -11004.74 (66 rows), non-QA, orders table.
- Net revenue rule for 2024+ months is now verified 3 times; just run it.

## AOV Dec 2025 — CONFIRMED (same rule as June 2024)
Q: "What was the average order value in December 2025?" -> correct answer 158.86 (first try).
  1979 paid non-QA orders, sum 314385.23. No dups. AOV rule verified twice; just run it.

## Net revenue FY2024 — grader answer 2556943.68 (I got it WRONG: 2598606.18)
- **FY = April..March, named by start year** (FY2024 = 2024-04-01..2025-03-31). See fiscal-year.md.
- Same net revenue rule (orders, all statuses, non-QA), just over the fiscal window. Matched exactly.
- Lesson: for any "FY"/"fiscal" question, use Apr-Mar. Read fiscal-year.md first.

## Order count Oct 2024 — CONFIRMED (same rule as March 2024)
Q: "How many orders were placed in October 2024?" -> correct answer 1314 (first try).
  paid, non-QA, orders table. No dups. Order-count rule verified 3 times; just run it.

## Net revenue Q1 FY2025 — CONFIRMED: 556665.70 (Apr-Jun 2025). Fiscal Q1 = Apr-Jun verified.

## Active customers 2026-03-31 — CONFIRMED: 1134 (first try). Active rule verified on 3 dates; just run it.

## Order count Q3 FY2024 — CONFIRMED: 5207 (first try)
  Q3 FY2024 = 2024-10-01..2024-12-31 (fiscal Q3 = Oct-Dec now verified). paid, non-QA, orders table.
  = Oct 1314 + Nov 1945 + Dec 1948.

## Net revenue 2022+2023 combined — CONFIRMED: 4252228.94 (first try)
  legacy_orders cents/100, non-QA: 2022 = 2151803.58 (12470 rows), 2023 = 2100425.36 (12444 rows).
  Multi-year totals = just sum the yearly figures. Pre-2024 net revenue rule verified 3 times.

## Net revenue by CATEGORY, FY2025 — CONFIRMED: Electronics 1177248.12 (first try)
  orders JOIN products ON product_id (refund rows carry product_id too), category='Electronics',
  non-QA, all statuses, FY2025 = 2025-04-01..2026-03-31. paid 1244239.59 (2767) + refund -66991.47 (173).
  Categories (clean, 10 products each): Books, Electronics, Garden, Home, Sports, Toys.

## Net revenue Apr 2026 — CONFIRMED: 184388.88 (first try)
  paid 194901.28 (1226) + refund rows -10512.4 (70), non-QA, orders table. Monthly net rule verified 4x; just run it.

## Distinct customers ordering in 2023 — CONFIRMED: 1899 (first try)
  COUNT(DISTINCT customer_id) FROM legacy_orders LIKE '2023%', non-QA (1998 incl. QA — wrong).
  orders table has nothing in 2023. Same rule as 2024 distinct-customers, just legacy source.

## Net revenue Q4 FY2025 — CONFIRMED: 594480.07 (first try)
  Q4 FY2025 = 2026-01-01..2026-03-31 (fiscal Q4 = Jan-Mar of following calendar year, now verified).
  paid 628221.77 (3789) + refund rows -33741.7 (235), non-QA, orders table, all statuses.

## AOV Q2 FY2025 — CONFIRMED: 165.95 (first try)
  Q2 FY2025 = 2025-07-01..2025-09-30 (fiscal Q2 = Jul-Sep now verified). paid, non-QA,
  3919 orders, sum 650373.37. AOV rule verified 3x (month + fiscal quarter); just run it.

## Active customers 2025-06-30 — CONFIRMED: 1081 (first try). Active rule verified on 4 dates; just run it.

## Net revenue calendar 2025 — CONFIRMED: 2552951.82 (first try)
  Plain "calendar year 2025" = Jan-Dec 2025 (NOT fiscal). paid 2689794.57 (16498) + refund rows
  -136842.75 (960), non-QA, orders table, all statuses.

## Order count FY2025 — CONFIRMED: 16589 (first try)
  paid, non-QA, orders table, created_at >= '2025-04-01' AND < '2026-04-01'. Fiscal + order-count rules both solid.

## Net revenue calendar Q4 2023 (Oct-Dec 2023) — CONFIRMED: 644055.55 (first try)
  legacy_orders cents/100, non-QA, created_at >= '2023-10-01' AND < '2024-01-01' (3841 rows).
  "Last quarter of calendar 2023" = Oct-Dec calendar, not fiscal. Pre-2024 rule verified 4x.

## Net revenue Home category, Q1 FY2026 — CONFIRMED: 67308.93 (first try)
  Q1 FY2026 = 2026-04-01..2026-06-30. orders JOIN products, category='Home', non-QA, all statuses.
  paid 70945.63 (657) + refund rows -3636.7 (47). Category net rule verified 2x; just run it.

## Active customers 2026-06-30 — CONFIRMED: 1123 (first try). Active rule verified on 5 dates; just run it.

## Net revenue FY2023 (spans legacy + orders) — CONFIRMED: 2235442.48 (first try)
  FY2023 = 2023-04-01..2024-03-31. legacy_orders cents/100 non-QA Apr-Dec 2023 = 1615494.36
  + orders (all statuses, non-QA) Jan-Mar 2024 = 619948.12. Combining sources across 2023/2024 verified.

## Net revenue Q2 FY2024 — CONFIRMED: 610460.80 (first try)
  Q2 FY2024 = 2024-07-01..2024-09-30. paid 648048.35 (3881) + refund rows -37587.55 (242), non-QA, orders, all statuses.

## Order count Jun 2026 — CONFIRMED: 1263 (first try)
  paid, non-QA, orders table. Data runs through 2026-06-30 23:58 (full month). Order-count rule verified 5x; just run it.

## Net revenue Mar 2026 — CONFIRMED: 199774.98 (first try)
  paid 212971.85 (1265) + refund rows -13196.87 (81), non-QA, orders table. Monthly net rule verified 5x; just run it.

## Distinct customers ordering in FY2025 — CONFIRMED: 1901 (first try)
  COUNT(DISTINCT customer_id), paid, non-QA, orders, created_at >= '2025-04-01' AND < '2026-04-01'.
  Distinct-customer rule verified 3x (2023, 2024, FY2025); just run it.

## Net revenue Q3 FY2025 — CONFIRMED: 798912.66 (first try)
  Q3 FY2025 = 2025-10-01..2025-12-31. paid 838215.38 (5174) + refund rows -39302.72 (293), non-QA, orders, all statuses.

## Active customers 2024-06-30 — CONFIRMED: 1112 (first try). Active rule verified on 6 dates; just run it.

## Net revenue Jul 2023 — CONFIRMED: 169997.60 (first try)
  legacy_orders cents/100, non-QA, LIKE '2023-07%' (999 rows). Pre-2024 monthly rule verified 5x; just run it.

## AOV FY2024 — CONFIRMED: 163.11 (first try)
  FY2024 = 2024-04-01..2025-03-31. paid, non-QA, orders, 16511 orders, sum 2693183.43. AOV rule verified 4x; just run it.

## Net revenue Books category, FY2024 — CONFIRMED: 101909.89 (first try)
  FY2024 = 2024-04-01..2025-03-31. orders JOIN products, category='Books', non-QA, all statuses.
  paid 106179.06 (2722) + refund rows -4269.17 (139). Category net rule verified 3x; just run it.

## Net revenue Q4 FY2023 — CONFIRMED: 619948.12 (first try)
  Q4 FY2023 = 2024-01-01..2024-03-31 (orders table only). paid 646065.74 (3943) + refund rows -26117.62 (210), non-QA, all statuses.
