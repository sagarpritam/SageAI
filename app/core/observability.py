import logging
import os
import sys
import threading
from collections import deque
from datetime import datetime, timezone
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

SCAN_QUEUE_DELAY_SECONDS = Histogram(
    "scan_queue_delay_seconds",
    "Delay between scan submission and worker start in seconds",
    buckets=(0.01, 0.05, 0.25, 1.0, 5.0, 15.0, 60.0, 300.0),
)

SCAN_RETRIES_TOTAL = Counter(
    "sageai_scan_retries_total",
    "Total number of scan worker retries / failures queued for replay",
    ["executor"],
)

OSINT_SOURCE_COVERAGE_RATIO = Gauge(
    "sageai_osint_source_coverage_ratio",
    "Fraction (0.0 to 1.0) of configured OSINT sources responding per scan",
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

_scan_stats_lock = threading.Lock()
_scan_duration_ms_samples: deque[float] = deque(maxlen=500)
_scan_queue_delay_ms_samples: deque[float] = deque(maxlen=500)
_osint_coverage_samples: deque[float] = deque(maxlen=500)
_scan_retry_count = 0
_observed_llm_cost_usd = 0.0


def _percentiles(samples: list[float]) -> dict[str, float]:
    if not samples:
        return {"p50": 0.0, "p95": 0.0, "avg": 0.0}
    ordered = sorted(samples)
    n = len(ordered)
    p50_idx = int(0.50 * n)
    p95_idx = min(int(0.95 * n), n - 1)
    return {
        "p50": round(ordered[p50_idx], 2),
        "p95": round(ordered[p95_idx], 2),
        "avg": round(sum(ordered) / n, 2),
    }


def record_scan_observation(status: str, mode: str, duration_seconds: float) -> None:
    """Record Prometheus scan counter and duration histogram sample."""
    clamped = max(float(duration_seconds), 0.0)
    SCAN_COUNT_TOTAL.labels(status=status).inc()
    SCAN_DURATION_SECONDS.labels(status=status, mode=mode).observe(clamped)
    with _scan_stats_lock:
        _scan_duration_ms_samples.append(clamped * 1000.0)


def record_scan_queue_delay(created_at: datetime | None) -> float:
    """Measure and record worker queue delay (ms) since ``created_at``."""
    if created_at is None:
        return 0.0
    ts = created_at
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    delay_s = max((datetime.now(timezone.utc) - ts).total_seconds(), 0.0)
    delay_ms = delay_s * 1000.0
    SCAN_QUEUE_DELAY_SECONDS.observe(delay_s)
    with _scan_stats_lock:
        _scan_queue_delay_ms_samples.append(delay_ms)
    return round(delay_ms, 2)


def record_scan_retry(executor: str = "worker") -> int:
    """Increment retry / replay attempt metric."""
    global _scan_retry_count
    SCAN_RETRIES_TOTAL.labels(executor=executor).inc()
    with _scan_stats_lock:
        _scan_retry_count += 1
        return _scan_retry_count


def record_osint_coverage(succeeded_sources: int, total_sources: int) -> float:
    """Record fraction of OSINT sources that responded without exception."""
    if total_sources <= 0:
        return 1.0
    ratio = round(
        max(0, min(succeeded_sources, total_sources)) / float(total_sources), 4
    )
    OSINT_SOURCE_COVERAGE_RATIO.set(ratio)
    with _scan_stats_lock:
        _osint_coverage_samples.append(ratio)
    return ratio


def get_scan_telemetry_snapshot() -> dict[str, Any]:
    """Return bounded runtime scan job metrics for operational dashboards."""
    with _scan_stats_lock:
        dur = _percentiles(list(_scan_duration_ms_samples))
        qdelay = _percentiles(list(_scan_queue_delay_ms_samples))
        cov_list = list(_osint_coverage_samples)
        cov_avg = round(sum(cov_list) / len(cov_list), 4) if cov_list else None
        cov_latest = cov_list[-1] if cov_list else None
        retries = _scan_retry_count
        llm_cost = round(_observed_llm_cost_usd, 6)

    return {
        "duration_ms": dur,
        "queue_delay_ms": qdelay,
        "osint_source_coverage": {
            "average_ratio": cov_avg,
            "latest_ratio": cov_latest,
            "sample_count": len(cov_list),
        },
        "runtime_retries": retries,
        "observed_llm_cost_usd": llm_cost,
    }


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
    global _observed_llm_cost_usd
    prov = provider or "unknown"
    mod = model or "default"
    if total_tokens > 0:
        LLM_TOKEN_USAGE_TOTAL.labels(provider=prov, model=mod).inc(total_tokens)
    if cost_usd > 0:
        LLM_TOKENS_COST_USD_TOTAL.labels(provider=prov, model=mod).inc(cost_usd)
        with _scan_stats_lock:
            _observed_llm_cost_usd += float(cost_usd)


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
