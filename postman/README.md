# Postman 练习集合

从 Postman 导出的接口集合和环境变量。导入后可以直接复用请求、环境变量和断言。

## 文件

- `qa-practice.postman_collection.json`：接口请求集合
- `qa-practice.postman_environment.json`：环境变量（`base_url`、`token`）

## 导出方法

1. 在 Postman 左侧 `Collections` 里，点 `qa-practice` 右侧的 `...` → `Export` → `Collection v2.1`，保存到本目录。
2. 在左侧 `Environments` 里，点 `qa-practice` 右侧的 `...` → `Export`，保存到本目录。
3. 确认导出文件不是空的，再提交到 Git。

## 说明

- 环境中的 token 是本地 Mock API 的测试值 `demo-token`，不是真实凭证。
- 启动 Mock API 后，导入集合和环境即可复现接口测试。
