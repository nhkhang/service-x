"""FastAPI surface for service-x."""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from service_x.cart import get_cart_item
from service_x.logging_es import log_event

app = FastAPI()


@app.get("/healthy")
def healthy(request: Request) -> dict:
    log_event("info", "health check ok", path=request.url.path)
    return {"status": "ok"}


@app.get("/buggy")
def buggy(request: Request) -> JSONResponse:
    user = request.query_params.get("user") or "anon"
    try:
        item = get_cart_item(user)
        return JSONResponse({"item": item})
    except Exception as e:  # noqa: BLE001
        log_event(
            "error",
            f"cart lookup failed for user {user}",
            path=request.url.path,
            user_id=user,
            exc=e,
        )
        return JSONResponse({"error": "internal"}, status_code=500)
