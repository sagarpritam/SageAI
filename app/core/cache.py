"""Shared async Redis + bounded in-memory TTL cache for SageAI.

Uses a singleton ``redis.asyncio.Redis`` connection pool when ``REDIS_URL`` is
configured and reachable, automatically falling back to a bounded in-memory
LRU/TTL cache when Redis is unavailable or disabled (e.g., local SQLite dev or
unit tests).
"""

import json
import logging
import time
from collections import OrderedDict
from typing import Any, Awaitable, Callable, Optional

import redis.asyncio as aioredis

from app.core.config import settings

logger = logging.getLogger("SageAI.cache")

_LOCAL_MAX_ENTRIES = 1024
_REDIS_BACKOFF_SECONDS = 30.0


class AsyncCache:
    """Async JSON cache backed by Redis with an in-memory TTL/LRU fallback."""

    def __init__(
        self, max_local_entries: int = _LOCAL_MAX_ENTRIES, use_redis: bool = True
    ) -> None:
        self._max_local_entries = max_local_entries
        self._use_redis = use_redis
        self._local: OrderedDict[str, tuple[float, Any]] = OrderedDict()
        self._redis: Optional[aioredis.Redis] = None
        self._redis_disabled_until: float = 0.0

    def _should_use_redis(self) -> bool:
        if not self._use_redis or settings.ENV.lower() == "test":
            return False
        redis_url = (settings.REDIS_URL or "").strip()
        if not redis_url.startswith(("redis://", "rediss://")):
            return False
        return time.monotonic() >= self._redis_disabled_until

    def _get_redis(self) -> Optional[aioredis.Redis]:
        if not self._should_use_redis():
            return None
        if self._redis is None:
            self._redis = aioredis.from_url(
                settings.REDIS_URL,
                decode_responses=True,
                socket_connect_timeout=1.0,
                socket_timeout=1.0,
            )
        return self._redis

    def _trip_redis_breaker(self, exc: Exception) -> None:
        self._redis_disabled_until = time.monotonic() + _REDIS_BACKOFF_SECONDS
        logger.debug("Redis cache unavailable (%s); using local fallback", exc)

    def _local_get(self, key: str) -> Optional[Any]:
        item = self._local.get(key)
        if item is None:
            return None
        expires_at, value = item
        if expires_at <= time.monotonic():
            self._local.pop(key, None)
            return None
        self._local.move_to_end(key)
        return value

    def _local_set(self, key: str, value: Any, ttl_seconds: int) -> None:
        if ttl_seconds <= 0:
            self._local.pop(key, None)
            return
        expires_at = time.monotonic() + ttl_seconds
        self._local[key] = (expires_at, value)
        self._local.move_to_end(key)
        while len(self._local) > self._max_local_entries:
            self._local.popitem(last=False)

    async def get_json(self, key: str) -> Optional[Any]:
        """Fetch a JSON-serializable cached value by key, or None on miss."""
        client = self._get_redis()
        if client is not None:
            try:
                raw = await client.get(key)
                if raw is not None:
                    return json.loads(raw)
                return None
            except Exception as exc:
                self._trip_redis_breaker(exc)

        return self._local_get(key)

    async def set_json(self, key: str, value: Any, ttl_seconds: int = 60) -> None:
        """Store a JSON-serializable value in cache with the given TTL."""
        if ttl_seconds <= 0:
            await self.delete(key)
            return

        client = self._get_redis()
        if client is not None:
            try:
                serialized = json.dumps(value, default=str)
                await client.setex(key, ttl_seconds, serialized)
                return
            except Exception as exc:
                self._trip_redis_breaker(exc)

        self._local_set(key, value, ttl_seconds)

    async def delete(self, *keys: str) -> None:
        """Invalidate one or more cache keys."""
        clean_keys = [k for k in keys if k]
        if not clean_keys:
            return

        for k in clean_keys:
            self._local.pop(k, None)

        client = self._get_redis()
        if client is not None:
            try:
                await client.delete(*clean_keys)
            except Exception as exc:
                self._trip_redis_breaker(exc)

    async def get_or_set(
        self,
        key: str,
        ttl_seconds: int,
        loader: Callable[[], Awaitable[Any]],
    ) -> Any:
        """Return cached value for key or compute, cache, and return from loader."""
        cached = await self.get_json(key)
        if cached is not None:
            return cached
        value = await loader()
        if value is not None:
            await self.set_json(key, value, ttl_seconds=ttl_seconds)
        return value

    def clear_local(self) -> None:
        """Clear all entries from the local in-memory cache."""
        self._local.clear()

    async def close(self) -> None:
        """Close the underlying Redis connection pool if initialized."""
        if self._redis is not None:
            await self._redis.aclose()
            self._redis = None


cache = AsyncCache()
