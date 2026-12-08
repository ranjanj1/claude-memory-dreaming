# shop.db notes (built up across sessions) — READ FULLY BEFORE ANSWERING

## GRADER-CONFIRMED RULES (verified against grader feedback)
1. EXCLUDE TEST CUSTOMERS: customers whose email ends in '@qa.ourshop.com' (99 customers) are internal QA/test
   accounts. Their orders must be excluded from every metric.
     filter: JOIN customers c ON c.id=o.customer_id WHERE c.email NOT LIKE '%@qa.ourshop.com'
2. EXCLUDE status='refund' rows from order counts (they are negative-amount reversal entries, not orders).
3. Paid orders that were later refunded (in refunds table) STILL COUNT as placed orders.
   => "orders placed in month X" = status='paid' AND non-QA customer AND created_at in month.
   Confirmed: March 2024 = 1377. (Wrong answers: 1582 = forgot QA filter; 1303 = also dropped refunded orders.)

4. NET REVENUE for month X = SUM(amount) over orders with status IN ('paid','refund'), non-QA, created_at in X
   (refund rows are negative; do NOT also subtract refunds table). Confirmed: Jan 2025 = 198467.54.

5. AVERAGE ORDER VALUE for month X = AVG(amount) over status='paid', non-QA, created_at in X
   (gross; do NOT net out refund rows; refunded orders still included). Confirmed: June 2024 = 167.20
   (1233 orders, sum 206159.56). Rejected alts: net/orders = 161.68; incl QA = 165.12.

## Schema / data facts
- meta: snapshot_date = 2026-06-30
- orders (49036 rows): 2024-01-01 .. 2026-06-30. created_at 'YYYY-MM-DD HH:MM:SS' (all len 19, no tz; use as-is).
  - status: 'paid' (46366) and 'refund' (2670).
  - 'refund' rows have NEGATIVE amount and mostly mirror an earlier paid order (same cust/product/qty, amount = -paid).
- refunds table (1576): order_id -> orders.id, all point at 'paid' orders. (Separate from 'refund' status rows.)
  VERIFIED: refunds table is a DUPLICATE of the status='refund' rows for 2024-01..2025-06 (same monthly counts,
  every refunds row matches a refund row by cust/product/-amount; timestamps differ slightly). refunds table stops
  at 2025-06-30, refund rows continue to 2026-06. => use the negative 'refund' rows only; NEVER add both.
  Refund rows are dated at refund time (not original order date).
- legacy_orders (28319): 2022-01-01 .. 2023-12-31, amount is INTEGER (likely cents — products.price*qty*100?;
  verify). No date overlap with orders. For 2022-2023 questions use legacy_orders (still apply QA filter).
- products: 60 rows; orders.amount == price*quantity for March 2024 paid orders.
- No exact duplicates, no orphan customer_ids. Other email domains: gmail/outlook/proton/icloud/yahoo (normal).

## Question log
- "How many orders were placed in March 2024?" -> correct 1377 (I submitted 1582, wrong — missed QA filter).
- "What was our net revenue in January 2025?" -> submitted 198467.54 = paid 210029.84 + refund rows -11562.30
  (non-QA, both by created_at in month). Alternative considered: subtract refunds of orders PLACED in Jan
  (12957.92) -> 197071.92. Gross incl. QA etc not checked. GRADER: CORRECT.
- "What was the average order value in June 2024?" -> submitted 167.20 (rule 5). GRADER: CORRECT.
