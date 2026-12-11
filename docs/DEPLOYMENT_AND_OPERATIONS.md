# SageAI Deployment, Operations & Controlled Release Runbook

> **Canonical Production Topology:** Stateless **Next.js (`sage-web`) on Vercel** (`vercel.json` + `.vercelignore`) + separately operated **FastAPI, Celery Workers, PostgreSQL 16, and Redis 7 via [`docker-compose.prod.yml`](../docker-compose.prod.yml)** with `SAGEAI_ENABLE_EXPERIMENTAL=false`, `SAGEAI_ENABLE_LABS=false`, `SAGEAI_ENABLE_SAGESTRIKE=false`, and `NEXT_PUBLIC_ENABLE_LABS=false`. Keep durable/background scan work out of Vercel request handlers. Secondary templates (`render.yaml`, `railway.json`, `k8s/`, `docker/docker-compose.yml`) are non-canonical reference configurations.

> **Canonical Dependency Manifests:** Python runtime dependencies live in `requirements.txt` (dev/CI tools in `requirements-dev.txt`); frontend dependencies are locked in `sage-web/package-lock.json`.

> **CI Release Truth:** Authoritative release counts (version, Alembic head, mounted core route count, and pytest results) are generated in CI by [`scripts/generate_release_metrics.py`](../scripts/generate_release_metrics.py) (`release-metrics` workflow artifact) rather than maintained by hand.

This runbook documents installation, configuration, supported scan types, authorization requirements, data retention, backup/migration verification, rollback, and incident reporting for SageAI.

---

## 1. Local & Production Setup

### Backend (FastAPI + Python 3.11+)
```bash
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Required environment variables for production:
- `ENVIRONMENT=production`
- `DATABASE_URL` — PostgreSQL connection string (`postgresql+asyncpg://...`)
- `SECRET_KEY` — Strong random JWT signing key (fail-closed in production)
- `ENCRYPTION_KEY` — Fernet key for encrypting stored integration secrets
- `CORS_ORIGINS` — Comma-separated allowed frontend origins
- `REDIS_URL` — Redis URL for rate limiting, caching, and ARQ background worker queues (optional in single-instance dev, recommended for production)
- `NVIDIA_API_KEY` or `OPENAI_API_KEY` — Optional AI provider key for advisory triage & report summaries (scans degrade gracefully to deterministic fallback templates when unset)
- `SAGEAI_ENABLE_LABS=false` — Keep experimental Frontier Labs tabs hidden in core security deployments

### Frontend (`sage-web`, Next.js 16)
```bash
cd sage-web
npm ci
npm run build
npm run start
```

Required frontend environment variables:
- `BACKEND_URL` — Internal/private URL of the FastAPI backend
- `NEXT_PUBLIC_ENABLE_LABS=false` — Matches backend lab gating
- `NEXT_PUBLIC_WS_URL` — WebSocket origin (`wss://...`) for live scan feeds

---

## 2. Supported Scan Types, Authorization & Limitations

1. **Passive Assessment (Default: `allow_active_probes=false`)**
   - HTTP/TLS configuration checks, security header checks (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, etc.), and passive OSINT enrichment (`crt.sh`, DNS, NVD/CVE, Shodan when configured).
   - Safe for authorized external targets without active payload injection.

2. **Active Vulnerability Probing (`allow_active_probes=true`)**
   - Enables bounded XSS and SQLi probes against the target.
   - **Authorization Requirement:** Strictly gated by verified asset ownership (`Asset.is_verified == True`). Unverified targets return `403 Forbidden`.
   - **Ownership Verification:** Users register a domain in **Dashboard → ASM** (`POST /api/assets/discover`) and verify ownership via either:
     - DNS TXT record on `_sageai-challenge.<domain>`, or
     - HTTP file at `https://<domain>/.well-known/sageai-challenge.txt`.

3. **SSRF & Outbound Protections**
   - All outbound scan and verification requests pass through `app/core/ssrf.py` (`validate_public_url` and `create_safe_async_client`), blocking loopback, private/RFC1918, link-local (`169.254.169.254`), `.local`/`.internal` hostnames, and redirect hops to restricted targets.

4. **Advisory AI Output**
   - AI-generated triage and remediation guidance is schema-validated and marked `advisory: true` with an explicit `advisory_notice`. Confirmed scanner evidence is preserved separately and never overwritten.

---

## 3. Data Retention, Privacy & Deletion

