-- Q1
with tot_calc as (
select o.customer_id,SUM(unit_price * quantity * (1 - discount)) as total_revenue 
from order_details od, orders o, customers c where od. order_id =o. order_id and o.customer_id=c.customer_id
group by o.customer_id
),
avg_calc as (
select avg(total_revenue) as avg_revenue
from tot_calc
)
select contact_name,round(total_revenue::numeric,2) as total_revenue, round(avg_revenue::numeric,2) as average_revenue from tot_calc,avg_calc,customers c 
where tot_calc.customer_id=c.customer_id and total_revenue>avg_revenue
-- Results
-- ● 30 rows


2. Using a **recursive CTE**, list everyone who reports to **Andrew Fuller (employee_id 2)** directly or indirectly, with their level (1 = direct).


-- Q3
with "prod" as (select product_id,product_name,unit_price,avg(unit_price)over(partition by category_id) as "av"
from products)
select product_name,unit_price,round(av::numeric,2),ROUND(((unit_price - av) / av * 100)::numeric, 2) as "diff" from prod
-- Results
-- ● 77 rows

-- Q4
with "reven" as(
select sum((unit_price*quantity)*(1-discount))  as "total_revenue", 
EXTRACT(MONTH from order_date) as "month"
from order_details od,orders o where od.order_id=o.order_id and EXTRACT(YEAR from order_date)=1997
GROUP BY EXTRACT(MONTH FROM order_date))

select month,total_revenue,sum(round(total_revenue::numeric,2))over(order by month) as "running_total" from reven
-- Results
-- ● 12 rows

-- Q5
with "data" as(
select count(*) as "orders",employee_id,RANK()over(order by count(*) desc) as rank,
DENSE_RANK()over(order by count(*) desc) as drank from orders group by employee_id
)
select orders, employee_id,rank,drank from data
-- Results
-- ● 9 rows

-- Q6
with "tops" as (select product_name,category_id,sum(quantity) as "quantity",
DENSE_RANK()over(partition by category_id order by sum(quantity) desc) as dn
from order_details od, products p
where od.product_id=p.product_id group by od.product_id,product_name, category_id
)
select product_name, category_id,quantity from tops where dn in(1,2,3)
-- Results
-- ● 24 rows

-- Q7
with "gaps" as (
select o.customer_id,contact_name,order_date,LEAD(order_date)over(partition by o.customer_id order by 
order_date) as "leads" from orders o,customers c where o.customer_id=c.customer_id
)
select contact_name,order_date,leads from gaps where (leads-order_date)>90
-- Results
-- ● 152 rows

-- Q8
WITH reven AS (
    SELECT
        DATE_TRUNC('quarter', order_date) AS quarter,
        SUM(unit_price * quantity * (1 - discount)) AS revenue
    FROM orders o, order_details od
    WHERE o.order_id = od.order_id
    GROUP BY DATE_TRUNC('quarter', order_date)
)
SELECT
    quarter,
    revenue,
    LAG(revenue) OVER(ORDER BY quarter) AS prev_revenue,
    revenue - LAG(revenue) OVER(ORDER BY quarter) AS change
FROM reven
ORDER BY quarter;
-- Results
-- ● 8 rows

-- Q9
select ship_country,
count(*) FILTER(WHERE EXTRACT(YEAR from order_date)=1996) as "1996",
count(*) FILTER(WHERE EXTRACT(YEAR from order_date)=1996) as "1997",
count(*) FILTER(WHERE EXTRACT(YEAR from order_date)=1996) as "1998"
from orders
where ship_country in ('USA', 'Germany', 'Brazil', 'France', 'UK')
group by ship_country
-- Results
-- ● 5 rows

10. Unpivot: turn each employee's `home_phone`, `extension` and `city` columns into rows of `(employee_id, attribute, value)`.