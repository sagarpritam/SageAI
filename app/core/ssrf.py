"""Shared SSRF validation and DNS-rebinding-safe HTTP client helpers.

Enforces URL scheme, blocked internal hostnames, private/link-local/NAT64/
IPv4-mapped-IPv6 checks, fail-closed DNS resolution, per-hop redirect
validation, and pinned-IP TCP connections to defeat DNS TOCTOU rebinding.
"""

from __future__ import annotations

import ipaddress
import re
import socket
import typing
from urllib.parse import urlparse

import httpcore
import httpx
from httpcore._backends.anyio import AnyIOBackend
from httpcore._backends.base import SOCKET_OPTION

_NAT64_PREFIX = ipaddress.ip_network("64:ff9b::/96")

_BLOCKED_HOSTS = frozenset(
    {
        "metadata.google.internal",
        "metadata",
        "instance-data",
        "localhost",
    }
)


class SSRFBlockedError(ValueError):
    """Raised when an outbound HTTP request, DNS resolution, or redirect is blocked."""


def is_restricted_ip(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool:
    """Return True if an IP is private, loopback, link-local, reserved, or multicast."""
    if ip.version == 6:
        if ip.ipv4_mapped is not None:
            return is_restricted_ip(ip.ipv4_mapped)
        if ip in _NAT64_PREFIX:
            embedded_v4 = ipaddress.IPv4Address(int(ip) & 0xFFFFFFFF)
            return is_restricted_ip(embedded_v4)
    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_reserved
        or ip.is_multicast
        or ip.is_unspecified
    )


def _normalize_hostname(hostname: str) -> str:
    return hostname.strip().rstrip(".").lower()


def resolve_and_validate_host(
    hostname: str,
    *,
    fail_on_dns_error: bool = True,
) -> tuple[bool, str, list[str]]:
    """Validate hostname and resolve public IPs without allowing private addresses."""
    if not hostname or not isinstance(hostname, str):
        return False, "Hostname is required", []

    lowered = _normalize_hostname(hostname)
    if (
        not lowered
        or lowered in _BLOCKED_HOSTS
        or lowered.endswith(".internal")
        or lowered.endswith(".local")
    ):
        return False, f"Target host '{hostname}' is not permitted", []

    ip_literal = lowered.split("%", 1)[0]
    try:
        ip = ipaddress.ip_address(ip_literal)
        if is_restricted_ip(ip):
            return (
                False,
                f"Target IP {hostname} is a restricted/private network address",
                [],
            )
        return True, "", [str(ip)]
    except ValueError:
        pass

    try:
        addr_info = socket.getaddrinfo(lowered, None, type=socket.SOCK_STREAM)
    except OSError as exc:
        if fail_on_dns_error:
            return False, f"DNS resolution failed for '{hostname}': {exc}", []
        return True, "", []

    validated_ips: list[str] = []
    for item in addr_info:
        raw_ip = str(item[4][0]).split("%", 1)[0]
        try:
            resolved_ip = ipaddress.ip_address(raw_ip)
        except ValueError:
            continue
        if is_restricted_ip(resolved_ip):
            return (
                False,
                f"Target resolves to a restricted/private network ({raw_ip})",
                [],
            )
        ip_str = str(resolved_ip)
        if ip_str not in validated_ips:
            validated_ips.append(ip_str)

    if not validated_ips and fail_on_dns_error:
        return False, f"DNS resolution returned no addresses for '{hostname}'", []

    return True, "", validated_ips


def validate_public_url(
    url: str, *, fail_on_dns_error: bool = True
) -> tuple[bool, str]:
    """Validate that a target URL is public HTTP(S) and resolves to public IPs."""
    if not url or not isinstance(url, str):
        return False, "URL is required"

    try:
        parsed = urlparse(url.strip())
    except Exception:
        return False, "Invalid URL format"

    if parsed.scheme not in ("http", "https"):
        return False, "URL must use http or https scheme"

    hostname = parsed.hostname
    if not hostname:
        return False, "URL must include a valid hostname"

    is_safe, reason, _ = resolve_and_validate_host(
        hostname, fail_on_dns_error=fail_on_dns_error
    )
    return is_safe, reason


