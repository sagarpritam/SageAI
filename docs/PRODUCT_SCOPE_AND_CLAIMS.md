# SageAI Product Scope, Route Classification & Claims Register

This document defines the supported scope of SageAI, classifies every API route family registered in [`app/main.py`](../app/main.py) and [`app/core/product_scope.py`](../app/core/product_scope.py), and audits high-level claims from [`README.md`](../README.md) and [`CHANGELOG.md`](../CHANGELOG.md) against verified code and automated tests.

---

## 1. Primary Supported Workflow & Feature Set

**Target users:** security engineers and small security teams running defensive assessments on assets they own or are authorized to test.

**Primary supported workflow:**
1. **Identity & Tenant Isolation** (`/auth`, `/org`, `/api-keys`, `/scim`) — Multi-tenant RBAC, PBKDF2-SHA256 passwords, SHA-256 digested API keys with expiry/revocation, and immutable audit logging.
2. **Asset Ownership Verification** (`/assets`, `/api/asm`) — DNS TXT (`_sageai-challenge.<domain>`) and HTTPS `.well-known` challenges guarded by fail-closed SSRF validation (`app/core/ssrf.py`).
3. **Scoped Scan Execution** (`/scan`, `/scans`, `/dast`, `/schedules`) — Passive HTTP/TLS/header/OSINT checks by default; active probing (`allow_active_probes=true`) and DAST require verified asset ownership in both API handlers and Celery/background worker contracts (`app/schemas/scan.py`, `app/tasks.py`).
4. **Findings Triage & Advisory Remediation** (`/reports`, `/explain`, `/autofix`, `/incidents`, `/posture`, `/compliance`) — Human-reviewed finding triage (`new`, `confirmed`, `in_progress`, `fixed`, `accepted_risk`, `false_positive`, `reopened`), expiring/revocable share links with sensitive-field redaction, and explicit-approval patch proposals (`SAGEAI_ENABLE_SAGESTRIKE=false` by default).
5. **OSINT & Threat-Intel Provenance** (`/intelligence`, `/copilot`, `/threat-feed`) — Confirmed scanner evidence preserved independently from external OSINT enrichment and schema-validated advisory AI output.
6. **Automations, Exports & Retention** (`/webhooks`, `/notifications`, `/ci`, `/gdpr`, `/email-reports`, `/integrations`, `/billing`, `/payments`, `/warroom`, `/badge`, `/growth`, `/benchmarks`) — SSRF-checked outbound webhooks, CI gate policies, SARIF/CSV/PDF exports, and org-scoped GDPR retention purges.

---

## 2. Runtime Feature Flags & Route Tiers

Both experimental route tiers are **disabled by default** in [`app/core/config.py`](../app/core/config.py):

| Mode | Flags | Mounted HTTP Operations (Measured Live) | Intended Use |
| :--- | :--- | :--- | :--- |
| **`core-supported` (Default)** | `SAGEAI_ENABLE_EXPERIMENTAL=false`, `SAGEAI_ENABLE_LABS=false`, `NEXT_PUBLIC_ENABLE_LABS=false` | **189 total** (`162 supported`, `13 internal`, `14 deprecated`, `0 experimental`) across 39 prefixes | Recommended production SaaS / defensive security scanner deployment |
| `extended-experimental` | `SAGEAI_ENABLE_EXPERIMENTAL=true`, `SAGEAI_ENABLE_LABS=false` | **416 total** (`162 supported`, `13 internal`, `14 deprecated`, `227 experimental`) across 95 prefixes | Internal R&D and Wave 2–10 prototype validation |
| `full-frontier-labs` | `SAGEAI_ENABLE_EXPERIMENTAL=true`, `SAGEAI_ENABLE_LABS=true`, `NEXT_PUBLIC_ENABLE_LABS=true` | **1,577 total** (`162 supported`, `13 internal`, `14 deprecated`, `1,388 experimental`) across 464 prefixes | Legacy Frontier Labs sandboxes & wave regression suites |

Live per-deployment metrics are exposed dynamically at `GET /health` (summary) and authenticated `GET /product-scope` (full workflow catalog + per-prefix route classification), computed directly from `app.routes`.

### Classification Summary

- **`supported` (32 prefixes, 162 ops):** `auth`, `org`, `api-keys`, `scim`, `assets`, `api/asm`, `scan`, `scans`, `dast`, `schedules`, `reports`, `explain`, `autofix`, `ci`, `intelligence`, `copilot`, `threat-feed`, `notifications`, `webhooks`, `email-reports`, `integrations`, `gdpr`, `posture`, `compliance`, `incidents`, `billing`, `payments`, `warroom`, `badge`, `growth`, `benchmarks`, `product-scope`.
- **`internal` (5 prefixes, 13 ops):** `/` root probe, `/health/*` (liveness, DB readiness, worker fleet), `/metrics/*` (Prometheus + FinOps counters), `/ops/*` (DLQ inspection/replay), `/telemetry/*` (OpenTelemetry trace spans).
- **`deprecated` (2 prefixes, 14 ops, marked `deprecated=True` in OpenAPI):** `/intel` (use `/intelligence`) and `/export` (use `/gdpr/export`).
- **`experimental` (56 non-lab prefixes + Waves 11–104 Frontier Labs, disabled by default):** Non-core research prototypes (`web3-security`, `zkp`, `darkweb-radar`, `labyrinth-honeynet`, `industrial-scada`, `firmware-attestation`, `airgap-llm-guard`, `kyber-mesh-vpn`, `micro-hotpatch`, `cas-redteam`, `enclave`, `pqc`, `ebpf`, etc.) and synthetic Frontier Labs modules (`Waves 11–104`).

---

## 3. README & Changelog Claims Register

