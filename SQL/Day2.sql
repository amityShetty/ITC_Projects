-- Q1
select order_id,order_date,company_name,concat(first_name,' ',last_name) as employee_name from orders,customers,employees 
where 
employees.employee_id=orders.employee_id and  
customers.customer_id=orders.customer_id and
to_char(order_date,'Mon YYYY')='Dec 1997'
-- Results
-- ● 48 rows

-- Q2
select product_name,category_name,company_name from products p,categories c,suppliers s where
p.category_id=c.category_id and s.supplier_id=p.supplier_id order by category_name,product_name
-- Results
-- ● 77 rows

-- Q3
select company_name,SUM(unit_price * quantity * (1 - discount)) as total_revenue from 
shippers s,order_details od,orders o
where od.order_id=o.order_id and o.ship_via=s.shipper_id group by company_name
order by total_revenue desc
-- Results
-- ● 3 rows

-- Q4
select c.* from customers c LEFT JOIN orders o on o.customer_id=c.customer_id
WHERE o.order_id IS NULL;
-- Results
-- ● 2 rows

-- Q5
select c.customer_id,contact_name,count(o.order_id) from customers c left join orders  o on c.customer_id=o.customer_id and 
EXTRACT(YEAR FROM order_date)=1998 group by c.customer_id,contact_name
-- Results
-- ● 91 rows

-- Q6
select concat(e.first_name,' ',e.last_name) as employee_name,coalesce(m.first_name || '' || m.last_name,'Boss') AS manager_name, coalesce(m.title,'Boss') as manager_title from
employees e left join employees m
on e.reports_to=m.employee_id 
-- Results
-- ● 9 rows

-- Q7
select concat(m.first_name,' ',m.last_name) as manager_name, count(*) as "no. of reporters" from employees e,employees m
where e.reports_to=m.employee_id group by m.employee_id
-- Results
-- ● 2 rows

-- Q8
select p1.product_name as product_1, p2.product_name as product_2 from products p1,products p2
where p1.supplier_id=p2.supplier_id and p1.product_id<p2.product_id
-- Results
-- ● 80 rows

-- Q9(complete AI solution :-)
SELECT
    c.category_name,
    y.year,
    COALESCE(SUM(od.unit_price * od.quantity * (1 - od.discount)), 0) AS revenue
FROM categories c
CROSS JOIN generate_series(1996, 1998) AS y(year)
LEFT JOIN (
    products p
    JOIN order_details od ON p.product_id = od.product_id
    JOIN orders o ON od.order_id = o.order_id
)
ON c.category_id = p.category_id
AND y.year = EXTRACT(YEAR FROM o.order_date)
GROUP BY c.category_id, c.category_name, y.year
ORDER BY c.category_name, y.year;

-- Results
-- ● 24 rows

-- Q10
SELECT city, country FROM customers
UNION
SELECT city, country FROM suppliers;
-- Results
-- ● 93 rows

-- Q11
select distinct city from customers where city in( select city from suppliers)
-- Results
-- ● 5 rows

-- Q12
select product_name from products where unit_price> (select avg(unit_price) from products)
-- Results
-- ● 25 rows

-- Q13
select product_name from products p1 where unit_price>(select avg(unit_price) from products p2 where p1.category_id=p2.category_id)
-- Results
-- ● 27 rows

-- Q14
select contact_name from customers c where EXISTS(select 1 from order_details od, orders o, products p where
p.product_id=od.product_id and o.order_id=od.order_id and o.customer_id=c.customer_id and p.product_name='Chai')
-- Results
-- ● 31 rows

-- Q15
select contact_name from customers c where NOT EXISTS(select 1 from orders o, order_details od, categories ct,products p 
where
c.customer_id=o.customer_id and od.order_id=o.order_id and ct.category_id=p.category_id and p.product_id=od.product_id and 
ct.category_name ='Beverages')
-- Results
-- ● 8 rows

-- Q16
with "tot_val" as(
   select order_id,SUM(unit_price * quantity * (1 - discount)) AS total_value
   from order_details group by order_id
),
"sec_value" as (select avg(total_value) as "average" from tot_val)
select order_id,total_value from tot_val,sec_value where total_value>average
-- Results
-- ● 282 rows

-- Q17
SELECT DISTINCT ON (o.employee_id)
    o.employee_id,
    o.order_id,
    SUM(od.unit_price * od.quantity * (1 - od.discount)) AS order_value
FROM orders o, order_details od
WHERE o.order_id = od.order_id
GROUP BY o.employee_id, o.order_id
ORDER BY o.employee_id, order_value DESC, o.order_id;
-- Results
-- ● 9 rows

-- Q18
-- Thats because the condition NOT IN is given. and another possibility is if the subquery
-- return NULL values along with other customer_ids then the where condition when processing NULL 
-- gives evaluates it as UNKNOWN as a result one might get zero recodrs.

-- 2 safe alternatives would be NOT EXISTS and LEFT JOIN with IS NULL
