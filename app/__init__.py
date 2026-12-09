# SageAI Security Scanner
from typing import Any


def __getattr__(name: str) -> Any:
    """Lazily expose FastAPI `app` for `gunicorn app:app` / `uvicorn app:app`."""
    if name == "app":
        from app.main import app as fastapi_app

        return fastapi_app
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
