-- SQL 练习参考答案（qa-practice）
-- 数据表：customers（客户）、orders（订单）

-- 1. 查询所有客户的姓名和城市
SELECT name, city
FROM customers;

-- 2. 查询上海客户的姓名和邮箱
SELECT name, email
FROM customers
WHERE city = '上海';

-- 3. 查询金额大于 300 的订单 id 和金额
SELECT id, amount
FROM orders
WHERE amount > 300;

-- 4. 查询状态为 paid 的订单，按金额从高到低排序
SELECT id, amount, status
FROM orders
WHERE status = 'paid'
ORDER BY amount DESC;

-- 5. 查询金额最高的 3 笔订单
SELECT id, amount
FROM orders
ORDER BY amount DESC
LIMIT 3;

-- 6. 查询每个客户的订单数量
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id;

-- 7. 查询每个客户的订单总金额
SELECT customer_id, SUM(amount) AS total_amount
FROM orders
GROUP BY customer_id;

-- 8. 查询订单总金额超过 500 的客户
SELECT customer_id, SUM(amount) AS total_amount
FROM orders
GROUP BY customer_id
HAVING SUM(amount) > 500;

-- 9. 查询订单数大于等于 2 的客户
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) >= 2;

-- 10. 查询每种订单状态的数量和总金额
SELECT status, COUNT(*) AS order_count, SUM(amount) AS total_amount
FROM orders
GROUP BY status;

-- 11. 查询没有订单的客户姓名
SELECT c.name
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL;

-- 12. 查询客户姓名及其订单金额
SELECT c.name, o.amount
FROM customers c
INNER JOIN orders o ON c.id = o.customer_id;

-- 13. 查询金额高于所有订单平均金额的订单
SELECT id, amount
FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);

-- 14. 查询重复的 email
SELECT email, COUNT(*) AS cnt
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- 15. 查询每个城市的客户数量
SELECT city, COUNT(*) AS customer_count
FROM customers
GROUP BY city
ORDER BY customer_count DESC;

-- 16. 查询 2026 年 4 月的订单总金额
SELECT SUM(amount) AS total_amount
FROM orders
WHERE created_at LIKE '2026-04%';

-- 17. 查询每个客户的最近一笔订单日期
SELECT customer_id, MAX(created_at) AS last_order_date
FROM orders
GROUP BY customer_id;

-- 18. 查询从未有过 paid 订单的客户姓名
SELECT name
FROM customers
WHERE id NOT IN (
    SELECT customer_id
    FROM orders
    WHERE status = 'paid'
);

-- 19. 查询订单金额在 100 到 500 之间的订单
SELECT id, customer_id, amount
FROM orders
WHERE amount BETWEEN 100 AND 500;

-- 20. 查询订单总金额最高的前 3 个客户
SELECT c.name, SUM(o.amount) AS total_amount
FROM customers c
JOIN orders o ON c.id = o.customer_id
GROUP BY c.id, c.name
ORDER BY total_amount DESC
LIMIT 3;
