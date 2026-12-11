# SageAI — Enterprise Production Deployment Guide

> **Canonical Supported Production Path:** Deploy **stateless `sage-web` on Vercel** (root [`vercel.json`](vercel.json) + [`.vercelignore`](.vercelignore)) paired with **backend, Celery workers, PostgreSQL 16, and Redis 7 via [`docker-compose.prod.yml`](docker-compose.prod.yml)** (with `SAGEAI_ENABLE_EXPERIMENTAL=false`, `SAGEAI_ENABLE_LABS=false`, `SAGEAI_ENABLE_SAGESTRIKE=false`, `NEXT_PUBLIC_ENABLE_LABS=false`). Keep durable scan jobs out of Vercel serverless handlers.
> See [`docs/DEPLOYMENT_AND_OPERATIONS.md`](docs/DEPLOYMENT_AND_OPERATIONS.md) for the operational runbook and CI-generated `release-metrics.json`.

---

## 1. Canonical Backend & Worker Deployment (`docker-compose.prod.yml`)

Run the stateful backend, Celery workers, PostgreSQL, Redis, and Caddy TLS reverse proxy on a Linux VM/VPS (AWS EC2, GCP Compute Engine, DigitalOcean, Hetzner):

```bash
# 1. Clone repository
git clone https://github.com/sagarpritam/SageAI.git && cd SageAI

# 2. Configure production environment
cp .env.production.example .env.production
# Fill in required production secrets (DOMAIN, POSTGRES_PASSWORD, SECRET_KEY, etc.)

# 3. Launch full stack in production mode
docker compose -f docker-compose.prod.yml --env-file .env.production up -d --build

# 4. Apply database migrations
docker compose -f docker-compose.prod.yml exec backend python scripts/migrate.py
```

### Full-Stack Service Map

| Service | Container | Internal Port | External Access | Healthcheck |
| :--- | :--- | :--- | :--- | :--- |
| **Caddy** | `caddy:2-alpine` | `80, 443` | `https://${DOMAIN}`, `https://api.${DOMAIN}` | Automatic TLS |
| **Frontend** | Next.js 16 Standalone | `3000` | Via Caddy `https://${DOMAIN}` | Node.js HTTP 200 |
| **Backend** | FastAPI + Gunicorn | `8000` | Via Caddy `https://api.${DOMAIN}` | `curl http://localhost:8000/health` |
| **Worker Fleet** | Celery Async Engine | N/A (Internal) | N/A | Process supervisor |
| **Database** | PostgreSQL 16 Alpine | `5432` | Internal bridge only | `pg_isready -U sageai` |
| **Cache/Queue** | Redis 7 Alpine | `6379` | Internal bridge only | `redis-cli ping` |

---

## 2. Serverless Frontend Deployment (Vercel)

The Next.js 16 frontend (`sage-web`) is optimized for Vercel deployment with Turbopack, standalone static generation, and edge routing.

### Steps to Deploy on Vercel