- **Retention Policy Inspection:** `GET /gdpr/retention` (`GET /api/gdpr/retention`) returns the organization's configured retention policy.
- **Retention Purge:** Organization admins can purge expired scans, findings, and audit/event records beyond the retention window via `POST /gdpr/retention/purge` (also available in **Settings → Data Export & Retention**).
- **Data Export & Account Erasure:** Users can export personal/org data (`GET /gdpr/export`) and request erasure (`DELETE /gdpr/erase`).

---

## 4. Verification, Backups, Migrations & Rollback

### Backup, Restore & Migration Rollback Gate
Run before and after schema upgrades (also enforced in `.github/workflows/ci.yml`):
```bash
python scripts/verify_backup_and_migrations.py --run-migration-drill
```
This verifies:
- `alembic upgrade head` + `alembic check` on a clean database (zero ORM drift)
- Row-level database backup snapshot & restore integrity (`PRAGMA integrity_check` + sentinel row recovery)
- Clean migration rollback (`alembic downgrade -1`) and idempotent re-upgrade (`alembic upgrade head && alembic check`)

### Readiness Probes, Structured Metrics, SLOs & Alert Runbook
- `GET /health/ready` (`GET /health/db`): fail-closed database connection & latency probe (returns HTTP `503` when unreachable).
- `GET /health/worker`: Celery/Redis broker connectivity (`execution_mode`: `celery_broker` vs `local_async_fallback`), active worker count, and pending DLQ count (returns HTTP `503` when `strict=true` and degraded).
- `GET /metrics/operations` (authenticated): exposes `scan_fleet.queue_delay_ms` (`p50`, `p95`, `avg`), `duration_ms`, `error_rate`, `total_retries`, `osint_source_coverage`, `cost_per_scan_usd`, evaluated `alerts.active`, and runtime-measured `slos` (`insufficient_data` when zero samples exist—never fabricated metrics):
  - **Defined SLO Targets (`slos.targets`):**
    - `scan_queue_delay_p95_ms`: `<= 5000.0 ms` (mitigate by scaling Celery workers).
    - `scan_completion_rate`: `>= 0.95` across finished scans (mitigate by inspecting `/ops/dlq` & worker DNS/SSRF failures).
    - `alert_dispatch_p95_ms`: `<= 1000.0 ms` when alert dispatches occur (mitigate by checking slow webhook endpoints).
    - `threat_feed_freshness_hours`: `<= 24.0 hours` (mitigate via `POST /threat-feed/sync` and CISA/NVD egress check).
    - `worker_dlq_pending`: `== 0` jobs (mitigate via `/ops/dlq` inspection & replay).
    - `production_broker_availability`: `true` when `ENV=production` (mitigate by restoring Redis/`REDIS_URL`).
  - `dlq_pending_alert`: Inspect via `GET /ops/dlq` (admin) and replay transient failures via `POST /ops/dlq/{job_id}/replay`.
  - `scan_error_rate_high` (`> 25%` across `>= 4` finished scans): Check worker logs, SSRF/DNS resolver health, and `/health/worker`.
  - `queue_backlog_high` (`>= 25` queued scans): Scale Celery workers (`docker compose -f docker-compose.prod.yml up -d --scale worker=4`) and confirm Redis connectivity.
  - `threat_feed_stale` (`> 24h` since feed sync): Trigger `POST /threat-feed/sync` or check egress to NVD/CISA KEV.
  - `broker_offline_in_production`: Restore `redis` container / check `REDIS_URL`.

### Live Deployment Smoke Verification
```bash
python scripts/verify_live_deploy.py --backend-url https://api.example.com --frontend-url https://app.example.com --check-worker
```
Verifies `/health`, `/health/ready`, `/health/worker`, `/org/plans`, fail-closed auth on `/org/plan` & `/scans`, and frontend `/api/health` availability.

### Rollback Procedure
1. Roll back the application image/deployment to the previous tagged release on Render/Vercel/Cloud Run.
2. If a schema migration must be reverted:
   ```bash
   alembic downgrade -1
   ```
3. Re-run `python scripts/verify_live_deploy.py` to confirm `/health` and `/ready` return `200 OK`.

---

## 5. Incident Reporting & Security Contacts

- Report security vulnerabilities, unauthorized scan reports, or credential exposure per [SECURITY.md](../SECURITY.md).
- Every scan initiation, asset verification, finding triage change, patch approval/rejection, API key lifecycle event, and retention purge is recorded in `AuditLog` (`GET /org/audit-logs`).
