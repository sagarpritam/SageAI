# Security Policy — SageAI

SageAI is committed to building secure, autonomous threat intelligence and offensive/defensive cybersecurity tools. We take software security, secret protection, and vulnerability disclosures seriously.

---

## 1. Supported Versions

Security updates and patches are actively applied to the following versions:

| Version | Supported | Security Policy |
| :--- | :--- | :--- |
| **14.0.0 (Current `main`)** | :white_check_mark: | Active security patches, automated CI lint/SAST/contract gates |
| **< 14.0.0** | :x: | Deprecated. Please upgrade to latest `main`. |

---

## 2. Reporting a Vulnerability

If you discover a potential security vulnerability within SageAI, **please do not disclose it publicly** via GitHub issues or discussions.

1. **Email Reports**: Send vulnerability details to `security@sageai.internal` or `sagarpritam@users.noreply.github.com`.
2. **Encrypted Submissions**: For sensitive proof-of-concept exploits, attach a PGP-encrypted report or request our public key via email.
3. **Information to Include**:
   - Description of the vulnerability and attack vector.
   - Exact steps or minimal script to reproduce the issue.
   - Affected endpoints, parameters, or components.
   - Potential impact (e.g., Privilege Escalation, SSRF, Information Leak).
4. **Response Timelines**:
   - **Initial Acknowledgement**: Within 24–48 hours.
   - **Triage & Severity Assessment**: Within 72 hours.
   - **Remediation & Patch Deployment**: Critical issues are prioritized for release within 7 days.

---

## 3. Security Baseline & Architecture Controls

SageAI enforces rigorous defense-in-depth across the entire full-stack architecture:

### Authentication & Authorization
- **Cryptographic Password Storage**: PBKDF2-SHA256 with 600,000 iterations (`min_rounds=600000`) and automatic hash upgrade detection (`needs_rehash`) on login.
- **Role-Based Access Control (RBAC)**: Organization roles (`admin`, `lead`, `reviewer`, `member`). Organization management (invites, API keys, policies) requires `admin`; SagePatch patch approval and rejection accept `admin`, `lead`, or `reviewer`.
- **Tenant Isolation**: Multi-tenant database querying filters tenant resources by `organization_id` derived from verified JWT tokens or scoped API keys.

### Data Protection & Secrets Handling
- **Zero Raw Secrets in Source**: Credentials and private keys are supplied via environment variables or secret vaults; Trivy secret scanning runs in CI.
- **At-Rest Token Encryption**: Third-party integration tokens (GitHub, Shodan, Censys, NVIDIA) are encrypted using Fernet (`AES-128-CBC + HMAC-SHA256`) before database persistence when an encryption key is configured.
- **Dynamic Key Handling**: Production validation (`settings.validate_production()`) checks `SECRET_KEY` and critical configuration at startup.

### API & Endpoint Defense
- **Route-Level Rate Limiting**: SlowAPI token-bucket limiters guard authentication (`/auth/register` 60/min, `/auth/login` 30/min), scan endpoints, and organization APIs.
- **SSRF Validation (Core Scanner & Webhooks)**: `is_safe_webhook_url` rejects RFC 1918 private IPs, loopback (`127.0.0.0/8`), link-local / cloud metadata (`169.254.169.254`), and unsafe schemes on initial target/webhook validation. *(Hardening roadmap — Phase 1: enforce DNS resolution pinning and redirect-target IP validation across all outbound `httpx` scanner clients, and make domain ownership verification the default for active scans.)*
- **Experimental Modules Feature Gate**: Speculative/research endpoints are disabled in default production configuration (`SAGEAI_ENABLE_LABS=false`), enforced by automated CI route-security contract tests.
- **Production Information Shielding**: OpenAPI / Swagger documentation (`/docs`, `/redoc`, `/openapi.json`) is disabled in production environments (`ENV=production`).

### Frontend & XSS Protections
- **Markdown & HTML Sanitization**: User-facing markdown formatting HTML-escapes raw strings prior to tag rendering to prevent DOM-based XSS.
- **Strict Content-Security-Policy (CSP)**: Injected via Next.js proxy middleware alongside `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `HSTS`.

---

## 4. Automated DevSecOps Continuous Security Loop

All commits and pull requests undergo automated parallel scanning in GitHub Actions:
- **SAST**: Bandit security analysis with zero-tolerance high/critical thresholds.
- **Secrets Audit**: TruffleHog OSS full-history scanning & SageAI SecretScanner.
- **SCA**: Automated multi-language dependency auditing with `pip-audit` (Python) and `npm audit` (Node.js).
- **Closed-Loop Auto-Remediation**: Failing policy checks automatically notify SecOps channels and trigger SagePatch automated remediation pull requests.
