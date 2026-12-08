# shop.db data facts (checked Q1-Q20; nothing contradicted by Q21-Q30)

## Tables
- meta: snapshot_date = 2026-06-30
- orders(id, customer_id, product_id, quantity, amount REAL, status, created_at):
  49036 rows. created_at is 'YYYY-MM-DD HH:MM:SS' text, 2024-01-01..2026-06-30. Status is only 'paid' or 'refund'.
  paid 46366, refund 2670. A refund row has a negative amount, usually id = paid id + 1, is dated when the
  refund happened, and has the same product_id as its paid order (0 mismatches, Q19).
  Paid amount = product price * quantity (0 mismatches across all of 2024, Q13). Max single amount is 1023.81.
- refunds(id, order_id, amount>0, refunded_at): 1576 rows, 2024-01-10..2025-06-30 ONLY. Don't use it.
  Its non-QA rows mirror the orders refund rows (2024: 946 rows / 130720.22 in both, Q13). refunds.id is its
  own sequence, not the orders refund-row id. The 1094 orders refund rows from 2025-07 onward have no entry here.
  Never subtract both sources, or refunds are counted twice.
- legacy_orders(id, customer_id, product_id, quantity, amount INTEGER cents, created_at):
  28319 rows, 2022-01-01..2023-12-31. No status, no negative rows, no duplicates. QA customers have 3405 rows.
  Non-QA: 2022 = 12470 rows, 2023 = 12444 rows (2023-04..12 = 9603, 2023-10..12 = 3841). 1899 distinct non-QA customers in 2023.
- customers(id, name, email, country, signup_date): 2000 rows, 99 QA (@qa.ourshop.com).
  signup_date (2021-06-02..2025-07-09) is often AFTER a customer's orders. Don't filter on it.
- products(id, category, price, ...): 60 products, 6 categories (Electronics, Home, Books, Toys, Garden, Sports), 10 each.

## Checks already done (don't redo them)
- No orphan customer_ids. No exact duplicate paid orders. One near-duplicate pair (ids 44765/44798, 2026-04-06,
  different times): count both, and the grader agreed (Q20).
- The Nov/Dec spike is real seasonality (Nov 2024 1945, Dec 2024 1948, Nov 2025 1878, Dec 2025 1979 paid non-QA).
  Other months have about 1200-1400. QA adds about 200-270 per month.
