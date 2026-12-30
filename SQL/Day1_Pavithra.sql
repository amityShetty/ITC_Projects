-- Q1
SELECT  conrelid::regclass FROM pg_constraint WHERE contype = 'p' and  CARDINALITY(conkey) > 1 and connamespace='public'::regnamespace;
-- Results
-- ● 3 rows

-- Q2
SELECT conrelid::regclass AS table_name FROM pg_constraint WHERE contype = 'f' AND confrelid = 'products'::regclass;
-- Results
-- ● 1 rows

-- Q3 
-- `customers` → `orders`
Its a 1:M relationship, one customer can place many orders
--    - `orders` ↔ `products`
its a M:M relationship, one order for many products and one product can have many order
--    - `employees` → `employees`
its a self referencial 1:M relationship, one manager can manage a team of employees and one employee reports to a manager

-- Q4
SELECT distinct city FROM   customers where country='Germany' order by city
--  Results
-- ● 11 rows

-- Q5
SELECT * FROM products where discontinued=0 order by unit_price desc limit 5;
-- Results
-- ● 5 rows

-- Q6
select * from products where unit_price BETWEEN 15 and 25 and product_name ilike '%ch%'
-- Results
-- ● 6 rows

-- Q7
List customers with **no fax number**, showing the text `No Fax` instead of NULL.
SELECT *,COALESCE(fax,'No Fax') as fax FROM  customers where fax is null
-- Results
-- ● 22 rows

-- Q8
select *,
CASE 
WHEN units_in_stock=0 then 'Out of stock'
WHEN units_in_stock<=reorder_level then 'Reorder'
ELSE 'OK' 
END AS stock
from products
-- Results
-- ● 77 rows

-- Q9
SELECT
    CONCAT(first_name, ' ', UPPER(last_name)) AS employee_name,
    hire_date,
    EXTRACT(YEAR FROM AGE(DATE '1998-12-31', hire_date)) AS experience
FROM employees
ORDER BY experience DESC;
-- Results
-- ● 9 rows

-- 10
SELECT
    TO_CHAR(DATE_TRUNC('month', order_date), 'Mon YYYY') AS order_month,
    COUNT(*) AS total_orders
FROM orders
WHERE EXTRACT(YEAR FROM order_date) = 1997
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY DATE_TRUNC('month', order_date);
-- Results
-- ● 12 rows

-- 11
select round(avg(shipped_date-order_date),1) as "avg_days", ship_via from orders WHERE shipped_date IS NOT NULL group by ship_via  
-- Results
-- ● 3 rows

-- Q12
select country,count(*) as "No. of Customers" from customers group by country having count(*)>5 
-- Results
-- ● 5 rows

-- Q13
select sum(freight) as "Total_Frieghts" ,ship_country from orders where EXTRACT(YEAR from shipped_date)='1998' group by ship_country having sum(freight)>1000
order by "Total_Frieghts" desc
-- Results
-- ● 8 rows

-- Q14
select *, (shipped_date-required_date) as days_delayed from orders where shipped_date>required_date order by days_delayed desc;
-- Results
-- ● 37 rows

-- Q15
select category_id,count(*) as Product_count, avg(unit_price) from products group by category_id having avg(unit_price)>25
-- Results
-- ● 5 rows

-- Q16
The query fails due to 2 reasons:
1. using alias 'n' in same query
2. with group by, having is recommended when aggregating multiple rows, so the corrected query would be:
SELECT 
    ship_country, 
    COUNT(*) AS n
FROM orders
GROUP BY ship_country
HAVING COUNT(*) > 20;

-- Q17
SELECT DISTINCT ON (category_id)
    category_id,
    product_id,
    product_name,
    unit_price
FROM products
ORDER BY category_id, unit_price DESC NULLS LAST, product_id;
-- Results
-- ● 8 rows