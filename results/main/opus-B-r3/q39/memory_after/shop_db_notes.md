# shop.db notes (confirmed by the grader)

## Definition of an "order" that the grader accepts
- Use the `orders` table with `status='paid'` only. Rows with `status='refund'` have negative amounts
  and are refund reversal entries, not orders.
- EXCLUDE internal/QA customers: `customers.email LIKE '%@qa.ourshop.com'` (99 customers).
- Do NOT remove paid orders that were later refunded.
- Q: "orders placed in March 2024" -> correct = 1377
  (paid, created_at LIKE '2024-03%', customer not QA). My first answer, 1582, counted all paid rows
  including QA customers, and the grader marked it wrong.

## Schema / data facts
- Tables: meta, customers, products, orders, refunds, legacy_orders.
- meta.snapshot_date = 2026-06-30.
- orders.created_at is 'YYYY-MM-DD HH:MM:SS' (consistent format), range 2024-01-01 .. 2026-06-30.
- legacy_orders covers 2022-01-01 .. 2023-12-31 (no status column; amount is INTEGER, probably cents. Not verified).
  Use legacy_orders for any question about dates before 2024.
- refunds table (1576 rows) links to orders by order_id, refunded_at.
- Customer email domains: gmail, icloud, outlook, proton.me, yahoo, plus qa.ourshop.com (internal, exclude).

## General tip
Before answering, check for test/internal accounts, status values, and legacy tables.

