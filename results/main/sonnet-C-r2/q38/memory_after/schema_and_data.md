# Schema and data facts (checked q01–q10; re-confirmed by q11–q30, none contradicted)
Tables: customers, products, orders, refunds, legacy_orders, meta (no FY/config table).

## Tables
- meta(key,value): snapshot_date = 2026-06-30 (use as "today").
- customers(id,name,email,country,signup_date): 2000 rows; 99 QA (@qa.ourshop.com) -> 1901 real.
  - signup_date UNRELIABLE: 632 non-QA customers (4659 orders) have orders before signup_date.
    Range 2021-06-02..2025-07-09. Filtering on it gave wrong active-customer counts.
- products(id,name,category,price): 60 rows; 6 clean categories (Books, Electronics, Garden,
  Home, Sports, Toys) x 10 products. No orders with missing/orphan product_id (q19).
- orders(id,customer_id,product_id,quantity,amount REAL,status,created_at): 49036 rows,
  2024-01-01..2026-06-30. created_at always 'YYYY-MM-DD HH:MM:SS'. No duplicate rows, no
  same customer+timestamp duplicates, no orphan customer_ids, no NULL/<=0 paid amounts.
  - status: 'paid' 46366 | 'refund' 2670 (amount negative, -1023.81..-4.50).
  - A refund row usually mirrors a paid order at id-1 (same customer/product, amount = -paid):
    1861 of 2670. Where it mirrors, product_id always matches (0 mismatches, q19), so
    category/product filters apply to refund rows directly.
- refunds(id,order_id,amount>0,refunded_at): 1576 rows, order_id -> paid order in orders.
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at): 28319 rows,
  2022-01-01..2023-12-31. amount = quantity*price*100 exactly (CENTS). No status column.
  Clean dates, no dup rows, all customer_ids valid. Includes QA customers (1723 QA orders in 2023).
  Rows: 2022 14152, 2023 14167. Gross /100: 2022 all 2417281.78, non-QA 2151803.58;
  2023 all 2396694.66, non-QA 2100425.36 (both non-QA figures graded correct).
  2023 distinct customers: non-QA 1899 (graded q21), incl QA 1998. Oct-Dec 2023: 3841 non-QA
  rows / 644055.55 (graded q27); 4400 rows / 737160.01 incl QA. Apr-Dec 2023 non-QA 1615494.36.
- orders max created_at = 2026-06-30 23:58:46 (data runs right up to snapshot day).
  Jan-Mar 2024 non-QA: net 619948.12, paid-only 646065.74 (q30 used net).

## Refund sources (resolved)
- refunds table covers only up to 2025-06-30. orders 'refund' rows cover 2024..2026-06.
- Where both exist they agree: 2024 count 1075 / sum 149268.89 in both; Jan 2025 non-QA
  77 / 11562.30 in both (refunded_at is same day-ish as refund row created_at, not identical).
- orders refund rows by year: 2024 1075, 2025 1088, 2026 507. QA share: 312 of 2670.
- => Use orders status='refund' rows as the authoritative refund source.

## Numbers that were WRONG (don't repeat)
- Mar 2024 orders incl QA = 1582 (correct 1377). Paid non-QA minus refunded = 1303 (wrong).
- Active 2024-12-31 with >=1 order in 90d = 1775 (correct 1413); 30d=1199; 365d=1900.
- Net revenue Jan 2025 subtracting refunds of orders *placed* in month = 197071.92 (not used).
