DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT,
    city TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

INSERT INTO customers (id, name, email, city, created_at) VALUES
(1, '张三', 'zhangsan@example.com', '上海', '2026-01-05'),
(2, '李四', 'lisi@example.com', '北京', '2026-01-10'),
(3, '王五', 'wangwu@example.com', '上海', '2026-02-01'),
(4, '赵六', 'zhaoliu@example.com', '深圳', '2026-02-15'),
(5, '钱七', 'qianqi@example.com', '北京', '2026-03-01'),
(6, '孙八', 'sunba@example.com', '上海', '2026-03-10'),
(7, '周九', 'zhangsan@example.com', '杭州', '2026-03-20'),
(8, '吴十', 'wushi@example.com', '深圳', '2026-04-01');

INSERT INTO orders (id, customer_id, amount, status, created_at) VALUES
(1, 1, 120.50, 'paid', '2026-01-15'),
(2, 1, 300.00, 'paid', '2026-02-10'),
(3, 2, 50.00, 'pending', '2026-01-20'),
(4, 3, 800.00, 'paid', '2026-02-18'),
(5, 3, 200.00, 'cancelled', '2026-03-01'),
(6, 4, 250.00, 'paid', '2026-03-05'),
(7, 5, 600.00, 'paid', '2026-03-12'),
(8, 5, 150.00, 'paid', '2026-04-02'),
(9, 6, 80.00, 'pending', '2026-03-15'),
(10, 1, 420.00, 'paid', '2026-04-08'),
(11, 2, 500.00, 'paid', '2026-04-09'),
(12, 6, 90.00, 'paid', '2026-04-15'),
(13, 7, 60.00, 'paid', '2026-04-20'),
(14, 3, 75.00, 'paid', '2026-05-01');
