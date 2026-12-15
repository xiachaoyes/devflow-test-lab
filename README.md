# TaskFlow API

TaskFlow 是一个轻量级的任务管理 REST API 服务，基于 FastAPI + SQLAlchemy 构建，
用于团队内部的待办任务跟踪与状态流转。

## 功能

- 任务的创建、查询、更新、删除
- 任务状态流转（todo / doing / done）

## 快速开始

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

启动后访问 http://127.0.0.1:8000/docs 查看接口文档。

## 本地开发

- Python 版本要求：3.10 及以上（3.12 / 3.13 均已验证）
- 建议使用虚拟环境：

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # Linux / macOS
pip install -r requirements.txt
```

- 运行测试：`pytest -v`，无额外配置
- 数据库文件在项目根目录 `taskflow.db` 生成，删除后重启服务即可重置

## 本地开发

- Python 版本要求：3.10 及以上（3.12 / 3.13 均已验证）
- 建议使用虚拟环境：

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # Linux / macOS
pip install -r requirements.txt
```

- 运行测试：`pytest -v`，无额外配置
- 数据库文件在项目根目录 `taskflow.db` 生成，删除后重启服务即可重置

## 持续集成

[![CI](https://github.com/xiachaoyes/devflow-test-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/xiachaoyes/devflow-test-lab/actions/workflows/ci.yml)

每次 push 会自动运行单元测试（CI）与接口契约校验（Integration）。

## 常见问题

| 报错 | 原因 | 处理 |
| --- | --- | --- |
| `httpx` 相关 ImportError | 未安装完整依赖 | 重新 `pip install -r requirements.txt` |
| `LIMIT 0 does not make sense` | v0.2.x 老版本缺陷 | 升级到 v0.3.2 及以上 |
| Windows 下热重载失效 | uvicorn 监听机制差异 | 改用 `python -m uvicorn app.main:app --reload` |

部署相关见 [docs/DEPLOY.md](docs/DEPLOY.md)。

## 常见问题

| 报错 | 原因 | 处理 |
| --- | --- | --- |
| `httpx` 相关 ImportError | 未安装完整依赖 | 重新 `pip install -r requirements.txt` |
| `LIMIT 0 does not make sense` | v0.2.x 老版本缺陷 | 升级到 v0.3.2 及以上 |
| Windows 下热重载失效 | uvicorn 监听机制差异 | 改用 `python -m uvicorn app.main:app --reload` |

部署相关见 [docs/DEPLOY.md](docs/DEPLOY.md)。