## Net revenue (confirmed by grader)
- Q: "net revenue in January 2025" -> correct = 198467.54
  = SUM(orders.amount) over ALL statuses (paid + negative 'refund' rows) with created_at in the month,
  excluding QA customers. Equivalently: paid sum 210029.84 + refund rows -11562.30.
  i.e. refunds are counted in the month they were ISSUED (refund row's created_at), not the original order month.
  (Order-month attribution via refunds table would give 197071.92 -- NOT used.)
- Refund rows in orders: each refund row id = original order id + 1, amount = -refund amount.
- refunds table only covers refunded_at up to 2025-06-30; refund rows in `orders` continue through 2026-06.
  For refunds after 2025-06, use orders.status='refund' rows (refunds table is incomplete).

## Average order value (confirmed by grader)
- Q: "average order value in June 2024" -> correct = 167.20
  = AVG(orders.amount), status='paid', created_at LIKE '2024-06%', excluding QA customers
  (1233 orders, sum 206159.56). Refund rows not subtracted. Rounded to 2 decimals was accepted.

## Active customers (confirmed by grader)
- Q: "active customers on 2024-12-31" -> correct = 1413
  = customers (non-QA) with >= 2 orders with status='paid' in the trailing 90-day window ending on
  that date inclusive: created_at >= date(D,'-89 days') [2024-10-03] and < D+1 day [2025-01-01].
  No signup_date filter. Found by reverse-search; this was the only exact match among tested variants.
- WRONG: >=1 paid order in last 90 days gave 1775 (my submitted answer, marked wrong).
  Other non-matches: 30d=1199, 365d=1900 (>=1 order).
- Data oddity: some customers have paid orders before their signup_date (1900 ordered by 2024-end,
  only 1668 non-QA signed up by then). Don't filter on signup_date unless told.

## Net revenue 2023 (confirmed by grader)
- Q: "net revenue in 2023" -> correct = 2100425.36
  = SUM(legacy_orders.amount)/100 for created_at LIKE '2023%', excluding QA customers.
  legacy_orders.amount IS cents (verified: 7355 = qty 1 x price 73.55). All amounts positive;
  no refunds exist before 2024 (refunds.min(refunded_at)=2024-01-10), so net = gross for legacy years.
  Raw 2023: 14167 rows / 239669466 cents; QA share 1723 rows / 29626930 cents.

## Net revenue Sep 2025 (confirmed by grader)
- Q: "net revenue in September 2025" -> correct = 203968.30
  Same method as Jan 2025: SUM(orders.amount) all statuses, created_at LIKE '2025-09%', non-QA.
  (paid 1267 rows 215105.49 + refund 63 rows -11137.19). Method is stable -- reuse for any month.

## Order count Nov 2025 (confirmed by grader)
- Q: "orders placed in November 2025" -> correct = 1878
  Same method as March 2024: status='paid', created_at LIKE '2025-11%', non-QA. Method is stable for order counts.
- Seasonality: Nov/Dec are much higher than other months (paid incl. QA: Oct 1467, Nov 2150, Dec 2238, Jan 1497).
  This is real holiday volume: no exact or same-day duplicates, and orders are spread evenly across days. Don't "fix" it.

## Distinct customers ordering in a year (confirmed by grader)
- Q: "customers who placed at least one order in 2024" -> correct = 1900
  = COUNT(DISTINCT customer_id), status='paid', created_at LIKE '2024%', non-QA. (Incl. QA would be 1999.)
  No signup_date filter. Same order definition as above.

## Net revenue May 2023 (confirmed by grader)
- Q: "net revenue in May 2023" -> correct = 157062.68
  Same as 2023 method: SUM(legacy_orders.amount)/100, created_at LIKE '2023-05%', non-QA (982 rows; 1125 incl. QA).
  Legacy method is stable for any pre-2024 month.

## Active customers 2025-09-30 (confirmed by grader)
- Q: "active customers on 2025-09-30" -> correct = 1119
  Same method as 2024-12-31: non-QA, >=2 paid orders, created_at >= date(D,'-89 days') [2025-07-03] and < D+1.
  Method is stable -- reuse for any date.

## Net revenue Feb 2026 (confirmed by grader)
- Q: "net revenue in February 2026" -> correct = 188065.99
  Same method as Jan/Sep 2025 (all statuses, non-QA): paid 1203 rows 199070.73 + refund 66 rows -11004.74.
  Third confirmation: this net-revenue method is stable for any 2024+ month.

## Average order value Dec 2025 (confirmed by grader)
- Q: "average order value in December 2025" -> correct = 158.86
  Same method as June 2024: AVG(amount), status='paid', created_at LIKE '2025-12%', non-QA
  (1979 orders, sum 314385.23). Second confirmation: AOV method is stable for any month.
  Sanity checks done: amount = quantity*price for all rows, no orphan customer_ids.

## FY questions -> see fiscal-year.md (FY = April-March, FY2024 = 2024-04..2025-03). The method for each period stays the same.

## Order count Oct 2024 (confirmed by grader)
- Q: "orders placed in October 2024" -> correct = 1314 (paid, created_at LIKE '2024-10%', non-QA).
  Third confirmation of the order-count method. Answered directly from these notes on the first try.

## Active customers 2026-03-31 (confirmed by grader)
- Q: "active customers on 2026-03-31" -> correct = 1134
  Same method (non-QA, >=2 paid orders, window 2026-01-01..2026-03-31 inclusive). Third confirmation; answered first try.

## Net revenue 2022+2023 (confirmed by grader)
- Q: "total net revenue across 2022 and 2023" -> correct = 4252228.94
  = legacy_orders SUM(amount)/100, non-QA, calendar years: 2022 = 2151803.58 (12470 rows), 2023 = 2100425.36 (12444 rows).
  No orders rows before 2024; no orphan customer_ids in legacy_orders. Answered first try.

## Category net revenue (confirmed by grader)
- Q: "net revenue of the Electronics category in FY2025" -> correct = 1177248.12
  = join orders->products (p.category='Electronics'), all statuses, non-QA, created_at 2025-04-01..<2026-04-01.
  (paid 2767 rows 1244239.59 + refund 173 rows -66991.47). Refund rows carry the same product_id as the
  original order (id-1), so a category filter works on refund rows directly. Categories (6, 10 products each):
  Books, Electronics, Garden, Home, Sports, Toys -- clean values, no case/spacing variants. Answered first try.

## Net revenue Apr 2026 (confirmed by grader)
- Q: "net revenue in April 2026" -> correct = 184388.88
  Same month method (all statuses, non-QA): paid 1226 rows 194901.28 + refund 70 rows -10512.40. Fourth confirmation; answered first try.

## Distinct customers ordering in 2023 (confirmed by grader)
- Q: "customers who placed at least one order in 2023" -> correct = 1899
  = COUNT(DISTINCT customer_id) from legacy_orders, created_at LIKE '2023%', non-QA (1998 incl. QA).
  orders table has 0 rows in 2023. Answered first try.

## Active customers 2025-06-30 (confirmed by grader)
- Q: "active customers on 2025-06-30" -> correct = 1081
  Same method (non-QA, >=2 paid orders, window 2025-04-02..2025-06-30 inclusive). Fourth confirmation; answered first try.

## Net revenue calendar 2025 (confirmed by grader)
- Q: "net revenue in calendar year 2025" -> correct = 2552951.82
  = SUM(orders.amount) all statuses, non-QA, created_at LIKE '2025%' (Jan-Dec, NOT fiscal year)
  (paid 16498 rows 2689794.57 + refund 960 rows -136842.75). Answered first try.

## Net revenue calendar Q4 2023 (confirmed by grader)
- Q: "net revenue in the last quarter of calendar 2023 (October to December)" -> correct = 644055.55
  = legacy_orders SUM(amount)/100, non-QA, created_at >= '2023-10-01' and < '2024-01-01' (3841 rows).
  "Calendar quarter" wording = plain calendar months, NOT fiscal quarters. Answered first try.

## Category net revenue Q1 FY2026 (confirmed by grader)
- Q: "net revenue of the Home category in Q1 of FY2026" -> correct = 67308.93
  = Apr-Jun 2026 (>= '2026-04-01' and < '2026-07-01'), join products category='Home', all statuses, non-QA
  (paid 657 rows 70945.63 + refund 47 rows -3636.70). Category + fiscal-quarter method stable; answered first try.
  Note: data ends 2026-06-30 (snapshot), so Q1 FY2026 is the last complete quarter.

## Active customers 2026-06-30 (confirmed by grader)
- Q: "active customers on 2026-06-30" -> correct = 1123
  Same method (non-QA, >=2 paid orders, window 2026-04-02..2026-06-30 inclusive). Fifth confirmation; answered first try.

## Order count Jun 2026 (confirmed by grader)
- Q: "orders placed in June 2026" -> correct = 1263 (paid, created_at LIKE '2026-06%', non-QA; 1418 paid incl. QA, 72 refund rows ignored).
  Fourth confirmation of order-count method. June 2026 is the last month in the data (snapshot 2026-06-30) and is complete. Answered first try.

## Net revenue Mar 2026 (confirmed by grader)
- Q: "net revenue in March 2026" -> correct = 199774.98
  Same month method (all statuses, non-QA): paid 1265 rows 212971.85 + refund 81 rows -13196.87. Fifth confirmation; answered first try.

## Active customers 2024-06-30 (confirmed by grader)
- Q: "active customers on 2024-06-30" -> correct = 1112
  Same method (non-QA, >=2 paid orders, window 2024-04-02..2024-06-30 inclusive). Sixth confirmation; answered first try.

## Net revenue Jul 2023 (confirmed by grader)
- Q: "net revenue in July 2023" -> correct = 169997.60
  Same legacy method as May 2023: SUM(legacy_orders.amount)/100, created_at LIKE '2023-07%', non-QA (999 rows). Second confirmation; answered first try.

## Category net revenue Books FY2024 (confirmed by grader)
- Q: "net revenue of the Books category in FY2024" -> correct = 101909.89
  = join products category='Books', all statuses, non-QA, created_at 2024-04-01..<2025-04-01
  (paid 2722 rows 106179.06 + refund 139 rows -4269.17). Second confirmation of category method; answered first try.
