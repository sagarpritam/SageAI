"""Authoritative SageAI product scope, route classification, and verified workflow catalog.

Every FastAPI route registered in ``app.main`` MUST resolve to a deterministic
classification tier (`supported`, `experimental`, `deprecated`, or `internal`)
and owner so experimental research modules stay disabled by default and
capability counts reflect real mounted routes rather than static estimates.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
from typing import Any, Mapping

from fastapi import FastAPI
from fastapi.routing import APIRoute


class RouteTier(str, Enum):
    """Canonical lifecycle and support classification for API routes."""

    SUPPORTED = "supported"
    EXPERIMENTAL = "experimental"
    DEPRECATED = "deprecated"
    INTERNAL = "internal"


@dataclass(frozen=True)
class RouteClassification:
    """Metadata describing a mounted URL prefix or route family."""

    prefix: str
    tier: RouteTier
    owner: str
    summary: str
    test_coverage: tuple[str, ...] = ()
    docs_ref: str = "docs/PRODUCT_SCOPE_AND_CLAIMS.md"
    replacement: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "prefix": self.prefix or "/",
            "tier": self.tier.value,
            "owner": self.owner,
            "summary": self.summary,
            "test_coverage": list(self.test_coverage),
            "docs_ref": self.docs_ref,
            "replacement": self.replacement,
        }


@dataclass(frozen=True)
class SupportedFeature:
    """Verified capability within the core defensive security scanner product."""

    id: str
    name: str
    stage: str
    prefixes: tuple[str, ...]
    implementation: tuple[str, ...]
    test_coverage: tuple[str, ...]
    notes: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# Canonical primary workflow for SageAI v14 core product:
# verify an asset -> run a scoped scan -> review evidence -> triage/remediate -> export report
SUPPORTED_CORE_WORKFLOW: tuple[SupportedFeature, ...] = (
    SupportedFeature(
        id="identity_rbac_apikeys",
        name="Authentication, RBAC, SSO, SCIM & Digested API Keys",
        stage="0. Identity & Tenant Isolation",
        prefixes=("/auth", "/org", "/api-keys", "/scim"),
        implementation=(
            "app/core/security.py",
            "app/routers/auth_routes.py",
            "app/routers/org_routes.py",
            "app/routers/apikey_routes.py",
            "app/routers/sso_routes.py",
            "app/routers/scim_routes.py",
        ),
        test_coverage=(
            "tests/test_auth.py",
            "tests/test_org.py",
            "tests/test_tenant_isolation.py",
            "tests/test_phase01_api_key_digest.py",
            "tests/test_phase05_enterprise_trust.py",
        ),
        notes=(
            "Multi-tenant JWT + service-token auth, PBKDF2-SHA256 passwords, "
            "SHA-256 digested API keys with optional expiry/revocation, and audit logging."
        ),
    ),
    SupportedFeature(
        id="asset_verification_and_asm",
        name="Asset Inventory, Ownership Verification & Attack Surface Monitoring",
        stage="1. Asset Verification",
        prefixes=("/assets", "/api/asm"),
        implementation=(
            "app/services/asset_inventory/verification_service.py",
            "app/routers/asset_routes.py",
            "app/routers/asm_routes.py",
            "app/core/ssrf.py",
        ),
        test_coverage=(
            "tests/test_asset_verification.py",
            "tests/test_asm_enhanced.py",
            "tests/test_phase00_security.py",
            "tests/test_phase01_ssrf_and_scope.py",
        ),
        notes=(
            "DNS TXT and HTTPS .well-known ownership challenges with fail-closed SSRF "
            "DNS pinning before HTTP probes."
        ),
    ),
    SupportedFeature(
        id="scoped_scanning_and_schedules",
        name="Scoped Passive/Authorized Scanning, DAST & Scheduled Rescans",
        stage="2. Scoped Scan Execution",
        prefixes=("/scan", "/scans", "/dast", "/schedules"),
        implementation=(
            "app/schemas/scan.py",
            "app/routers/scan_routes.py",
            "app/services/scanner_service.py",
            "app/tasks.py",
            "app/routers/schedule_routes.py",
        ),
        test_coverage=(
            "tests/test_scans.py",
            "tests/test_phase01_worker_scope_contract.py",
            "tests/test_phase01_sagestrike_scope_gate.py",
            "tests/test_phase02_core_workflow_e2e.py",
        ),
        notes=(
            "Passive HTTP/TLS/header/OSINT checks by default; active probes and DAST "
            "require verified asset ownership and re-validation inside worker tasks."
        ),
    ),
    SupportedFeature(
        id="findings_triage_and_advisory_autofix",
        name="Evidence-Backed Findings, Triage, Advisory AutoFix & Explanations",
        stage="3. Findings Triage & Advisory Remediation",
        prefixes=(
            "/reports",
            "/explain",
            "/autofix",
            "/incidents",
            "/posture",
            "/compliance",
        ),
        implementation=(
            "app/routers/report_routes.py",
            "app/routers/autofix_routes.py",
            "app/routers/explain_routes.py",
            "app/routers/posture_routes.py",
            "app/utils/sanitize.py",
        ),
        test_coverage=(
            "tests/test_phase01_public_share_security.py",
            "tests/test_phase02_core_workflow_e2e.py",
            "tests/test_phase03_osint_and_ai_validation.py",
            "tests/test_phase04_sagepatch.py",
        ),
        notes=(
            "Human-approved triage statuses, share-token expiry/revocation with field "
            "redaction, and advisory AI remediation proposals gated by explicit approval."
        ),
    ),
    SupportedFeature(
        id="osint_and_threat_intel",
        name="OSINT Enrichment, CVE Feed Attribution & Advisory Copilot",
        stage="4. Provenance & Intelligence Enrichment",
        prefixes=("/intelligence", "/copilot", "/threat-feed"),
        implementation=(
            "app/routers/intelligence_hub_routes.py",
            "app/routers/copilot_routes.py",
            "app/services/threat_feed/cve_indexer.py",
        ),
        test_coverage=(
            "tests/test_osint_mocked.py",
            "tests/test_phase02_copilot.py",
            "tests/test_phase03_osint_and_ai_validation.py",
        ),
        notes=(
            "Distinguishes confirmed scanner evidence from external OSINT enrichment and "
            "advisory AI output with graceful provider timeouts."
        ),
    ),
    SupportedFeature(
        id="alerts_ci_exports_and_retention",
        name="Webhooks, Notifications, CI Gate, GDPR Retention & Billing",
        stage="5. Exports, Automations & Governance",
        prefixes=(
            "/webhooks",
            "/notifications",
            "/ci",
            "/gdpr",
            "/email-reports",
            "/integrations",
            "/billing",
            "/payments",
            "/warroom",
            "/badge",
            "/growth",
            "/benchmarks",
        ),
        implementation=(
            "app/routers/webhook_routes.py",
            "app/routers/ci_routes.py",
            "app/routers/gdpr_routes.py",
            "app/routers/growth_routes.py",
            "app/routers/benchmarks_routes.py",
        ),
        test_coverage=(
            "tests/test_devsecops_loop.py",
            "tests/test_notifications.py",
            "tests/test_billing.py",
            "tests/test_phase04_growth_engine.py",
            "tests/test_phase04_retention_and_ops.py",
        ),
        notes=(
            "Signed webhooks with SSRF checks, Sarif/CSV/PDF exports, retention purge, "
            "and CI gate evaluation."
        ),
    ),
)


# Every router prefix (top-level segment, or sub-prefix such as "api/asm")
# mounted anywhere in app.main MUST appear in this catalog or match LAB_API_PREFIXES.
ROUTE_PREFIX_CATALOG: Mapping[str, RouteClassification] = {
    # --- Internal / Operational ---
    "": RouteClassification(
        prefix="",
        tier=RouteTier.INTERNAL,
        owner="platform-ops",
        summary="Root health probe",
        test_coverage=("tests/test_api_contracts_and_bugfixes.py",),
    ),
    "health": RouteClassification(
        prefix="health",
        tier=RouteTier.INTERNAL,
        owner="platform-ops",
        summary="Liveness, DB readiness, and worker fleet health probes",
        test_coverage=(
            "tests/test_api_contracts_and_bugfixes.py",
            "tests/test_phase01_architecture_contracts.py",
        ),
    ),
    "metrics": RouteClassification(
        prefix="metrics",
        tier=RouteTier.INTERNAL,
        owner="platform-ops",
        summary="Prometheus metrics, operational counters, and FinOps usage quotas",
        test_coverage=("tests/test_phase05_observability.py",),
    ),
    "ops": RouteClassification(
        prefix="ops",
        tier=RouteTier.INTERNAL,
        owner="platform-ops",
        summary="Dead-letter queue inspection and admin replay operations",
        test_coverage=("tests/test_phase03_worker_fleet.py",),
    ),
    "telemetry": RouteClassification(
        prefix="telemetry",
        tier=RouteTier.INTERNAL,
        owner="platform-ops",
        summary="OpenTelemetry trace spans and worker telemetry",
        test_coverage=("tests/test_phase05_observability.py",),
    ),
    # --- Supported Core SaaS & Scanner Workflow ---
    "auth": RouteClassification(
        prefix="auth",
        tier=RouteTier.SUPPORTED,
        owner="auth-security",
        summary="Authentication, token refresh, MFA, password reset, and SAML/OIDC SSO",
        test_coverage=(
            "tests/test_auth.py",
            "tests/test_auth_refresh_and_observability.py",
            "tests/test_multilingual_debrief_and_sso.py",
        ),
    ),
    "org": RouteClassification(
        prefix="org",
        tier=RouteTier.SUPPORTED,
        owner="auth-security",
        summary="Multi-tenant organization settings, RBAC users, invites, and audit logs",
        test_coverage=("tests/test_org.py", "tests/test_tenant_isolation.py"),
    ),
    "api-keys": RouteClassification(
        prefix="api-keys",
        tier=RouteTier.SUPPORTED,
        owner="auth-security",
        summary="Hashed API key creation, prefix listing, expiry, and revocation",
        test_coverage=("tests/test_org.py", "tests/test_phase01_api_key_digest.py"),
    ),
    "scim": RouteClassification(
        prefix="scim",
        tier=RouteTier.SUPPORTED,
        owner="auth-security",
        summary="Enterprise SCIM v2.0 directory user provisioning",
        test_coverage=("tests/test_phase05_enterprise_trust.py",),
    ),
    "assets": RouteClassification(
        prefix="assets",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Authorized target inventory and DNS/HTTP ownership challenge verification",
        test_coverage=(
            "tests/test_asset_verification.py",
            "tests/test_phase00_security.py",
        ),
    ),
    "api/asm": RouteClassification(
        prefix="api/asm",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Attack Surface Management event and asset summary feeds",
        test_coverage=("tests/test_asm_enhanced.py",),
    ),
    "scan": RouteClassification(
        prefix="scan",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Scoped scan execution, worker status, finding triage, and expiring share links",
        test_coverage=(
            "tests/test_scans.py",
            "tests/test_phase01_worker_scope_contract.py",
            "tests/test_phase01_public_share_security.py",
        ),
    ),
    "scans": RouteClassification(
        prefix="scans",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Organization-scoped scan listing",
        test_coverage=(
            "tests/test_scans.py",
            "tests/test_phase02_core_workflow_e2e.py",
        ),
    ),
    "dast": RouteClassification(
        prefix="dast",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Ownership-verified DAST scanning under SSRF and active-probe gates",
        test_coverage=("tests/test_phase01_sagestrike_scope_gate.py",),
    ),
    "schedules": RouteClassification(
        prefix="schedules",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Scheduled recurring scan configuration",
        test_coverage=("tests/test_scheduled_tasks.py",),
    ),
    "reports": RouteClassification(
        prefix="reports",
        tier=RouteTier.SUPPORTED,
        owner="core-scanner",
        summary="Scan report generation, SARIF/CSV/PDF export, and localization",
        test_coverage=("tests/test_phase02_core_workflow_e2e.py",),
    ),
    "explain": RouteClassification(
        prefix="explain",
        tier=RouteTier.SUPPORTED,
        owner="ai-advisory",
        summary="Advisory vulnerability explanations and remediation references",
        test_coverage=("tests/test_phase03_osint_and_ai_validation.py",),
    ),
    "autofix": RouteClassification(
        prefix="autofix",
        tier=RouteTier.SUPPORTED,
        owner="remediation",
        summary="Human-reviewed AST patch proposals, approval/rejection workflow",
        test_coverage=("tests/test_phase04_sagepatch.py",),
    ),
    "ci": RouteClassification(
        prefix="ci",
        tier=RouteTier.SUPPORTED,
        owner="devsecops",
        summary="CI/CD security gate policy evaluation and API key integration",
        test_coverage=("tests/test_devsecops_loop.py",),
    ),
    "intelligence": RouteClassification(
        prefix="intelligence",
        tier=RouteTier.SUPPORTED,
        owner="osint-intel",
        summary="OSINT enrichment queries with source attribution",
        test_coverage=(
            "tests/test_osint_mocked.py",
            "tests/test_phase03_osint_and_ai_validation.py",
        ),
    ),
    "copilot": RouteClassification(
        prefix="copilot",
        tier=RouteTier.SUPPORTED,
        owner="ai-advisory",
        summary="Advisory analyst copilot tools with explicit validation",
        test_coverage=("tests/test_phase02_copilot.py",),
    ),
    "threat-feed": RouteClassification(
        prefix="threat-feed",
        tier=RouteTier.SUPPORTED,
        owner="osint-intel",
        summary="CISA KEV / NVD CVE synchronization and search",
        test_coverage=("tests/test_api_contracts_and_bugfixes.py",),
    ),
    "notifications": RouteClassification(
        prefix="notifications",
        tier=RouteTier.SUPPORTED,
        owner="integrations",
        summary="In-app notification inbox and alert delivery settings",
        test_coverage=("tests/test_notifications.py", "tests/test_alerts.py"),
    ),
    "webhooks": RouteClassification(
        prefix="webhooks",
        tier=RouteTier.SUPPORTED,
        owner="integrations",
        summary="SSRF-checked outbound webhooks and test-fire verification",
        test_coverage=("tests/test_org.py", "tests/test_route_security_contract.py"),
    ),
    "email-reports": RouteClassification(
        prefix="email-reports",
        tier=RouteTier.SUPPORTED,
        owner="integrations",
        summary="Scheduled executive digest delivery",
        test_coverage=("tests/test_notifications.py",),
    ),
    "integrations": RouteClassification(
        prefix="integrations",
        tier=RouteTier.SUPPORTED,
        owner="integrations",
        summary="Encrypted third-party integration configuration (GitHub, Slack, Jira)",
        test_coverage=(
            "tests/test_integration_lifecycle.py",
            "tests/test_integration_verifier.py",
        ),
    ),
    "gdpr": RouteClassification(
        prefix="gdpr",
        tier=RouteTier.SUPPORTED,
        owner="compliance-ops",
        summary="GDPR data export, erasure, retention policy, and org-scoped purge",
        test_coverage=("tests/test_phase04_retention_and_ops.py",),
    ),
    "billing": RouteClassification(
        prefix="billing",
        tier=RouteTier.SUPPORTED,
        owner="billing",
        summary="Subscription plan management and Stripe checkout webhooks",
        test_coverage=("tests/test_billing.py", "tests/test_subscription.py"),
    ),
    "payments": RouteClassification(
        prefix="payments",
        tier=RouteTier.SUPPORTED,
        owner="billing",
        summary="Payment webhook verification and transaction recording",
        test_coverage=("tests/test_billing.py",),
    ),
    "warroom": RouteClassification(
        prefix="warroom",
        tier=RouteTier.SUPPORTED,
        owner="platform-ops",
        summary="Authenticated live scan event stream and telemetry feed",
        test_coverage=(
            "tests/test_warroom_telemetry.py",
            "tests/test_phase03_production_persistence.py",
        ),
    ),
    "incidents": RouteClassification(
        prefix="incidents",
        tier=RouteTier.SUPPORTED,
        owner="soc-triage",
        summary="Tenant-isolated incident ingestion and persistence",
        test_coverage=(
            "tests/test_phase03_production_persistence.py",
            "tests/test_incident_sagepatch_remediation.py",
        ),
    ),
    "posture": RouteClassification(
        prefix="posture",
        tier=RouteTier.SUPPORTED,
        owner="compliance-ops",
        summary="Organization security posture scorecards",
        test_coverage=("tests/test_phase05_enterprise_trust.py",),
    ),
    "compliance": RouteClassification(
        prefix="compliance",
        tier=RouteTier.SUPPORTED,
        owner="compliance-ops",
        summary="SOC 2 / control readiness evidence exports",
        test_coverage=("tests/test_phase05_enterprise_trust.py",),
    ),
    "badge": RouteClassification(
        prefix="badge",
        tier=RouteTier.SUPPORTED,
        owner="growth-telemetry",
        summary="Public SVG security badges gated by active share tokens",
        test_coverage=(
            "tests/test_phase04_growth_engine.py",
            "tests/test_phase01_public_share_security.py",
        ),
    ),
    "growth": RouteClassification(
        prefix="growth",
        tier=RouteTier.SUPPORTED,
        owner="growth-telemetry",
        summary="Patch and verification outcome flywheel telemetry",
        test_coverage=("tests/test_phase04_growth_engine.py",),
    ),
    "benchmarks": RouteClassification(
        prefix="benchmarks",
        tier=RouteTier.SUPPORTED,
        owner="eval-harness",
        summary="Reproducible security evaluation benchmark harness",
        test_coverage=("tests/test_phase04_growth_engine.py",),
    ),
    "product-scope": RouteClassification(
        prefix="product-scope",
        tier=RouteTier.SUPPORTED,
        owner="platform-ops",
        summary="Verified product workflow catalog and live classified API route inventory",
        test_coverage=("tests/test_phase05_product_scope_contract.py",),
    ),
    # --- Deprecated Compatibility Aliases ---
    "intel": RouteClassification(
        prefix="intel",
        tier=RouteTier.DEPRECATED,
        owner="osint-intel",
        summary="Legacy alias of /intelligence",
        test_coverage=("tests/test_osint_mocked.py",),
        replacement="/intelligence",
    ),
    "export": RouteClassification(
        prefix="export",
        tier=RouteTier.DEPRECATED,
        owner="compliance-ops",
        summary="Legacy alias of /gdpr/export",
        test_coverage=("tests/test_api_contracts_and_bugfixes.py",),
        replacement="/gdpr/export",
    ),
    # --- Experimental Non-Core Security Research Modules (disabled by default) ---
    **{
        prefix: RouteClassification(
            prefix=prefix,
            tier=RouteTier.EXPERIMENTAL,
            owner="security-research",
            summary=summary,
        )
        for prefix, summary in (
            ("adversary", "MITRE ATT&CK adversary emulation prototypes"),
            ("agents", "Autonomous multi-agent security workflows"),
            ("ai", "Experimental interactive AI chat and NL command routes"),
            ("ai-soc", "Autonomous AI SOC triage sandbox"),
            ("ai-spm", "AI security posture management prototype"),
            ("airgap-llm-guard", "Offline LLM guardrail attestation prototype"),
            ("api-shield", "Experimental API discovery shield"),
            ("apt-attribution", "Experimental APT threat graph attribution"),
            ("atomic-redteam", "Atomic Red Team simulation templates"),
            ("binary-deobfuscator", "Symbolic binary de-obfuscation prototype"),
            ("bloodhound", "Active Directory graph attack-path prototype"),
            ("canary-fabric", "Distributed canary honeytoken fabric"),
            ("cart", "Continuous attack-path choke-point prototype"),
            ("cas-redteam", "Continuous adversary simulation swarm"),
            ("cloud-forensics", "Cloud snapshot & RFC 3161 vault prototype"),
            ("consensus", "Multi-LLM red-vs-blue consensus sandbox"),
            ("crossplane-mesh", "Multi-cloud zero-trust crossplane mesh prototype"),
            ("cspm", "Cloud security posture & CIEM prototype"),
            ("cti", "STIX 2.1 / TAXII 2.1 CTI prototype"),
            ("d3fend", "MITRE D3FEND mapping matrix"),
            ("darkweb-radar", "Experimental dark web & infostealer radar"),
            ("deception", "Honeypot and deception token sandbox"),
            ("deep-analysis", "Deep attack-chain analysis prototype"),
            ("dspm", "Data security posture management prototype"),
            ("easm", "External shadow-IT discovery prototype"),
            ("ebpf", "eBPF kernel policy synthesizer prototype"),
            ("enclave", "Zero-egress confidential compute prototype"),
            ("enclave-attestation", "Hardware enclave remote attestation prototype"),
            ("firmware-attestation", "UEFI / SPI flash firmware attestation prototype"),
            ("forensics", "Live memory forensics acquisition prototype"),
            ("iac-drift", "Infrastructure-as-code drift detector prototype"),
            ("industrial-scada", "ICS/SCADA Modbus micro-firewall prototype"),
            ("intrusion", "Intrusion & WAF/NIDS defense grid prototype"),
            ("itdr", "Identity threat detection & response prototype"),
            ("kms-hsm", "HSM & Shamir secret sharing prototype"),
            ("kyber-mesh-vpn", "Post-quantum WireGuard overlay prototype"),
            ("labyrinth-honeynet", "Autonomous honeynet labyrinth prototype"),
            ("malware", "Static malware detonation sandbox"),
            ("micro-hotpatch", "Kernel/bytecode micro-hotpatching prototype"),
            ("pqc", "Post-quantum cryptography migration prototype"),
            ("ransomware", "Anti-ransomware canary defense prototype"),
            ("redteam", "Autonomous LLM & target red-team runner"),
            (
                "regulatory-commander",
                "Automated regulatory breach disclosure generator",
            ),
            ("rules", "YARA / Sigma / Nuclei rule synthesizer"),
            ("sbom-vex", "SBOM & OpenVEX attestation prototype"),
            ("sdn-shield", "SDN ephemeral micro-segmentation prototype"),
            ("security", "Enterprise 10-pillar drill orchestrator"),
            ("simulation", "Cyber range red-vs-blue drill simulator"),
            ("supply-chain", "Software supply-chain integrity prototype"),
            ("threat-hunting", "Natural-language threat hunting query forge"),
            ("threat-hunting-swarm", "Multi-agent threat hunting swarm"),
            ("threat-modeling", "STRIDE architecture threat modeling prototype"),
            ("web3-security", "Web3 & Solidity smart-contract audit prototype"),
            ("workload-identity", "SPIFFE/SPIRE workload identity prototype"),
            ("zkp", "Zero-knowledge proof compliance circuit prototype"),
            ("ztna", "Zero-trust network micro-segmentation prototype"),
        )
    },
}

# Prefixes mounted only when SAGEAI_ENABLE_LABS=true (Waves 11-104 Frontier Labs).
FRONTIER_LABS_TOP_PREFIXES: frozenset[str] = frozenset(
    {
        "ai-depoison",
        "ai-immune",
        "airgap-exploit-swarm",
        "atomic-clock",
        "cognitive-ew",
        "counter-quantum",
        "deep-space-laser",
        "drone-swarm-shield",
        "geomagnetic-shield",
        "gravitational-seismic",
        "haps-stratosphere",
        "hypersonic-defense",
        "intergrid-failover",
        "marine-sonar",
        "neural-bci",
        "neuromorphic-snn",
        "neutrino-array",
        "orbital-debris",
        "orbital-laser",
        "photonic-quantum",
        "plasma-shield",
        "space-ground-qkd",
        "subsea-cable",
        "telecom-5g",
    }
)


def extract_route_key(path: str) -> str:
    """Resolve the catalog key for a FastAPI route path (e.g. 'api/asm' or 'scan')."""
    stripped = path.lstrip("/")
    if not stripped:
        return ""
    parts = stripped.split("/")
    if parts[0] == "api" and len(parts) > 1:
        return f"api/{parts[1]}"
    return parts[0]


def classify_route_path(path: str) -> RouteClassification | None:
    """Return classification metadata for a registered FastAPI route path."""
    key = extract_route_key(path)
    if key in ROUTE_PREFIX_CATALOG:
        return ROUTE_PREFIX_CATALOG[key]

    top = key.split("/", 1)[0]
    if top in FRONTIER_LABS_TOP_PREFIXES or key.startswith("api/"):
        return RouteClassification(
            prefix=key,
            tier=RouteTier.EXPERIMENTAL,
            owner="frontier-labs",
            summary="Frontier Labs research sandbox router (disabled by default via SAGEAI_ENABLE_LABS=false)",
            docs_ref="docs/PRODUCT_SCOPE_AND_CLAIMS.md",
        )
    return None


def build_scope_summary(
    fastapi_app: FastAPI,
    *,
    experimental_enabled: bool,
    labs_enabled: bool,
) -> dict[str, Any]:
    """Compute live mounted route metrics by classification tier from ``app.routes``."""
    tier_counts: dict[str, int] = {t.value: 0 for t in RouteTier}
    unclassified_paths: list[str] = []
    prefixes_by_tier: dict[str, set[str]] = {t.value: set() for t in RouteTier}

    for route in fastapi_app.routes:
        if not isinstance(route, APIRoute):
            continue
        methods = [m for m in (route.methods or ()) if m not in ("HEAD", "OPTIONS")]
        if not methods:
            continue
        classification = classify_route_path(route.path)
        if classification is None:
            unclassified_paths.append(route.path)
            continue
        tier_key = classification.tier.value
        tier_counts[tier_key] += len(methods)
        prefixes_by_tier[tier_key].add(classification.prefix or "/")

    mode = "core-supported"
    if labs_enabled:
        mode = "full-frontier-labs"
    elif experimental_enabled:
        mode = "extended-experimental"

    return {
        "product_scope_mode": mode,
        "experimental_routes_enabled": experimental_enabled,
        "labs_enabled": labs_enabled,
        "mounted_operations": {
            "total": sum(tier_counts.values()),
            **tier_counts,
        },
        "mounted_prefixes": {k: len(v) for k, v in prefixes_by_tier.items()},
        "unclassified_paths": sorted(set(unclassified_paths)),
        "supported_workflow_stages": [f.stage for f in SUPPORTED_CORE_WORKFLOW],
    }


def get_full_product_scope_report(
    fastapi_app: FastAPI,
    *,
    experimental_enabled: bool,
    labs_enabled: bool,
) -> dict[str, Any]:
    """Return full machine-readable product scope, supported features, and route inventory."""
    summary = build_scope_summary(
        fastapi_app,
        experimental_enabled=experimental_enabled,
        labs_enabled=labs_enabled,
    )
    return {
        **summary,
        "primary_workflow": "verify asset -> run scoped scan -> triage evidence -> export report",
        "supported_features": [f.to_dict() for f in SUPPORTED_CORE_WORKFLOW],
        "route_catalog": [entry.to_dict() for entry in ROUTE_PREFIX_CATALOG.values()],
    }
