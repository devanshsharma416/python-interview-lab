"""Logging & config: python3 example.py"""

import contextvars
import json
import logging
import os
import sys
import uuid
from dataclasses import dataclass

# ---- 1. Request ID contextvar (har request ka apna) ----
request_id_var: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")

class RequestIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_var.get()
        return True

# ---- 2. JSON formatter (structured logs) ----
SENSITIVE = {"password", "token", "card_number"}

class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
            "request_id": getattr(record, "request_id", "-"),
        }
        for key, value in getattr(record, "ctx", {}).items():
            payload[key] = "***" if key in SENSITIVE else value
        if record.exc_info:
            payload["error"] = self.formatException(record.exc_info).splitlines()[-1]
        return json.dumps(payload)

def setup_logging(level: str, json_logs: bool) -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.addFilter(RequestIdFilter())
    handler.setFormatter(JsonFormatter() if json_logs else
                         logging.Formatter("%(levelname)-7s %(name)s [%(request_id)s] %(message)s"))
    root = logging.getLogger()
    root.handlers[:] = [handler]
    root.setLevel(level)

# ---- 3. Settings from env (12-factor) ----
@dataclass(frozen=True)
class Settings:
    env: str
    log_level: str
    json_logs: bool
    db_url: str

    @classmethod
    def from_env(cls) -> "Settings":
        missing = [k for k in ("DB_URL",) if k not in os.environ]
        if missing:
            raise RuntimeError(f"missing env vars: {missing}")
        return cls(
            env=os.environ.get("APP_ENV", "dev"),
            log_level=os.environ.get("LOG_LEVEL", "INFO").upper(),
            json_logs=os.environ.get("JSON_LOGS", "false").lower() == "true",
            db_url=os.environ["DB_URL"],
        )

try:
    Settings.from_env()
except RuntimeError as e:
    print("3. startup validation:", e)

os.environ.update({"DB_URL": "postgres://localhost/app", "LOG_LEVEL": "info", "JSON_LOGS": "false"})
settings = Settings.from_env()
print("   settings:", settings)

# ---- 4. Text logs ----
setup_logging(settings.log_level, settings.json_logs)
log = logging.getLogger("app.orders")
print("4. text logs:")
log.debug("ye nahi dikhega (level INFO hai)")
log.info("server started on port %s", 8000)

def handle_request(user: str):
    request_id_var.set(uuid.uuid4().hex[:8])
    log.info("order placed by %s", user, extra={"ctx": {"order_id": 42, "token": "secret123"}})
    try:
        1 / 0
    except ZeroDivisionError:
        log.exception("pricing failed")

handle_request("ravi")

# ---- 5. JSON logs ----
print("5. JSON logs:")
setup_logging("INFO", json_logs=True)
handle_request("neha")
