"""Direct ES logger emitting ECS-shaped docs Zentinel can read."""

from __future__ import annotations

import os
import traceback
from datetime import datetime, timezone

from elasticsearch import Elasticsearch

ES_URL = os.environ.get("ES_URL", "http://localhost:9200")
ES_INDEX = os.environ.get("ES_INDEX", "service-x-logs")
SERVICE_NAME = os.environ.get("SERVICE_NAME", "service-x")
DEPLOY_ID = os.environ.get("DEPLOY_ID", "local-dev-1")

_es: Elasticsearch | None = None


def _client() -> Elasticsearch:
    global _es
    if _es is None:
        _es = Elasticsearch(hosts=[ES_URL], request_timeout=10)
    return _es


def log_event(
    level: str,
    message: str,
    *,
    path: str,
    user_id: str = "anon",
    exc: BaseException | None = None,
) -> None:
    doc = {
        "@timestamp": datetime.now(tz=timezone.utc).isoformat(),
        "message": message,
        "log": {"level": level},
        "service": {"name": SERVICE_NAME},
        "url": {"path": path},
        "user": {"id": user_id},
        "labels": {"deploy_id": DEPLOY_ID},
    }
    if exc is not None:
        doc["error"] = {
            "type": type(exc).__name__,
            "message": str(exc),
            "stack_trace": "".join(traceback.format_exception(exc)),
        }
    try:
        _client().index(index=ES_INDEX, document=doc)
    except Exception as e:  # noqa: BLE001 - logging must never crash the request
        print(f"[service-x] failed to log to ES: {e}")