_SCHEME_PREFIX_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:(?!\d+(?:$|/|:|\?|#))")


def normalize_and_validate_http_target(
    raw_target: str,
    *,
    fail_on_dns_error: bool = True,
    validator: typing.Callable[..., tuple[bool, str]] | None = None,
) -> str:
    """Normalize a domain or URL to HTTP(S) and enforce SSRF protections."""
    cleaned = (raw_target or "").strip()
    if not cleaned:
        raise ValueError("Target domain or URL is required")

    if "://" not in cleaned and not _SCHEME_PREFIX_RE.match(cleaned):
        cleaned = f"https://{cleaned}"

    if not cleaned.startswith(("http://", "https://")):
        raise ValueError("Target must be a valid HTTP or HTTPS URL or public domain")

    check_fn = validator or validate_public_url
    is_safe, error_msg = (
        check_fn(cleaned)
        if fail_on_dns_error
        else check_fn(cleaned, fail_on_dns_error=False)
    )
    if not is_safe:
        raise ValueError(f"Target URL is not permitted: {error_msg}")
    return cleaned


async def ssrf_safe_request_hook(request: httpx.Request) -> None:
    """Validate every outbound request and redirect hop against SSRF rules."""
    is_safe, reason = validate_public_url(str(request.url), fail_on_dns_error=True)
    if not is_safe:
        raise SSRFBlockedError(f"SSRF protection blocked outbound request: {reason}")


class _PinnedSSRFNetworkBackend(AnyIOBackend):
    """Network backend that validates DNS once and dials the pinned public IP."""

    async def connect_tcp(
        self,
        host: str,
        port: int,
        timeout: float | None = None,
        local_address: str | None = None,
        socket_options: typing.Iterable[SOCKET_OPTION] | None = None,
    ) -> httpcore.AsyncNetworkStream:
        is_safe, reason, validated_ips = resolve_and_validate_host(
            host, fail_on_dns_error=True
        )
        if not is_safe or not validated_ips:
            raise SSRFBlockedError(
                f"SSRF protection blocked TCP connection to '{host}': {reason}"
            )
        pinned_ip = validated_ips[0]
        return await super().connect_tcp(
            host=pinned_ip,
            port=port,
            timeout=timeout,
            local_address=local_address,
            socket_options=socket_options,
        )

    async def connect_unix_socket(
        self,
        path: str,
        timeout: float | None = None,
        socket_options: typing.Iterable[SOCKET_OPTION] | None = None,
    ) -> httpcore.AsyncNetworkStream:
        raise SSRFBlockedError(
            "Unix domain socket connections are blocked by SSRF policy"
        )


def create_safe_async_client(
    *,
    timeout: float = 10.0,
    follow_redirects: bool = True,
    max_redirects: int = 5,
    **kwargs: typing.Any,
) -> httpx.AsyncClient:
    """Construct an httpx.AsyncClient with fail-closed SSRF hooks and IP pinning."""
    hooks = dict(kwargs.pop("event_hooks", {}) or {})
    request_hooks = list(hooks.get("request", []))
    request_hooks.append(ssrf_safe_request_hook)
    hooks["request"] = request_hooks

    kwargs.setdefault("trust_env", False)

    if "transport" not in kwargs or kwargs["transport"] is None:
        verify = kwargs.pop("verify", True)
        cert = kwargs.pop("cert", None)
        http1 = kwargs.pop("http1", True)
        http2 = kwargs.pop("http2", False)
        limits = kwargs.pop("limits", None)
        transport_kwargs: dict[str, typing.Any] = {
            "verify": verify,
            "cert": cert,
            "trust_env": bool(kwargs.get("trust_env", False)),
            "http1": http1,
            "http2": http2,
        }
        if limits is not None:
            transport_kwargs["limits"] = limits
        transport = httpx.AsyncHTTPTransport(**transport_kwargs)
        pool = getattr(transport, "_pool", None)
        if pool is not None and hasattr(pool, "_network_backend"):
            pool._network_backend = _PinnedSSRFNetworkBackend()
        kwargs["transport"] = transport

    return httpx.AsyncClient(
        timeout=timeout,
        follow_redirects=follow_redirects,
        max_redirects=max_redirects,
        event_hooks=hooks,
        **kwargs,
    )
