# 内网部署说明

## 单机部署（当前生产形态）

1. 拉取代码到部署目录，创建虚拟环境并安装依赖
2. 通过 systemd 托管服务：

```ini
[Unit]
Description=TaskFlow API
After=network.target

[Service]
WorkingDirectory=/opt/taskflow
ExecStart=/opt/taskflow/.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

3. 数据文件为项目根目录 `taskflow.db`，备份直接复制该文件即可（建议先停服务再备份）

## 注意事项

- 多 worker 场景下 SQLite 存在写竞争风险，参见 issue #1 的分析，多实例部署请等待 PostgreSQL 迁移（v0.5）
- 升级前先跑一遍 `pytest -v` 确认本地通过
- 镜像化部署的社区方案与讨论见 issue #7，v0.4 会提供官方 Dockerfile
