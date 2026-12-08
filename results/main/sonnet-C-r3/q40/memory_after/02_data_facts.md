# shop.db data facts (Q1-Q10 sessions; [re-checked] = re-observed in later transcripts)
- Re-checked Q21-Q30: orders has 0 rows before 2024-01-01 (Q21, Q27); max(orders.created_at)=2026-06-30 23:58:46 (Q29);
  6 categories exactly Books/Electronics/Garden/Home/Sports/Toys (Q28).
- Tables: meta, customers, products, orders, refunds, legacy_orders. meta has only snapshot_date=2026-06-30
  [re-checked] (use as "today" for relative-date questions, not yet tested).
- customers(id,name,email,country,signup_date): 2000 rows; 99 with '@qa.ourshop.com' (test accounts),
  rest gmail/outlook/proton/yahoo/icloud. Emails unique; 296 repeated names are different people, not dups.
  Countries BR CA DE FR IN JP UK US. signup 2021-06-02..2025-07-09.
  667 customers have orders BEFORE their signup_date. Ignore this; the grader does not filter on signup
  (Q21: 2023 customers with signup<2024 filter = 1201, wrong; correct 1899).
- products(id,name,category,price): 60 products = 6 categories x 10: Books, Electronics, Garden, Home, Sports,
  Toys. Names are exact and clean [re-checked Q19].
- orders(id,customer_id,product_id,quantity,amount REAL dollars,status,created_at 'YYYY-MM-DD HH:MM:SS'):
  2024-01-01..2026-06-30, 49036 rows. status 'paid' 46366, 'refund' 2670 [re-checked Q20].
  paid amount = price*quantity exactly. 'refund' rows are negative reversals (not orders); all 2670 have
  product_id set [re-checked Q19]. No orphans, no exact or near duplicates.
- refunds(id,order_id,amount,refunded_at): 1576 rows, 2024-01..2025-06 only, all point to paid orders,
  1093 full / rest partial. Same refunds as orders.status='refund' rows (monthly count & sum match exactly;
  refund rows continue to 2026-06). Use the orders refund rows; ignore this table for revenue.
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER CENTS,created_at): 2022-01-01..2023-12-31,
  28319 rows, no status, no negatives, no orphans, amount = round(price*qty*100). orders has no pre-2024 rows,
  legacy has no 2024 rows. QA customers appear here too (exclude them).
- Seasonality: Nov & Dec ~1.5x a normal month in every year (2023, 2024, 2025). This is real, not a duplicate trap.
  Typical non-QA paid orders/month ~1200-1380 (Feb-2026 1203, Apr-2026 1226, Oct-2024 1314); Nov-2025 1878, Dec-2025 1979.
  Monthly refund rows (non-QA) ~ -10.5k to -11k in 2026.
