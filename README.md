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

## 持续集成

[![CI](https://github.com/xiachaoyes/devflow-test-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/xiachaoyes/devflow-test-lab/actions/workflows/ci.yml)

每次 push 会自动运行单元测试（CI）与接口契约校验（Integration）。