| Claim / Capability | Source | Implementation Location | Test / Verification Coverage | Verified Status | Qualification / Action | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Multi-tenant auth, RBAC, digested API keys & fail-closed routes | `README.md`, `SECURITY_AUDIT_REPORT.md` | `app/core/security.py`, `app/routers/auth_routes.py`, `app/routers/apikey_routes.py` | `tests/test_auth.py`, `tests/test_tenant_isolation.py`, `tests/test_phase01_api_key_digest.py`, `tests/test_route_security_contract.py` | **Verified (`supported`)** | Backed by live HTTP/DB regression and unauthenticated 401 contract suite | `auth-security` |
| Ownership-gated scanning & SSRF DNS-pinning guard | `README.md`, Plan Phase 1 | `app/core/ssrf.py`, `app/schemas/scan.py`, `app/tasks.py`, `app/services/asset_inventory/verification_service.py` | `tests/test_phase01_ssrf_and_scope.py`, `tests/test_phase01_worker_scope_contract.py`, `tests/test_phase01_sagestrike_scope_gate.py` | **Verified (`supported`)** | Active probes/DAST/SageStrike gated behind `Asset.is_verified` and `SAGEAI_ENABLE_SAGESTRIKE=false` | `core-scanner` |
| Public share token expiry, revocation & field redaction | Plan Phase 1 | `app/routers/scan_routes.py`, `app/utils/sanitize.py` | `tests/test_phase01_public_share_security.py` | **Verified (`supported`)** | Expiry, `DELETE /scan/{id}/share` revocation, and secret redaction enforced | `core-scanner` |
| OSINT provenance, advisory AI validation & GDPR retention purge | `README.md`, Plan Phases 2–3 | `app/routers/intelligence_hub_routes.py`, `app/routers/gdpr_routes.py`, `app/routers/autofix_routes.py` | `tests/test_phase02_core_workflow_e2e.py`, `tests/test_phase03_osint_and_ai_validation.py`, `tests/test_phase04_retention_and_ops.py`, `tests/test_phase04_sagepatch.py` | **Verified (`supported`)** | AI outputs labeled advisory; patches require explicit human approval | `ai-advisory` / `remediation` |
| "Default production configuration exposes 413 core commercial API routes" / "65 endpoints" | `README.md`, old `/health` | `app/core/config.py`, `app/main.py`, `app/core/product_scope.py` | `tests/test_phase05_product_scope_contract.py` | **Qualified & Reconciled** | Hardcoded counts removed from `/health`; true default is `189` core/internal/compat operations (`416` with `EXPERIMENTAL=true`, `1,577` with `LABS=true`) | `platform-ops` |
| "100% zero false-positive detection" / "100% autonomous mitigation" | `README.md` | `app/services/deception/honeypot_service.py`, `app/services/simulation/cyber_range_simulator.py` | Unit tests with synthetic fixtures only | **Qualified (`experimental`)** | Synthetic unit assertions do not constitute production detection precision guarantees; modules gated off by default | `security-research` |
| Wave 2–10 hardware enclaves, ZKP Groth16, ICS/SCADA micro-firewall, post-quantum VPN | `README.md`, `CHANGELOG.md` | `app/routers/zkp_routes.py`, `app/routers/industrial_scada_routes.py`, `app/routers/kyber_mesh_vpn_routes.py`, etc. | `tests/test_wave2*` – `tests/test_wave10*`, `tests/test_pqc_migration.py` | **Qualified (`experimental`)** | Simulation/protocol-model prototypes, not certified hardware/SCADA/ZK deployments; disabled by default (`SAGEAI_ENABLE_EXPERIMENTAL=false`) | `security-research` |
| Wave 11–104 conceptual systems (e.g. warp anomalies, micro-singularities, planetary GW power dispatch) | `README.md`, `CHANGELOG.md` | `app/routers/wave101_routes.py` – `wave104_routes.py`, etc. | `tests/test_wave11*` – `tests/test_wave104*` | **Unverified Conceptual Sandbox (`experimental`)** | Non-physical mathematical/conceptual API simulations kept only for legacy compatibility; disabled by default (`SAGEAI_ENABLE_LABS=false`) | `frontier-labs` |

---

## 4. SageStrike Isolation & Human-Approval Governance

- **SageStrike Component Decision (`sagestrike/`):** Excluded from the default core SaaS scanner (`core-supported`) and maintained strictly as a **separately governed opt-in component** (`SAGEAI_ENABLE_SAGESTRIKE=false` by default in `app/core/config.py`, `docker-compose.prod.yml`, and `.github/workflows/deploy.yml`).
- **SageStrike Isolation & Release Gates:**
  1. Isolated container/runtime definition under `sagestrike/Dockerfile` and `sagestrike/docker-compose.yml` rather than shared core request paths.
  2. Fail-closed runtime policy (`sagestrike/exploit_engine.py`): disabled unless `SAGEAI_ENABLE_SAGESTRIKE=true` (or `enabled=True`), `authorized=True`, `allow_active_payloads=True`, exact non-wildcard target entry in `authorized_scope`, and public-IP SSRF/DNS check pass (`tests/test_phase01_sagestrike_scope_gate.py`).
- **Human-Approved Remediation Policy (`app/routers/autofix_routes.py`, `app/services/tools/github_pr_tool.py`, `app/services/ci_gate_service.py`):**
  - All remediation paths (`POST /autofix/propose`, `POST /autofix/run`, and CI Gate remediation triggers) default strictly to `propose_only=True`, queuing validated candidates into `RemediationPatch` (`status="proposed"`).
  - Creating GitHub branches, commits, or Pull Requests requires explicit human review (`POST /autofix/patches/{id}/approve`) by an `admin`, `reviewer`, or `lead` role with immutable `AuditLog` tracking.
