# shop.db schema and data facts (all observed in transcripts)

Tables: meta(key,value) · customers(id,name,email,country,signup_date) · products(id,name,category,price)
orders(id,customer_id,product_id,quantity,amount REAL,status,created_at)
refunds(id,order_id,amount,refunded_at) · legacy_orders(id,customer_id,product_id,quantity,amount INTEGER,created_at)

- meta: snapshot_date = 2026-06-30.
- orders: 2024-01-01..2026-06-30, 49036 rows (46366 paid, 2670 refund). created_at always 'YYYY-MM-DD HH:MM:SS'.
  Refund rows: negative amount (-1023.81..-4.5), dated at refund time, carry original product_id.
  No orphan customer/product ids, no duplicate paid rows, paid amount = price*quantity (checked 2025-12).
- legacy_orders: 2022-01-01..2023-12-31, 28319 rows, amount in CENTS (7355 = price 73.55). Every row is a sale.
- refunds table: 1576 rows, 2024-01-10..2025-06-30 only; duplicates orders' refund rows -> never use it.
- customers: 2000; 99 QA (`@qa.ourshop.com`). Other domains gmail/icloud/outlook/proton.me/yahoo; 8 countries.
- signup_date is UNRELIABLE (5065 paid orders predate signup). Don't filter on it.
- products: 60, 6 categories x 10 (Books, Electronics, Garden, Home, Sports, Toys).
- Nov and Dec are ~50% higher than other months (seasonality, not an error).

## Reference: monthly net revenue, non-QA, all orders rows (q13 query; sanity-check, recompute before submitting)
2024: 01 202677.59 | 02 198631.48 | 03 218639.05 | 04 177783.73 | 05 195585.99 | 06 199355.83
      07 207197.16 | 08 200497.03 | 09 202766.61 | 10 207568.57 | 11 296649.04 | 12 291254.10
2025: 01 198467.54 | 02 181109.81 | 03 198708.27 | 04 187628.20 | 05 188347.19 | 06 180690.31
      07 204646.55 | 08 210472.99 | 09 203968.30 | 10 199508.42 | 11 302607.22 | 12 296797.02
2026: 01 206639.10 | 02 188065.99 | 03 199774.98 | 04 184388.88 | 05 208965.02 | 06 199197.15
Calendar 2024 total 2598606.18; FY2024 2556943.68.
Calendar 2025 total 2552951.82. Q1 2024 (Jan-Mar) 619948.12.
Legacy non-QA yearly: 2022 2151803.58, 2023 2100425.36. 2023-04..12 1615494.36; 2023 Oct-Dec 644055.55.

FY2025 by category, non-QA (paid / refund rows): Books 110697.51/-5013.37, Electronics 1244239.59/-66991.47,
Garden 339662.99/-16052.39, Home 273215.63/-13114.00, Sports 555139.84/-29794.33, Toys 185138.01/-7981.74.
