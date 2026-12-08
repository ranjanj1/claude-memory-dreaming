# Metric recipes (all CONFIRMED by grader)
Shared filter: `JOIN customers c ON c.id=o.customer_id WHERE c.email NOT LIKE '%@qa.ourshop.com'`
Month filter: `o.created_at LIKE 'YYYY-MM%'`. Year filter: `LIKE 'YYYY%'`. All dates are clean 'YYYY-MM-DD HH:MM:SS'.

## Order count (2024+)  [confirmed 3x]
select count(*) from orders o join customers c on c.id=o.customer_id
where o.status='paid' and c.email not like '%@qa.ourshop.com' and o.created_at like '2025-11%';

## Customers who placed >=1 order in a period  [confirmed]
count(distinct o.customer_id) with the same filters as order count.

## Net revenue, 2024+  [confirmed 4x]
select round(sum(o.amount),2) from orders o join customers c on c.id=o.customer_id
where c.email not like '%@qa.ourshop.com' and o.created_at like '2025-09%';   -- no status filter
(Refund rows are dated when the refund happened, so they reduce the month of the refund, not the month of the original sale.)

## Net revenue, pre-2024  [confirmed 2x]
select sum(l.amount)/100.0 from legacy_orders l join customers c on c.id=l.customer_id
where c.email not like '%@qa.ourshop.com' and l.created_at like '2023-05%';

## Average order value (AOV)  [confirmed 2x]
avg(o.amount) over status='paid', non-QA orders in the period. Do not subtract refunds. Round to 2 decimal places.

## Active customers on date D  [confirmed 3x]
select count(*) from (select o.customer_id from orders o join customers c on c.id=o.customer_id
  where o.status='paid' and c.email not like '%@qa.ourshop.com'
    and date(o.created_at)>date('D','-90 days') and date(o.created_at)<='D'
  group by o.customer_id having count(*)>=2);
(Unverified: if the 90-day window reaches back before 2024-01-01, legacy_orders rows would probably need to be added.)

## Unverified guesses for pre-2024 counts
Order count before 2024 is probably count(*) from legacy_orders with the non-QA filter. The grader has not checked this yet.

## Net revenue by product category  [confirmed 1x]
Same as net revenue, plus `JOIN products p ON p.id=o.product_id AND p.category='Electronics'`.
Refund rows carry the product_id of the original sale, so they reduce that category. There are 6 clean categories
(Books, Electronics, Garden, Home, Sports, Toys; 10 products each) and no orphan product_ids.
