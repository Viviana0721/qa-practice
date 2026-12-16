# qa-practice

软件测试 / 游戏测试方向的个人练习项目仓库。

## 目标

- 通过本地 Mock API 练习接口测试：Postman、Python + requests、pytest
- 逐步补充 Web UI 自动化（Selenium + pytest + POM）
- 输出可展示的测试用例、缺陷报告和测试报告

## 目录结构

```text
qa-practice/
├── mock_api/          # 本地练习用接口服务
│   └── server.py
├── postman/           # Postman 集合与环境变量
├── docs/              # 接口测试用例、手工与自动化测试报告
├── tests/             # pytest 自动化测试
├── scripts/           # requests 练习脚本
├── reports/           # 测试结果文件
├── sql/               # SQL 练习：schema、题目与参考答案
├── requirements.txt
└── README.md
```

## 环境

- Windows 10/11
- Python 3.12
- Git
- Postman

已安装的 Python 包：`requests`、`pytest`、`selenium`。

## 运行本地 Mock API

```powershell
python mock_api/server.py
```

默认监听 `http://127.0.0.1:8000`，可通过参数改端口：

```powershell
python mock_api/server.py --port 8080
```

## 接口概览

| 方法 | 路径 | 说明 | 是否需要登录 |
|---|---|---|---|
| GET | `/api/health` | 健康检查 | 否 |
| POST | `/api/login` | 登录获取 token | 否 |
| GET | `/api/users` | 查询用户列表，支持 `?role=admin` | 是 |
| GET | `/api/users/{id}` | 查询单个用户 | 是 |
| POST | `/api/users` | 新建用户 | 是 |
| PUT | `/api/users/{id}` | 更新用户 | 是 |
| DELETE | `/api/users/{id}` | 删除用户 | 是 |

登录示例：

```powershell
curl.exe -s -X POST http://127.0.0.1:8000/api/login `
  -H "Content-Type: application/json" `
  -d "{\"username\":\"tester\",\"password\":\"123456\"}"
```

返回：

```json
{"token": "demo-token"}
```

后续请求在 Header 里带：

```text
Authorization: Bearer demo-token
```

默认测试账号：`tester` / `123456`

## 接口测试文档

- [接口测试执行摘要](docs/接口测试执行摘要.md) — GitHub 可直接查看
- [接口测试用例（完整版）](docs/接口测试用例.xlsx) — 完整字段、测试数据与执行结果
- [自动化测试报告](docs/自动化测试报告.md) — pytest 15 条自动化测试结果
- [Postman 集合](postman/qa-practice.postman_collection.json) / [环境变量](postman/qa-practice.postman_environment.json)

## 自动化测试

先启动 Mock API，再在仓库根目录运行：

```powershell
pytest -v
```

当前自动化测试为 **15 passed**，覆盖健康检查、登录、鉴权、用户列表查询、用户 CRUD 和参数校验。

## SQL 练习

SQLite 练习的题目、建表脚本和参考答案见 [sql/README.md](sql/README.md)。

## 当前进度

- [x] D1：环境确认、仓库初始化
- [x] D2：Postman 基础与集合导出
- [x] D3：接口用例设计与执行
- [x] D4：Python + requests
- [x] D5：pytest 基础
- [x] D6：接口自动化 + 测试报告
