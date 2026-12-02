import logging
import os
import sys
import threading
from typing import Any

import structlog
from prometheus_client import Counter, Gauge, Histogram

# --- Custom Metrics ---
SCAN_COUNT_TOTAL = Counter(
    "sageai_scan_count_total", "Total number of security scans executed", ["status"]
)

SCAN_DURATION_SECONDS = Histogram(
    "scan_duration_seconds",
    "Security scan execution duration in seconds",
    ["status", "mode"],
    buckets=(0.1, 0.5, 1.0, 2.5, 5.0, 10.0, 30.0, 60.0, 120.0, 300.0),
)

PATCH_VALIDATION_PASS_RATE = Gauge(
    "patch_validation_pass_rate",
    "Rolling pass rate (0.0 to 1.0) of SagePatch sandbox validation",
)

LLM_TOKEN_USAGE_TOTAL = Counter(
    "sageai_llm_token_usage_total",
    "Total number of LLM tokens used",
    ["provider", "model"],
)

LLM_TOKENS_COST_USD_TOTAL = Counter(
    "llm_tokens_cost_usd_total",
    "Cumulative LLM inference cost in USD",
    ["provider", "model"],
)

_patch_stats_lock = threading.Lock()
_patch_total_count = 0
_patch_passed_count = 0
PATCH_VALIDATION_PASS_RATE.set(1.0)


def record_scan_observation(status: str, mode: str, duration_seconds: float) -> None:
    """Record Prometheus scan counter and duration histogram sample."""
    SCAN_COUNT_TOTAL.labels(status=status).inc()
    SCAN_DURATION_SECONDS.labels(status=status, mode=mode).observe(
        max(float(duration_seconds), 0.0)
    )


def record_patch_validation_outcome(passed: bool) -> float:
    """Update SagePatch sandbox validation pass-rate gauge and return current ratio."""
    global _patch_total_count, _patch_passed_count
    with _patch_stats_lock:
        _patch_total_count += 1
        if passed:
            _patch_passed_count += 1
        rate = round(_patch_passed_count / max(_patch_total_count, 1), 4)
        PATCH_VALIDATION_PASS_RATE.set(rate)
        return rate


def record_llm_cost_metric(
    provider: str, model: str, total_tokens: int, cost_usd: float
) -> None:
    """Increment Prometheus token and USD spend counters."""
    prov = provider or "unknown"
    mod = model or "default"
    if total_tokens > 0:
        LLM_TOKEN_USAGE_TOTAL.labels(provider=prov, model=mod).inc(total_tokens)
    if cost_usd > 0:
        LLM_TOKENS_COST_USD_TOTAL.labels(provider=prov, model=mod).inc(cost_usd)


# --- Sentry Setup ---
def setup_sentry():
    SENTRY_DSN = os.getenv("SENTRY_DSN")
    if SENTRY_DSN:
        import sentry_sdk

        sentry_sdk.init(
            dsn=SENTRY_DSN,
            traces_sample_rate=float(os.getenv("SENTRY_TRACES_SAMPLE_RATE", "0.2")),
            profiles_sample_rate=float(os.getenv("SENTRY_PROFILES_SAMPLE_RATE", "0.1")),
            environment=os.getenv("ENV", "development"),
        )
        return True
    return False


# --- Structured Logging Setup ---
def setup_logging():
    """Configure structured JSON logging using structlog."""
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if hasattr(sys.stderr, "reconfigure"):
        try:
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    # Configure standard logging to use structlog
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, log_level),
    )

    processors: list[Any] = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
    ]

    # Use JSONRenderer in production, ConsoleRenderer in development
    if os.getenv("ENV", "development") == "production":
        processors.append(structlog.processors.JSONRenderer())
    else:
        processors.append(structlog.dev.ConsoleRenderer())

    structlog.configure(
        processors=processors,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    return structlog.get_logger("SageAI")


# Initialize global logger
logger = setup_logging()
