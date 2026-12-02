"""SaaS subscription plan configuration.

Defines plan tiers and their limits. Will be extended with Stripe integration.
"""

from typing import Any, Dict

PLAN_LIMITS: Dict[str, Dict[str, Any]] = {
    "community": {
        "display_name": "Community / Open Source",
        "max_scans_per_month": 3,
        "max_users": 2,
        "max_autofix_prs_per_month": 5,
        "features": [
            "basic_scanning",
            "json_reports",
            "security_badge",
            "public_repos",
        ],
        "price_monthly": 0,
        "scan_credits_per_month": 3,
        "max_llm_cost_usd_per_month": 2.0,
        "max_llm_tokens_per_month": 200_000,
    },
    "free": {
        "display_name": "Community / Free",
        "max_scans_per_month": 3,
        "max_users": 2,
        "max_autofix_prs_per_month": 5,
        "features": ["basic_scanning", "json_reports", "security_badge"],
        "price_monthly": 0,
        "scan_credits_per_month": 3,
        "max_llm_cost_usd_per_month": 2.0,
        "max_llm_tokens_per_month": 200_000,
    },
    "team": {
        "display_name": "Team / Growth",
        "max_scans_per_month": 50,
        "max_users": 10,
        "max_autofix_prs_per_month": 50,
        "features": [
            "basic_scanning",
            "json_reports",
            "pdf_reports",
            "ai_explanations",
            "unlimited_pr_gating",
            "slack_jira_alerts",
            "security_badge",
        ],
        "price_monthly": 149,
        "scan_credits_per_month": 50,
        "max_llm_cost_usd_per_month": 40.0,
        "max_llm_tokens_per_month": 4_000_000,
    },
    "starter": {
        "display_name": "Starter",
        "max_scans_per_month": 20,
        "max_users": 5,
        "max_autofix_prs_per_month": 25,
        "features": [
            "basic_scanning",
            "json_reports",
            "pdf_reports",
            "ai_explanations",
        ],
        "price_monthly": 199,
        "scan_credits_per_month": 20,
        "max_llm_cost_usd_per_month": 25.0,
        "max_llm_tokens_per_month": 2_500_000,
    },
    "pro": {
        "display_name": "Pro",
        "max_scans_per_month": 100,
        "max_users": 15,
        "max_autofix_prs_per_month": 250,
        "features": [
            "basic_scanning",
            "json_reports",
            "pdf_reports",
            "ai_explanations",
            "deep_search",
            "continuous_asm",
            "soc2_iso_reports",
            "priority_support",
        ],
        "price_monthly": 499,
        "scan_credits_per_month": 100,
        "max_llm_cost_usd_per_month": 100.0,
        "max_llm_tokens_per_month": 10_000_000,
    },
    "enterprise": {
        "display_name": "Enterprise",
        "max_scans_per_month": -1,  # unlimited
        "max_users": -1,  # unlimited
        "max_autofix_prs_per_month": -1,
        "features": [
            "basic_scanning",
            "json_reports",
            "pdf_reports",
            "ai_explanations",
            "deep_search",
            "continuous_monitoring",
            "priority_support",
            "api_access",
            "sso",
            "scim",
            "zero_egress_vpc",
            "custom_integrations",
            "sla",
        ],
        "price_monthly": 2000,
        "scan_credits_per_month": 10000,  # effectively unlimited for normal use
        "max_llm_cost_usd_per_month": 2500.0,
        "max_llm_tokens_per_month": 250_000_000,
    },
}


def get_plan(plan_name: str) -> Dict[str, Any]:
    """Get plan details by name."""
    return PLAN_LIMITS.get(plan_name, PLAN_LIMITS["free"])


def check_scan_limit(plan_name: str, current_month_scans: int) -> bool:
    """Check if the org has remaining scans in their plan. Returns True if allowed."""
    plan = get_plan(plan_name)
    max_scans = plan["max_scans_per_month"]
    if max_scans == -1:  # unlimited
        return True
    return current_month_scans < max_scans


def check_user_limit(plan_name: str, current_users: int) -> bool:
    """Check if the org can add more users. Returns True if allowed."""
    plan = get_plan(plan_name)
    max_users = plan["max_users"]
    if max_users == -1:
        return True
    return current_users < max_users


def has_feature(plan_name: str, feature: str) -> bool:
    """Check if a plan includes a specific feature."""
    plan = get_plan(plan_name)
    return feature in plan["features"]


def get_llm_budget_usd(plan_name: str) -> float:
    """Return monthly LLM spend cap in USD for the plan tier."""
    plan = get_plan(plan_name)
    return float(plan.get("max_llm_cost_usd_per_month", 25.0))
