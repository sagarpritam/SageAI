"""Deterministic Security Grading and SVG Shield Badge rendering for PLG distribution."""

import html
from typing import Tuple


def compute_security_grade(
    risk_score: float = 0.0,
    critical_count: int = 0,
    high_count: int = 0,
    medium_count: int = 0,
) -> Tuple[str, int, str]:
    """Compute (letter_grade, safety_score_0_100, hex_color) from scan/CI posture."""
    penalty = max(
        float(risk_score or 0.0),
        critical_count * 35 + high_count * 15 + medium_count * 5,
    )
    safety = max(0, min(100, int(round(100.0 - penalty))))

    if critical_count > 0 or safety < 40:
        grade = "F" if safety < 25 else "D"
        color = "#ef4444"
    elif high_count >= 2 or safety < 65:
        grade = "C"
        color = "#f97316"
    elif high_count == 1 or safety < 82:
        grade = "B"
        color = "#eab308"
    elif safety >= 96 and medium_count == 0:
        grade = "A+"
        color = "#10b981"
    else:
        grade = "A"
        color = "#10b981"

    return grade, safety, color


def render_badge_svg(
    label: str = "SageAI Security",
    value: str = "Grade A",
    color: str = "#10b981",
) -> str:
    """Render an embeddable flat-square SVG security badge with escaped text."""
    safe_label = html.escape(label[:40], quote=True)
    safe_value = html.escape(value[:40], quote=True)
    safe_color = html.escape(color, quote=True)

    label_width = max(len(label) * 7 + 16, 84)
    value_width = max(len(value) * 7 + 16, 68)
    total_width = label_width + value_width
    label_x = label_width / 2
    value_x = label_width + value_width / 2

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_width}" height="20" '
        f'role="img" aria-label="{safe_label}: {safe_value}">'
        f'<linearGradient id="s" x2="0" y2="100%">'
        f'<stop offset="0" stop-color="#bbb" stop-opacity=".1"/>'
        f'<stop offset="1" stop-opacity=".1"/></linearGradient>'
        f'<clipPath id="r"><rect width="{total_width}" height="20" rx="3" fill="#fff"/></clipPath>'
        f'<g clip-path="url(#r)">'
        f'<rect width="{label_width}" height="20" fill="#18181b"/>'
        f'<rect x="{label_width}" width="{value_width}" height="20" fill="{safe_color}"/>'
        f'<rect width="{total_width}" height="20" fill="url(#s)"/></g>'
        f'<g fill="#fff" text-anchor="middle" '
        f'font-family="Verdana,Geneva,DejaVu Sans,sans-serif" text-rendering="geometricPrecision" font-size="11">'
        f'<text x="{label_x}" y="15" fill="#010101" fill-opacity=".3">{safe_label}</text>'
        f'<text x="{label_x}" y="14" fill="#fff">{safe_label}</text>'
        f'<text x="{value_x}" y="15" fill="#010101" fill-opacity=".3">{safe_value}</text>'
        f'<text x="{value_x}" y="14" fill="#fff" font-weight="bold">{safe_value}</text>'
        f"</g></svg>"
    )


def build_badge_markdown(badge_url: str, report_url: str, grade: str) -> str:
    """Return copy-pasteable README Markdown badge snippet."""
    return f"[![SageAI Grade {grade}]({badge_url})]({report_url})"
