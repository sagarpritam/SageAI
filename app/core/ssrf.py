"""Shared SSRF validation and redirect-safe HTTP client helpers.

Enforces URL scheme, blocked internal hostnames, private/link-local/NAT64 IP
checks, DNS resolution checks, and per-hop redirect validation.
"""

from __future__ import annotations

import ipaddress
import socket
from typing import Any
from urllib.parse import urlparse

import httpx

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
    """Raised when an outbound HTTP request or redirect targets a restricted address."""


def is_restricted_ip(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool:
    """Return True if an IP is private, loopback, link-local, reserved, or multicast."""
    if ip.version == 6 and ip in _NAT64_PREFIX:
        embedded_v4 = ipaddress.IPv4Address(int(ip) & 0xFFFFFFFF)
        return (
            embedded_v4.is_private
            or embedded_v4.is_loopback
            or embedded_v4.is_link_local
            or embedded_v4.is_reserved
            or embedded_v4.is_multicast
            or embedded_v4.is_unspecified
        )
    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_reserved
        or ip.is_multicast
        or ip.is_unspecified
    )


def validate_public_url(url: str) -> tuple[bool, str]:
    """Validate that a target URL is public HTTP(S) and not an internal/private endpoint."""
    if not url or not isinstance(url, str):
        return False, "URL is required"

    try:
        parsed = urlparse(url.strip())
    except Exception:
        return False, "Invalid URL format"

    if parsed.scheme not in ("http", "https"):
        return False, "Webhook URL must use http or https scheme"

    hostname = parsed.hostname
    if not hostname:
        return False, "Webhook URL must include a valid hostname"

    lowered = hostname.lower()
    if (
        lowered in _BLOCKED_HOSTS
        or lowered.endswith(".internal")
        or lowered.endswith(".local")
    ):
        return False, f"Target host '{hostname}' is not permitted"

    try:
        ip = ipaddress.ip_address(hostname)
        if is_restricted_ip(ip):
            return (
                False,
                f"Target IP {hostname} is a restricted/private network address",
            )
    except ValueError:
        pass

    try:
        addr_info = socket.getaddrinfo(hostname, None)
        for item in addr_info:
            ip_str = item[4][0]
            try:
                resolved_ip = ipaddress.ip_address(ip_str)
                if is_restricted_ip(resolved_ip):
                    return (
                        False,
                        f"Target resolves to a restricted/private network ({ip_str})",
                    )
            except ValueError:
                continue
    except socket.gaierror:
        pass

    return True, ""


async def ssrf_safe_request_hook(request: httpx.Request) -> None:
    """Validate every outbound request and redirect hop against SSRF rules."""
    is_safe, reason = validate_public_url(str(request.url))
    if not is_safe:
        raise SSRFBlockedError(f"SSRF protection blocked outbound request: {reason}")


def create_safe_async_client(
    *,
    timeout: float = 10.0,
    follow_redirects: bool = True,
    max_redirects: int = 5,
    **kwargs: Any,
) -> httpx.AsyncClient:
    """Construct an httpx.AsyncClient that validates initial and redirected URLs."""
    hooks = dict(kwargs.pop("event_hooks", {}) or {})
    request_hooks = list(hooks.get("request", []))
    request_hooks.append(ssrf_safe_request_hook)
    hooks["request"] = request_hooks

    return httpx.AsyncClient(
        timeout=timeout,
        follow_redirects=follow_redirects,
        max_redirects=max_redirects,
        event_hooks=hooks,
        **kwargs,
    )