1. Import repository on [Vercel](https://vercel.com/new).
2. Keep **Root Directory** at repo root (`.`) to use the root [`vercel.json`](vercel.json) monorepo config (`cd sage-web && npm run build`) paired with [`.vercelignore`](.vercelignore) — or set Root Directory to `sage-web` for standalone Next.js builds.
3. Set **Framework Preset** to `Next.js`.
4. Add Environment Variables:
   - `BACKEND_URL`: `https://api.yourdomain.com` (Your FastAPI production backend)
   - `INTERNAL_SERVICE_KEY`: Shared secret matching your FastAPI backend `INTERNAL_SERVICE_KEY`
   - `NEXT_PUBLIC_APP_URL`: Canonical frontend URL (e.g., `https://sageai-security-platform.vercel.app`) for SEO metadata, `sitemap.xml`, and share links
   - `STRIPE_SECRET_KEY`: `sk_live_...`
   - `STRIPE_WEBHOOK_SECRET`: `whsec_...`
   - `STRIPE_PRO_PRICE_ID`: `price_...`
   - `GOOGLE_GENERATIVE_AI_API_KEY`: `AIza...`
5. Click **Deploy**. Route counts and build status are recorded automatically by CI in the `release-metrics` artifact (`scripts/generate_release_metrics.py`) rather than maintained by hand.

> [!TIP]
> Root [`vercel.json`](vercel.json) and path-anchored [`.vercelignore`](.vercelignore) (`/app/`, `/api/`, `/scripts/`, `/tests/`) ensure backend exclusions never strip `sage-web/src/app/**` or `sage-web/scripts/**` from the Vercel serverless bundle.

---

## 3. Celery Worker Fleet Scaling

Asynchronous vulnerability scans, deep reconnaissance, and SagePatch remediation runs are processed via the Celery worker fleet:

```bash
# Scale worker fleet dynamically to 4 concurrent worker containers
docker compose -f docker-compose.prod.yml up -d --scale worker=4
```

### Worker Queue Topology

- `scans`: Heavy parallel DAST & port scanners (Nmap, Nuclei, ZAP).
- `recon`: Subfinder and OSINT discovery sweeps.
- `remediation`: Deterministic `SagePatch` diff generation & AST validation.
- `alerts`: Real-time notification dispatch (Slack, Discord, MS Teams, Webhooks).

---

## 4. Secondary / Non-Canonical Deployment Templates (`k8s/`, `render.yaml`, `railway.*`)

> [!NOTE]
> The primary supported production path is `docker-compose.prod.yml` + Vercel (`sage-web`). Kubernetes (`k8s/`), Render (`render.yaml`), Railway (`railway.json`), and `docker/docker-compose.yml` are provided as secondary community/reference manifests.

For Kubernetes clusters (GKE, EKS, AKS):

```bash
# 1. Create namespace, secrets, and ConfigMap
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/config.yaml

# 2. Deploy stateful backing services (or use Cloud SQL / Supabase / ElastiCache)
kubectl apply -f k8s/database.yaml

# 3. Deploy application fleet with HPA autoscalers and Ingress
kubectl apply -f k8s/backend.yaml
kubectl apply -f k8s/worker.yaml
kubectl apply -f k8s/frontend.yaml
kubectl apply -f k8s/ingress.yaml
```

---

## 5. Required Environment Variables Checklist

### Core Infrastructure

- `DATABASE_URL`: `postgresql+asyncpg://sageai:PASSWORD@postgres:5432/sageai`
- `REDIS_URL`: `redis://redis:6379/1`
- `SECRET_KEY`: High-entropy 64-character secret for JWT tokens (`openssl rand -hex 32`)
- `INTERNAL_SERVICE_KEY`: Key for backend-to-worker token authentication
- `CORS_ORIGINS`: Comma-separated allowed frontend domains (`https://yourdomain.com`)

### Rate Limits (Default Enterprise Quotas)

- `RATE_LIMIT`: `1200/minute`
- `RATE_LIMIT_BURST`: `600/minute`
- `RATE_LIMIT_SCAN`: `120/minute`
- `RATE_LIMIT_AUTH`: `60/minute`

### AI & Threat Intelligence (Multi-Model Council & Defense Grid)

- `OPENAI_API_KEY`: OpenAI o1/o3 and GPT-4o reasoning
- `ANTHROPIC_API_KEY`: Claude 3.7 Sonnet / Opus static AST reasoning and patch synthesis
- `GEMINI_API_KEY`: Google Gemini 2.5 Pro massive-context repository analysis
- `DEEPSEEK_API_KEY`: DeepSeek R1 complex non-linear attack path reasoning
- `NVIDIA_API_KEY`: NVIDIA Nemotron 70B & Llama Guard adversarial red-teaming
- `AI_GATEWAY_API_KEY`: Vercel / Edge AI Gateway routing key
- `SHODAN_API_KEY`: Shodan OSINT integration
- `CENSYS_API_ID` & `CENSYS_API_SECRET`: Censys attack surface discovery

---

## 6. Post-Deployment Verification & Healthchecks

Run these verification checks immediately after deploying:

```bash
# 1. API Health & Measured Product Scope Check
curl -i https://api.yourdomain.com/health
# HTTP/2 200 {"status": "healthy", "product_scope_mode": "core-supported", ...}

# 2. Operational Metrics Scorecard (authenticated)
curl -i https://api.yourdomain.com/metrics/operations -H "Authorization: Bearer <TOKEN>"
# Verifies Celery worker queue depth, Alert SLA latency, Threat freshness, and SagePatch velocity

# 3. Distributed Tracing Smoke Test (authenticated)
curl -i https://api.yourdomain.com/telemetry/traces -H "Authorization: Bearer <TOKEN>"
# Verifies W3C trace ring buffer storage

# 4. Prometheus Scrape Target
curl -i https://api.yourdomain.com/metrics
# Exposes standard OpenTelemetry/Prometheus metrics for Grafana
```

---

## 7. Zero-Downtime Database Migration Procedure

When deploying new database models (e.g., `remediation_patches` or `audit_logs`):

```bash
# Run migration without taking down services
docker compose -f docker-compose.prod.yml exec backend alembic upgrade head

# Verify active revision
docker compose -f docker-compose.prod.yml exec backend alembic current
```

---

## 8. Optional Experimental Research Modules (Disabled by Default)

Experimental research routes (`/consensus/*`, `/deep-analysis/*`, `/malware/*`, `/rules/*`, `/deception/*`, `/intrusion/*`) return `404` in canonical `core-supported` production deployments unless explicitly opted in with `SAGEAI_ENABLE_EXPERIMENTAL=true`. See [`docs/PRODUCT_SCOPE_AND_CLAIMS.md`](docs/PRODUCT_SCOPE_AND_CLAIMS.md) for route classification and verification status.
