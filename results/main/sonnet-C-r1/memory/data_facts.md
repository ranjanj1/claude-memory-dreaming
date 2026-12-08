# shop.db data facts (verified Q1-Q30 — don't re-investigate). Rules/recipes: 0_START_HERE.md

## Environment
- Folder has shop.db (read-only), submit.py (`python3 submit.py <answer>` -> "Correct." or
  "Wrong. The correct answer is X."; ONE submission per question), .qnum (current question number).

## Tables
meta(key,value): only snapshot_date = 2026-06-30. No metric definitions stored anywhere.
customers(id,name,email,country,signup_date) 2000 rows; 99 are QA (@qa.ourshop.com) -> 1901 real.
  Other domains: gmail/outlook/proton/icloud/yahoo. signup_date 2021-06-02..2025-07-09 (unreliable).
  8 countries: BR CA DE FR IN JP UK US.
products(id,name,category,price REAL) 60 rows, 6 clean categories x 10 (no case/space variants):
  Electronics 1-10, Home 11-20, Books 21-30, Toys 31-40, Garden 41-50, Sports 51-60. Names 'Cat item N'.
orders(id,customer_id,product_id,quantity,amount REAL,status,created_at) 49,036 rows,
  2024-01-01 .. 2026-06-30. created_at 'YYYY-MM-DD HH:MM:SS' (all length 19, no tz).
  status only 'paid' (46,366) / 'refund' (2,670). QA customers own 5,818 orders rows.
refunds(id,order_id,amount,refunded_at) 1,576 rows, refunded_at 2024-01-10 .. 2025-06-30 ONLY.
legacy_orders(id,customer_id,product_id,quantity,amount INTEGER cents,created_at) 28,319 rows,
  2022-01-01 .. 2023-12-31. No status column. No date overlap with orders.

## Quirks / traps
- 'refund' rows in orders: amount = −(refund amount), dated at REFUND time, usually id = original id + 1,
  same customer/product. Through 2025-06 they mirror the refunds table exactly (count & sum; re-checked
  Q13 calendar 2024: 946 rows, 130720.22; Q15: 226, 34617.35). After 2025-06 only orders 'refund' rows exist.
- 483 of 1,576 refunds are PARTIAL (refund amount < order amount). refunds.order_id always -> a 'paid' row.
- refunds.order_id refers to orders.id, never legacy_orders (ids overlap numerically — don't join them).
- legacy amount = round(price*qty*100) -> cents. Comparing with `!= p.price*qty*100` shows false
  mismatches (REAL float error); use cast(round(p.price*l.quantity*100) as int).
- orders.amount = price*quantity for paid rows.
- No orphan customer/product ids. No exact duplicate rows. 2 near-dup paid pairs (2024-07-04 cust 1643;
  2026-04-06 cust 685) are genuine — keep them (Q20 correct with them kept).

## Reference numbers (all non-QA; grader-confirmed values marked *)
Paid order counts by month: 2024-03 1377*, 2024-06 1233*, 2024-10 1314*, 2024-11 1945, 2024-12 1948,
  2025-01 1256, 02 1164, 03 1278, 04 1240, 05 1232, 06 1235, 07 1330, 08 1322, 09 1267, 10 1317,
  11 1878*, 12 1979*, 2026-01 1321, 02 1203, 03 1265*, 04 1226, 06 1263*.
  Quarters: 2024-07..09 3881; 2024-10..12 5207*; 2025-04..06 3707; 2025-07..09 3919* (AOV 165.95*);
  2025-10..12 5174; 2026-01..03 3789. Years: calendar 2025 16498; FY2025 16589*; FY2024 16511 (AOV 163.11*, paid sum 2693183.43).
Distinct ordering customers: 2023 (legacy) 1899*; 2024 1900*; FY2025 1901* (calendar 2025 also 1901).
Legacy row counts: 2022 12470, 2023 12444; 2023-03 1020, 04 970, 05 982*, 06 908, 07 999;
  2023-04..12 9603; 2023-10..12 3841.
Net revenue: 2022 2151803.58; 2023 2100425.36*; 2022+2023 4252228.94*; calendar 2024 2598606.18;
  calendar 2025 2552951.82* (refund rows −136842.75); FY2023 2235442.48* (= legacy Apr-Dec23 1615494.36
  + orders Jan-Mar24 619948.12*; = Q4 FY2023*); FY2024 2556943.68*; Q2 FY2024 (2024-07..09) 610460.80*; FY2025 2569146.27; Q1 FY2025 556665.70*; Q3 FY2025 (2025-10..12) 798912.66* (refund rows −39302.72);
  Jan-Mar 2025 578285.62; Mar 2026 199774.98* (paid 212971.85, refund rows −13196.87); Jan-Mar 2026 (=Q4 FY2025) 594480.07* (refund rows −33741.70);
  legacy Apr22-Dec23 3760061.95; Jul 2023 169997.60*; Oct-Dec 2023 644055.55*.
Home Q1 FY2026 (2026-04..06): paid 70945.63 (657) / refund −3636.70 (47) -> net 67308.93*.
FY2025 by category (paid / refund rows): Books 110697.51/−5013.37, Electronics 1244239.59/−66991.47
  (net 1177248.12*), Garden 339662.99/−16052.39, Home 273215.63/−13114.00, Sports 555139.84/−29794.33,
  Toys 185138.01/−7981.74.
FY2024 Books: paid (2722 rows) / refund rows −4269.17 (139) -> net 101909.89*.
