# QA Automation Portfolio

用 Python + pytest 对登录接口做接口自动化测试的练习仓库，覆盖正常登录、密码错误、用户不存在、空值四类场景，用 fixture 复用登录态，用 parametrize 做数据驱动。

## 环境要求
- Python 3.11 以上（本项目在 3.13.12 验证）
- 依赖见 requirements.txt

## 安装
```bash
git clone https://github.com/xujia-qa/qa-automation-portfolio.git
cd qa-automation-portfolio
python -m pip install -r requirements.txt
```

## 运行
```bash
python -m pytest -v
```

## 期望结果
7 passed：2 条登录与取资料用例、1条跨文件用例、4 条参数化用例（1组正常，3组异常）
![运行结果](docs/img/run.png)

## 目录结构
- `tests/` — pytest 用例（conftest.py 里的 get_token fixture 提供登录态）
- `tests/test_login.py` — 登录并断言返回 token，再用 token 请求受保护接口
- `tests/test_login_param.py` — `parametrize` 驱动 4 组登录数据
- `tests/test_extra.py` — 跨文件复用同一个 fixture 的示例
- `api/` — 早期 requests 练习（GET/POST、状态码、Token、JSON 取值）
- `basics/` — Python 基础练习（变量、循环、函数、文件、异常）
- `docs/` — 测试文档与运行截图

## 用例覆盖
| 用例 | 场景 | 期望 |
|---|---|---|
| 正常登录 | emilys / emilyspass | 200，返回 accessToken |
| 密码错误 | emilys / wrong | 400 Invalid credentials |
| 用户不存在 | nosuchuser / whatever | 400 Invalid credentials（与密码错误同一句，防账号枚举） |
| 空值 | 空用户名 + 空密码 | 400 Username and password required |

## 报告
待补：HTML 报告在 12.4 生成后补充。

## 学习进度
| 日期 | 内容 |
|---|---|
| 2026-11-20 | 环境搭建：Python / VS Code / Git / GitHub |
| 2026-11-21 | 测试基础 + 仓库初始化 |
| 2026-11-22 ~ 11.24 | Python 基础、HTTP 请求、状态码与 Token |
| 2026-11-25 | 用例设计：等价类 / 边界值 / 场景法 |
| 2026-11-26 | JSON 响应取值：嵌套字段与数组 |
| 2026-11-27 | 代码入库 + 缺陷流转案例 |
| 2026-11-28 | 接口关联：登录取 Token，带 Token 请求并断言 |
| 2026-11-29 ~ 11.30 | pytest 命名与 fixture：conftest.py 复用登录 |
| 2026-12-01 | parametrize 数据驱动：4 组登录数据 |