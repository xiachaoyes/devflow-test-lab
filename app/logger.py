"""日志工具：支持 JSON 与文本两种输出格式。"""
import json
import logging
import os
from contextvars import ContextVar

request_id_var: ContextVar[str] = ContextVar("request_id", default="-")


class JsonFormatter(logging.Formatter):
    """把日志记录序列化为单行 JSON。"""

    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "ts": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "request_id": request_id_var.get(),
        }
        extra = getattr(record, "extra_fields", None)
        if extra:
            payload.update(extra)
        return json.dumps(payload, ensure_ascii=False)


class TextFormatter(logging.Formatter):
    """本地开发用的人类可读格式。"""

    def format(self, record: logging.LogRecord) -> str:
        base = f"{self.formatTime(record, '%H:%M:%S')} [{record.levelname}] {record.getMessage()}"
        extra = getattr(record, "extra_fields", None)
        if extra:
            base += f" {extra}"
        return base


def setup_logging() -> logging.Logger:
    """按环境变量初始化业务日志。LOG_FORMAT=json 时输出结构化日志。"""
    logger = logging.getLogger("taskflow")
    handler = logging.StreamHandler()
    if os.getenv("LOG_FORMAT", "text").lower() == "json":
        handler.setFormatter(JsonFormatter())
    else:
        handler.setFormatter(TextFormatter())
    logger.handlers = [handler]
    logger.setLevel(logging.INFO)
    return logger


app_logger = setup_logging()
