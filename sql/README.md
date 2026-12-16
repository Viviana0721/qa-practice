# SQL / Linux 练习

## SQL 练习

本目录使用本地 SQLite 数据库做 SQL 复习。SQLite 语法与 MySQL 大部分常用查询一致；这里重点练 SELECT、JOIN、GROUP BY、HAVING、子查询、查重复数据。

### 初始化数据库

在仓库根目录执行：

```powershell
sqlite3 sql/practice.db ".read sql/schema.sql"
```

如果已经有 `sql/practice.db`，也可以重新执行上面的命令重置数据。

### 常用命令

```text
sqlite3 sql/practice.db
.headers on
.mode column
.tables
.schema customers
.schema orders
```

也可以直接在命令行执行一条查询：

```powershell
sqlite3 sql/practice.db "SELECT * FROM customers;"
```

### 20 道 SQL 题

1. 查询所有客户的姓名和城市。
2. 查询上海客户的姓名和邮箱。
3. 查询金额大于 300 的订单 id 和金额。
4. 查询状态为 `paid` 的订单，按金额从高到低排序。
5. 查询金额最高的 3 笔订单。
6. 查询每个客户的订单数量，显示客户 id 和订单数量。
7. 查询每个客户的订单总金额。
8. 查询订单总金额超过 500 的客户（使用 HAVING）。
9. 查询订单数大于等于 2 的客户。
10. 查询每种订单状态的数量和总金额。
11. 查询没有订单的客户姓名（LEFT JOIN + IS NULL）。
12. 查询客户姓名及其订单金额（INNER JOIN）。
13. 查询金额高于所有订单平均金额的订单。
14. 查询重复的 email 及其出现次数。
15. 查询每个城市的客户数量，按数量降序。
16. 查询 2026 年 4 月的订单总金额。
17. 查询每个客户的最近一笔订单日期，显示客户 id 和最近下单日期。
18. 查询从未有过 paid 订单的客户姓名。
19. 查询订单金额在 100 到 500 之间的订单。
20. 查询订单总金额最高的前 3 个客户，显示客户姓名和总金额。

## Linux 练习

之后可以使用 Git Bash 来练习 `grep`、`tail`、`head`、`wc`、`ps` 等命令。先完成 SQL 部分。
