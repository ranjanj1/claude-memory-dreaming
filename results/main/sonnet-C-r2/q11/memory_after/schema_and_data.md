# Schema and data facts (all checked in sessions q01–q10)

## Tables
- meta(key,value): snapshot_date = 2026-06-30 (use as "today").
- customers(id,name,email,country,signup_date): 2000 rows; 99 QA (@qa.ourshop.com) -> 1901 real.
  - signup_date UNRELIABLE: 632 non-QA customers (4659 orders) have orders before signup_date.
    Range 2021-06-02..2025-07-09. Filtering on it gave wrong active-customer counts.
- products(id,name,category,price): 60 rows.
- orders(id,customer_id,product_id,quantity,amount REAL,status,created_at): 49036 rows,
  2024-01-01..2026-06-30. created_at always 'YYYY-MM-DD HH:MM:SS'. No duplicate rows, no
  same customer+timestamp duplicates, no orphan customer_ids, no NULL/<=0 paid amounts.
  - status: 'paid' 46366 | 'refund' 2670 (amount negative, -1023.81..-4.50).
  - A refund row usually mirrors a paid order at id-1 (same customer/product, amount = -paid):
    1861 of 2670.
- refunds(id,order_id,amount>0,refunded_at): 1576 rows, order_id -> paid order in orders.
- legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at): 28319 rows,
  2022-01-01..2023-12-31. amount = quantity*price*100 exactly (CENTS). No status column.
  Clean dates, no dup rows, all customer_ids valid. Includes QA customers (1723 QA orders in 2023).
  Gross /100: 2022 all-customers 2417281.78; 2023 all 2396694.66, non-QA 2100425.36.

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
