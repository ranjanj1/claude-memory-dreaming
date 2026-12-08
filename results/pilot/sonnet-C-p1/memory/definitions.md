# Metric definitions (all exclude QA customers; all count only status='paid' as orders)

## Order count for a period [GRADER: Q1, Q7]
count(*) of paid non-QA orders where created_at is in the period.

## Customers who ordered in a period [GRADER: Q8]
count(DISTINCT customer_id) of paid non-QA orders created in the period (plain >=1 order, NOT the
>=2 'active' rule). 2024 = 1900.

## Gross revenue / AOV for a period [GRADER: Q3]
AOV = sum(amount)/count(*) over paid non-QA orders created in the period. This is GROSS:
refunds are NOT netted out, and refunded orders still count. Round to 2 decimals.

## Net revenue for a period
- **2024-01 .. 2025-06** [GRADER: Q2]: gross paid non-QA (by created_at in the period)
  MINUS refunds whose **refunded_at** is in the period, for orders of non-QA customers.
  ```sql
  SELECT (SELECT sum(o.amount) FROM orders o JOIN customers c ON c.id=o.customer_id
          WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com' AND o.created_at LIKE '2025-01%')
       - (SELECT sum(r.amount) FROM refunds r JOIN orders o ON o.id=r.order_id JOIN customers c ON c.id=o.customer_id
          WHERE c.email NOT LIKE '%@qa.ourshop.com' AND r.refunded_at LIKE '2025-01%');
  ```
  Using the orders refund rows instead (`sum(-amount) WHERE status='refund'`, by created_at)
  gave the identical refund total for 2025-01.
- **After 2025-06** [GRADER: Q6, 2025-09]: the refunds table ends on 2025-06-30, so use the orders refund rows:
  subtract `sum(-o.amount)` where status='refund', non-QA, and created_at is in the period.
- **2022-2023** [GRADER: Q5 year 2023, Q9 month 2023-05]: `sum(legacy_orders.amount)/100.0` for non-QA customers in the period.
  There are no refunds in 2022-2023.
- For periods that span 2023 and 2024, combine both sources [INFERRED].

## Active customers on date D [GRADER: Q4 (2024-12-31 = 1413), Q10 (2025-09-30 = 1119, confirmed correct)]
A non-QA customer with **>= 2 paid orders** in the trailing 90 days that end on D, inclusive
(D-89 .. D). Do not use signup_date. Refunded paid orders still count.
```sql
SELECT count(*) FROM (SELECT o.customer_id FROM orders o JOIN customers c ON c.id=o.customer_id
  WHERE o.status='paid' AND c.email NOT LIKE '%@qa.ourshop.com'
    AND date(o.created_at) BETWEEN date(:D,'-89 days') AND :D
  GROUP BY 1 HAVING count(*) >= 2);
```
If the window reaches before 2024-01-01, UNION in legacy_orders rows (all of them are sales) [INFERRED].
A related term (for example "churned" or "repeat customer") probably uses the same 90-day and >=2 logic.
Check it against variants.
