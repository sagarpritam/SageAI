"""Input sanitization utilities.

Prevents XSS and injection attacks by sanitizing user input.
"""

import html
import re
from typing import Any


def sanitize_html(text: str) -> str:
    """Escape HTML entities to prevent XSS."""
    if not text:
        return text
    return html.escape(text, quote=True)


def sanitize_url(url: str) -> str:
    """Validate and sanitize URL input."""
    if not url:
        return url

    # Must start with http:// or https://
    if not re.match(r"^https?://", url, re.IGNORECASE):
        raise ValueError("URL must start with http:// or https://")

    # Remove potentially dangerous characters
    url = url.strip()
    url = re.sub(r'[<>"\'`;]', "", url)

    # Block local/internal addresses
    blocked_patterns = [
        r"localhost",
        r"127\.0\.0\.1",
        r"0\.0\.0\.0",
        r"10\.\d+\.\d+\.\d+",
        r"172\.(1[6-9]|2\d|3[01])\.\d+\.\d+",
        r"192\.168\.\d+\.\d+",
        r"\[::1\]",
        r"169\.254\.\d+\.\d+",
    ]
    for pattern in blocked_patterns:
        if re.search(pattern, url, re.IGNORECASE):
            raise ValueError("Scanning internal or private addresses is not allowed")

    return url


def sanitize_email(email: str) -> str:
    """Basic email sanitization."""
    if not email:
        return email

    email = email.strip().lower()
    if not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
        raise ValueError("Invalid email format")

    return email


def sanitize_string(text: str, max_length: int = 500) -> str:
    """Sanitize generic string input."""
    if not text:
        return text

    text = text.strip()
    text = sanitize_html(text)

    if len(text) > max_length:
        text = text[:max_length]

    return text


_PUBLIC_REDACTION_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (
        re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
        "[REDACTED_TOKEN]",
    ),
    (
        re.compile(r"\b(?:Bearer|Basic)\s+[A-Za-z0-9._+/=-]{8,}\b", re.IGNORECASE),
        "[REDACTED_AUTH]",
    ),
    (
        re.compile(
            r"\b(?:sk-[A-Za-z0-9_-]{12,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9_]{16,})\b"
        ),
        "[REDACTED_SECRET]",
    ),
    (
        re.compile(
            r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token|refresh[_-]?token|authorization)\s*[:=]\s*['\"]?[^\s,;'\"]+"
        ),
        r"\1=[REDACTED]",
    ),
    (
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "[REDACTED_EMAIL]",
    ),
    (
        re.compile(
            r"\b(?:127\.\d{1,3}\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|"
            r"192\.168\.\d{1,3}\.\d{1,3}|169\.254\.\d{1,3}\.\d{1,3}|"
            r"172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"
        ),
        "[REDACTED_INTERNAL_IP]",
    ),
    (
        re.compile(r"\b[a-z0-9.-]+\.(?:internal|local)\b", re.IGNORECASE),
        "[REDACTED_INTERNAL_HOST]",
    ),
)


def redact_public_text(text: Any, max_length: int = 400) -> str:
    """Scrub credentials, tokens, emails, and internal network metadata for public output."""
    if text is None:
        return ""
    cleaned = str(text).strip()
    for pattern, replacement in _PUBLIC_REDACTION_PATTERNS:
        cleaned = pattern.sub(replacement, cleaned)
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length] + "...[truncated]"
    return cleaned


def redact_finding_for_public(finding: dict[str, Any]) -> dict[str, Any]:
    """Return an allowlisted, redacted public representation of a scan finding."""
    raw_name = (
        finding.get("name")
        or finding.get("title")
        or finding.get("type")
        or "Security Finding"
    )
    raw_desc = (
        finding.get("reasoning")
        or finding.get("description")
        or finding.get("detail")
        or ""
    )
    safe_name = redact_public_text(raw_name, max_length=200)
    safe_desc = redact_public_text(raw_desc, max_length=500)
    severity = str(finding.get("severity") or "Low")
    priority = str(finding.get("priority") or severity)

    sanitized: dict[str, Any] = {
        "name": safe_name,
        "type": safe_name,
        "severity": severity,
        "priority": priority,
        "reasoning": safe_desc,
        "description": safe_desc,
    }
    if finding.get("source"):
        sanitized["source"] = redact_public_text(finding["source"], max_length=64)
    if finding.get("confidence") is not None:
        sanitized["confidence"] = finding["confidence"]
    if finding.get("advisory"):
        sanitized["advisory"] = True
        sanitized["advisory_notice"] = (
            "AI-generated advisory triage; verify against underlying evidence."
        )
    return sanitized
