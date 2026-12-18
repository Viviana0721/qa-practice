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
├── scripts/           # requests 和 Selenium 练习脚本
├── reports/           # 测试结果文件
├── sql/               # SQL 练习：schema、题目与参考答案
├── web/               # 本地 UI 练习页面
├── ui_tests/          # Selenium UI 自动化：Page Object + pytest
├── requirements.txt
└── README.md
```

## 环境

- Windows 10/11
- Python 3.14（当前 `.venv`；3.12+ 也可）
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

## UI 自动化

本地练习页面：`web/login.html`、`web/register.html`  
测试代码：`ui_tests/test_login_ui.py`、`ui_tests/test_register_ui.py`  
Page Object：`ui_tests/pages/login_page.py`（`LoginPage`）、`ui_tests/pages/register_page.py`（`RegisterPage`）

当前机器上直接由 ChromeDriver 启动 Chrome 时存在 profile 写入问题，因此本项目的 UI 自动化采用**附加到已打开 Chrome** 的方式。运行前先启动带调试端口的 Chrome：

```powershell
Start-Process "C:\Program Files\Google\Chrome\Application\chrome.exe" -ArgumentList '--remote-debugging-port=9222', '--remote-allow-origins=*', '--user-data-dir=C:\selenium_profile\qa4', '--no-first-run', '--no-default-browser-check'
```

保持这个 Chrome 窗口打开，再运行：

```powershell
pytest ui_tests -v
```

当前结果：**8 passed**（5 条登录参数化用例 + 3 条注册）。测试会把 Chrome 导航到本地练习页面，但不会关闭该浏览器窗口。

说明：`pytest.ini` 中已将默认测试路径设为 `tests/`，所以直接运行 `pytest -v` 只跑 15 条接口自动化；UI 用例需要通过 `pytest ui_tests -v` 单独执行。`drivers/` 已被 `.gitignore` 忽略，不提交 ChromeDriver 二进制文件。

## SQL 练习

SQLite 练习的题目、建表脚本和参考答案见 [sql/README.md](sql/README.md)。

## 当前进度

- [x] D1：环境确认、仓库初始化
- [x] D2：Postman 基础与集合导出
- [x] D3：接口用例设计与执行
- [x] D4：Python + requests
- [x] D5：pytest 基础
- [x] D6：接口自动化 + 测试报告
- [x] SQL 练习：20 道查询题
- [x] Linux 常用命令：日志检索、进程、端口、磁盘
- [x] Selenium UI 自动化：Page Object + pytest
