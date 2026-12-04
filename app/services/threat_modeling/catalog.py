"""Static STRIDE threat catalog and baseline architecture templates."""

from typing import Any, Dict, List

# 24-Vector Enterprise STRIDE Knowledge Base (4 per category)
STRIDE_KNOWLEDGE_BASE: List[Dict[str, Any]] = [
    # ------------------ SPOOFING ------------------
    {
        "category": "Spoofing",
        "title": "API Authentication Bypass & Token Forgery",
        "component_type": "API_GATEWAY",
        "description": "Adversary exploits weak signature verification, missing JWT validation, or algorithm confusion to spoof high-privileged identity.",
        "mitre_attack": "T1078.004",
        "dread": {
            "damage": 9,
            "reproducibility": 8,
            "exploitability": 7,
            "affected_users": 9,
            "discoverability": 8,
        },
        "remediation": "Enforce RS256/ES256 asymmetric cryptographic JWT validation with JWKS caching and strict aud/iss claim checking.",
        "patch_type": "FASTAPI_AUTH_GUARD",
    },
    {
        "category": "Spoofing",
        "title": "Session Token Hijacking & Replay Attack",
        "component_type": "EDGE_SERVICE",
        "description": "Unencrypted session tokens or missing token binding allows man-in-the-middle interception and session replay.",
        "mitre_attack": "T1552.001",
        "dread": {
            "damage": 8,
            "reproducibility": 7,
            "exploitability": 6,
            "affected_users": 8,
            "discoverability": 7,
        },
        "remediation": "Implement SameSite=Strict, Secure, HttpOnly cookie flags, rotating refresh tokens, and TLS 1.3 channel binding.",
        "patch_type": "COOKIE_HARDENING",
    },
    {
        "category": "Spoofing",
        "title": "Missing Mutual TLS (mTLS) in Service Mesh",
        "component_type": "MESSAGE_BUS",
        "description": "Internal microservice-to-microservice gRPC/REST communication operates over plaintext HTTP without cryptographic peer attestation.",
        "mitre_attack": "T1557",
        "dread": {
            "damage": 8,
            "reproducibility": 8,
            "exploitability": 6,
            "affected_users": 9,
            "discoverability": 7,
        },
        "remediation": "Deploy Wireguard / Envoy-based SPIFFE/SPIRE mTLS service mesh with automatic ephemeral X.509 certificate rotation.",
        "patch_type": "MTLS_ENFORCEMENT",
    },
    {
        "category": "Spoofing",
        "title": "DNS & Route Poisoning / Host Header Spoofing",
        "component_type": "API_GATEWAY",
        "description": "Adversary manipulates HTTP Host or X-Forwarded-Host headers to poison cache entries or hijack password reset redirection flows.",
        "mitre_attack": "T1557.001",
        "dread": {
            "damage": 7,
            "reproducibility": 8,
            "exploitability": 7,
            "affected_users": 6,
            "discoverability": 8,
        },
        "remediation": "Validate Host headers against explicit allowlists and reject untrusted X-Forwarded-* headers at load balancer.",
        "patch_type": "HOST_HEADER_VALIDATION",
    },
    # ------------------ TAMPERING ------------------
    {
        "category": "Tampering",
        "title": "Database Query Parameter Tampering / SQL Injection",
        "component_type": "DATA_STORE",
        "description": "Adversary injects malicious SQL/NoSQL fragments into unfiltered API inputs to extract or alter persistent records.",
        "mitre_attack": "T1190",
        "dread": {
            "damage": 9,
            "reproducibility": 9,
            "exploitability": 8,
            "affected_users": 8,
            "discoverability": 8,
        },
        "remediation": "Enforce strict parameterized queries via SQLAlchemy ORM, Pydantic type validation schemas, and least-privilege DB users.",
        "patch_type": "SQL_PARAM_ENFORCEMENT",
    },
    {
        "category": "Tampering",
        "title": "Insecure Object Deserialization & Binary Tampering",
        "component_type": "CORE_SERVICE",
        "description": "Deserialization of untrusted Python pickle, Java gadgets, or YAML inputs leads to remote code execution and state corruption.",
        "mitre_attack": "T1059",
        "dread": {
            "damage": 10,
            "reproducibility": 7,
            "exploitability": 6,
            "affected_users": 9,
            "discoverability": 6,
        },
        "remediation": "Replace dynamic serialization formats with typed JSON / Protocol Buffers and prohibit pickle/yaml.load.",
        "patch_type": "SAFE_DESERIALIZATION",
    },
    {
        "category": "Tampering",
        "title": "Webhook State Manipulation / Missing HMAC Signature",
        "component_type": "EDGE_SERVICE",
        "description": "Inbound webhook callbacks (e.g. payment confirmations, Git events) accept unverified payloads without HMAC-SHA256 signature checks.",
        "mitre_attack": "T1565",
        "dread": {
            "damage": 9,
            "reproducibility": 8,
            "exploitability": 8,
            "affected_users": 7,
            "discoverability": 8,
        },
        "remediation": "Compute and verify HMAC-SHA256 signatures with timing-safe string comparison on all incoming webhook payloads.",
        "patch_type": "HMAC_VERIFIER",
    },
    {
        "category": "Tampering",
        "title": "API Request Parameter Tampering (Mass Assignment)",
        "component_type": "CORE_SERVICE",
        "description": "Adversary injects administrative fields (e.g., is_admin: true, role: superuser) during profile or organization updates.",
        "mitre_attack": "T1565.002",
        "dread": {
            "damage": 8,
            "reproducibility": 9,
            "exploitability": 8,
            "affected_users": 7,
            "discoverability": 8,
        },
        "remediation": "Use explicit Pydantic DTO schemas with field allowlisting; reject unmodeled fields with extra='forbid'.",
        "patch_type": "DTO_ALLOWLIST",
    },
    # ------------------ REPUDIATION ------------------
    {
        "category": "Repudiation",
        "title": "Unlogged High-Impact Administrative Action",
        "component_type": "CORE_SERVICE",
        "description": "Critical administrative configuration updates or data deletions occur without immutable audit logging, preventing forensic attribution.",
        "mitre_attack": "T1565.001",
        "dread": {
            "damage": 7,
            "reproducibility": 8,
            "exploitability": 6,
            "affected_users": 5,
            "discoverability": 6,
        },
        "remediation": "Anchor all administrative state changes into the SageAI SHA-256 Merkle audit ledger with non-repudiation cryptographic receipts.",
        "patch_type": "MERKLE_AUDIT_HOOK",
    },
    {
        "category": "Repudiation",
        "title": "Log Injection & Audit Trail Forgery",
        "component_type": "API_GATEWAY",
        "description": "Adversary injects carriage return / newline characters (CRLF) into query parameters to forge bogus syslog records.",
        "mitre_attack": "T1070",
        "dread": {
            "damage": 6,
            "reproducibility": 8,
            "exploitability": 7,
            "affected_users": 4,
            "discoverability": 7,
        },
        "remediation": "Sanitize log inputs with structured JSON logging and strip ASCII control codes ($<0x20$) before emission.",
        "patch_type": "STRUCTURED_LOG_SANITIZER",
    },
    {
        "category": "Repudiation",
        "title": "Anonymous Sensitive State Transitions",
        "component_type": "DATA_STORE",
        "description": "Database updates or deletions are performed using a generic shared database service account without recording the initiating user ID.",
        "mitre_attack": "T1078",
        "dread": {
            "damage": 7,
            "reproducibility": 9,
            "exploitability": 6,
            "affected_users": 6,
            "discoverability": 6,
        },
        "remediation": "Inject actor and tenant context into database session tags (`SET LOCAL app.current_user_id = ...`) on every transaction.",
        "patch_type": "DB_SESSION_CONTEXT",
    },
    {
        "category": "Repudiation",
        "title": "Absence of Cryptographic Nonce in Critical Actions",
        "component_type": "CORE_SERVICE",
        "description": "High-consequence financial transactions or key revocations lack single-use nonces or idempotency keys, allowing disputed actions.",
        "mitre_attack": "T1565.001",
        "dread": {
            "damage": 7,
            "reproducibility": 7,
            "exploitability": 6,
            "affected_users": 5,
            "discoverability": 7,
        },
        "remediation": "Require unique cryptographically signed Idempotency-Key headers with Redis sliding-window TTL validation.",
        "patch_type": "IDEMPOTENCY_FILTER",
    },
    # ------------------ INFORMATION DISCLOSURE ------------------
    {
        "category": "Information Disclosure",
        "title": "Zero-Egress Boundary Violation & Secret Leakage in Logs",
        "component_type": "EDGE_SERVICE",
        "description": "High-entropy secrets, API keys, or raw PII egress outside sovereign regional boundaries in cleartext exception traces or telemetry.",
        "mitre_attack": "T1048",
        "dread": {
            "damage": 8,
            "reproducibility": 7,
            "exploitability": 7,
            "affected_users": 9,
            "discoverability": 7,
        },
        "remediation": "Deploy SageAI Zero-Egress Secret Scrubber and AES-256-GCM envelope encryption at client boundary before transmission.",
        "patch_type": "ZERO_EGRESS_SCRUBBER",
    },
    {
        "category": "Information Disclosure",
        "title": "Cloud Metadata Service SSRF (169.254.169.254)",
        "component_type": "API_GATEWAY",
        "description": "Server-Side Request Forgery allows adversary to query cloud IMDSv1 to extract temporary IAM credentials and node metadata.",
        "mitre_attack": "T1552.005",
        "dread": {
            "damage": 10,
            "reproducibility": 8,
            "exploitability": 8,
            "affected_users": 9,
            "discoverability": 8,
        },
        "remediation": "Enforce IMDSv2 token-backed metadata access, block link-local CIDR (169.254.0.0/16) in egress firewall, and sanitize URLs.",
        "patch_type": "SSRF_EGRESS_FILTER",
    },
    {
        "category": "Information Disclosure",
        "title": "Unauthenticated Health/Debug Information Exposure",
        "component_type": "API_GATEWAY",
        "description": "Internal diagnostic endpoints (/debug/vars, /actuator/env, /metrics) expose database strings, environment variables, and stack traces.",
        "mitre_attack": "T1082",
        "dread": {
            "damage": 8,
            "reproducibility": 9,
            "exploitability": 9,
            "affected_users": 7,
            "discoverability": 9,
        },
        "remediation": "Bind metrics and debug endpoints to internal loopback interfaces or protect with strict admin RBAC authorization.",
        "patch_type": "METRICS_RBAC_GUARD",
    },
    {
        "category": "Information Disclosure",
        "title": "Cleartext Database Wire Transmission (Missing SSL)",
        "component_type": "DATA_STORE",
        "description": "Microservices communicate with PostgreSQL or Redis without enforcing SSL/TLS wire encryption (`sslmode=require`).",
        "mitre_attack": "T1040",
        "dread": {
            "damage": 8,
            "reproducibility": 8,
            "exploitability": 6,
            "affected_users": 8,
            "discoverability": 6,
        },
        "remediation": "Enforce `sslmode=verify-full` with custom CA certificate pinning on all database connection strings.",
        "patch_type": "TLS_WIRE_PINNING",
    },
    # ------------------ DENIAL OF SERVICE ------------------
    {
        "category": "Denial of Service",
        "title": "Unbounded API Request Rate & Resource Exhaustion",
        "component_type": "API_GATEWAY",
        "description": "Adversary sends high-volume concurrent requests or malicious payloads causing CPU, memory, or DB connection pool starvation.",
        "mitre_attack": "T1498",
        "dread": {
            "damage": 8,
            "reproducibility": 9,
            "exploitability": 9,
            "affected_users": 9,
            "discoverability": 9,
        },
        "remediation": "Implement distributed SlowAPI rate-limiting, connection pool queuing, and request body size limits ($<10$ MB).",
        "patch_type": "DISTRIBUTED_RATE_LIMITER",
    },
    {
        "category": "Denial of Service",
        "title": "Regular Expression Denial of Service (ReDoS)",
        "component_type": "CORE_SERVICE",
        "description": "Catastrophic backtracking in nested regex patterns triggered by crafted user strings freezes Python event loop threads.",
        "mitre_attack": "T1499",
        "dread": {
            "damage": 8,
            "reproducibility": 9,
            "exploitability": 8,
            "affected_users": 8,
            "discoverability": 8,
        },
        "remediation": "Audit regexes with Google RE2 or linear-time finite automata; set strict input length bounds before evaluation.",
        "patch_type": "RE2_REGEX_GUARD",
    },
    {
        "category": "Denial of Service",
        "title": "Database Connection Pool Starvation via Slow Queries",
        "component_type": "DATA_STORE",
        "description": "Unindexed complex table scans lock database connections, exhausting asyncpg connection pool and causing 504 Gateway Timeouts.",
        "mitre_attack": "T1499.004",
        "dread": {
            "damage": 8,
            "reproducibility": 8,
            "exploitability": 7,
            "affected_users": 9,
            "discoverability": 7,
        },
        "remediation": "Enforce `statement_timeout = '3000ms'`, pool overflow limits, and continuous slow query monitoring.",
        "patch_type": "QUERY_TIMEOUT_CONFIG",
    },
    {
        "category": "Denial of Service",
        "title": "Unbounded File Upload & Disk Space Depletion",
        "component_type": "EDGE_SERVICE",
        "description": "Multipart upload handlers accept streaming data directly to ephemeral disk storage without checking Content-Length or magic byte headers.",
        "mitre_attack": "T1499.003",
        "dread": {
            "damage": 7,
            "reproducibility": 8,
            "exploitability": 8,
            "affected_users": 7,
            "discoverability": 8,
        },
        "remediation": "Stream uploads directly to object storage (Vercel Blob / S3) with hard 25 MB stream limits and clamav scanning.",
        "patch_type": "STREAMING_UPLOAD_GUARD",
    },
    # ------------------ ELEVATION OF PRIVILEGE ------------------
    {
        "category": "Elevation of Privilege",
        "title": "Broken Object Level Authorization (BOLA / IDOR)",
        "component_type": "CORE_SERVICE",
        "description": "Adversary manipulates tenant ID or resource GUID parameters to access, modify, or delete cross-tenant organizational data.",
        "mitre_attack": "T1068",
        "dread": {
            "damage": 9,
            "reproducibility": 8,
            "exploitability": 8,
            "affected_users": 9,
            "discoverability": 8,
        },
        "remediation": "Enforce PostgreSQL Row-Level Security (RLS) and contextual tenant isolation checks on every backend database query.",
        "patch_type": "POSTGRES_RLS_GUARD",
    },
    {
        "category": "Elevation of Privilege",
        "title": "Cloud IAM Role Assumption & Overprivileged Wildcard",
        "component_type": "CORE_SERVICE",
        "description": "Workload compute roles are granted wildcard permissions (`Action: *`, `Resource: *`), allowing full cloud account takeover.",
        "mitre_attack": "T1078.004",
        "dread": {
            "damage": 10,
            "reproducibility": 8,
            "exploitability": 7,
            "affected_users": 10,
            "discoverability": 8,
        },
        "remediation": "Apply AWS/GCP least-privilege IAM policies with resource-specific ARNs and session policy condition boundaries.",
        "patch_type": "IAM_LEAST_PRIVILEGE",
    },
    {
        "category": "Elevation of Privilege",
        "title": "Container Breakout & Host Filesystem Escape",
        "component_type": "EDGE_SERVICE",
        "description": "Containers running with `privileged: true`, `hostPID: true`, or mounted `/var/run/docker.sock` escape into the host root namespace.",
        "mitre_attack": "T1611",
        "dread": {
            "damage": 10,
            "reproducibility": 7,
            "exploitability": 7,
            "affected_users": 10,
            "discoverability": 7,
        },
        "remediation": "Enforce non-root execution (`runAsNonRoot: true`), drop `ALL` capabilities, and monitor syscalls with eBPF sensor probes.",
        "patch_type": "CONTAINER_SECURITY_CONTEXT",
    },
    {
        "category": "Elevation of Privilege",
        "title": "Broken Function Level Authorization (BFLA)",
        "component_type": "API_GATEWAY",
        "description": "Administrative endpoints (/api/admin/roles, /api/org/billing) lack role checks, allowing regular members to trigger privileged actions.",
        "mitre_attack": "T1548",
        "dread": {
            "damage": 9,
            "reproducibility": 9,
            "exploitability": 8,
            "affected_users": 8,
            "discoverability": 8,
        },
        "remediation": "Implement declarative `@require_role('admin')` dependency guards on all administrative API route handlers.",
        "patch_type": "RBAC_ROLE_GUARD",
    },
]

# Baseline Architectural Templates
ARCHITECTURE_TEMPLATES = {
    "cloud_microservices": {
        "name": "Cloud Microservices & Multi-Tenant SaaS",
        "description": "Distributed cloud architecture with API Gateway, Auth Microservice, Multi-Tenant Database, and Redis Bus.",
        "mermaid_diagram": """graph TD
    User([Public Web User]) -->|HTTPS / TLS 1.3| Gateway[Edge API Gateway]
    subgraph DMZ ["Public Ingress DMZ"]
        Gateway
    end
    subgraph InternalVPC ["Secure Internal Enclave VPC"]
        Gateway -->|gRPC mTLS| AuthService[Auth & SSO Microservice]
        Gateway -->|HTTP Wire| AppService[Core Application Workers]
        AppService -->|RESP3 Wire| EventBus[(Redis Event Bus)]
    end
    subgraph DataVault ["Isolated Data Vault"]
        AppService -->|PostgreSQL Wire| Database[(Multi-Tenant PostgreSQL)]
    end""",
        "components": [
            {
                "id": "comp-1",
                "name": "Edge API Gateway",
                "type": "API_GATEWAY",
                "trust_zone": "INTERNET_FACING",
                "exposure": "PUBLIC",
            },
            {
                "id": "comp-2",
                "name": "Auth & SSO Service",
                "type": "CORE_SERVICE",
                "trust_zone": "INTERNAL_ENCLAVE",
                "exposure": "PRIVATE",
            },
            {
                "id": "comp-3",
                "name": "Multi-Tenant PostgreSQL",
                "type": "DATA_STORE",
                "trust_zone": "DATA_VAULT",
                "exposure": "ISOLATED",
            },
            {
                "id": "comp-4",
                "name": "Redis Event Stream",
                "type": "MESSAGE_BUS",
                "trust_zone": "INTERNAL_VPC",
                "exposure": "PRIVATE",
            },
            {
                "id": "comp-5",
                "name": "Core Application Workers",
                "type": "CORE_SERVICE",
                "trust_zone": "INTERNAL_VPC",
                "exposure": "PRIVATE",
            },
        ],
        "data_flows": [
            {
                "source": "Public Web User",
                "target": "Edge API Gateway",
                "protocol": "HTTPS (TLS 1.3)",
                "authenticated": False,
            },
            {
                "source": "Edge API Gateway",
                "target": "Auth & SSO Service",
                "protocol": "gRPC / mTLS",
                "authenticated": True,
            },
            {
                "source": "Edge API Gateway",
                "target": "Core Application Workers",
                "protocol": "HTTP Wire",
                "authenticated": True,
            },
            {
                "source": "Core Application Workers",
                "target": "Multi-Tenant PostgreSQL",
                "protocol": "PostgreSQL Wire (mTLS)",
                "authenticated": True,
            },
            {
                "source": "Core Application Workers",
                "target": "Redis Event Stream",
                "protocol": "Redis RESP3",
                "authenticated": True,
            },
        ],
        "trust_boundaries": [
            {
                "name": "Public Ingress DMZ Boundary",
                "description": "Separates unauthenticated public internet from API Gateway.",
            },
            {
                "name": "Internal Enclave Boundary",
                "description": "Isolates application compute from external network access.",
            },
            {
                "name": "Isolated Data Vault Boundary",
                "description": "Strict RLS-enforced database zone.",
            },
        ],
    },
    "kubernetes_infrastructure": {
        "name": "Kubernetes Sovereign Container Mesh",
        "description": "Production Kubernetes cluster with Ingress Controller, Pod-to-Pod Wireguard Service Mesh, and Secrets Vault.",
        "mermaid_diagram": """graph LR
    Internet([Adversary / Public Client]) --> Ingress[NGINX Ingress Controller]
    subgraph ClusterPodCIDR ["Kubernetes Pod Network CIDR"]
        Ingress --> CorePod[SageAI Core Pod Fleet]
        CorePod --> Sensor[eBPF Kernel Sensor]
    end
    subgraph SecurityZone ["Encrypted Storage Enclave"]
        CorePod --> Vault[(HashiCorp Vault / KMS)]
        CorePod --> DB[(Managed Cloud DB)]
    end""",
        "components": [
            {
                "id": "k8s-1",
                "name": "NGINX Ingress Controller",
                "type": "API_GATEWAY",
                "trust_zone": "INTERNET_FACING",
                "exposure": "PUBLIC",
            },
            {
                "id": "k8s-2",
                "name": "SageAI Core Pod Fleet",
                "type": "CORE_SERVICE",
                "trust_zone": "CLUSTER_INTERNAL",
                "exposure": "POD_NETWORK",
            },
            {
                "id": "k8s-3",
                "name": "HashiCorp Vault / KMS",
                "type": "DATA_STORE",
                "trust_zone": "SECURITY_ZONE",
                "exposure": "ISOLATED",
            },
            {
                "id": "k8s-4",
                "name": "eBPF Kernel Sensor",
                "type": "EDGE_SERVICE",
                "trust_zone": "HOST_KERNEL",
                "exposure": "PRIVILEGED",
            },
            {
                "id": "k8s-5",
                "name": "Managed Cloud DB",
                "type": "DATA_STORE",
                "trust_zone": "SECURITY_ZONE",
                "exposure": "ISOLATED",
            },
        ],
        "data_flows": [
            {
                "source": "Internet",
                "target": "NGINX Ingress Controller",
                "protocol": "TCP / HTTP",
                "authenticated": False,
            },
            {
                "source": "NGINX Ingress Controller",
                "target": "SageAI Core Pod Fleet",
                "protocol": "mTLS Mesh",
                "authenticated": True,
            },
            {
                "source": "SageAI Core Pod Fleet",
                "target": "HashiCorp Vault / KMS",
                "protocol": "HTTPS Token Auth",
                "authenticated": True,
            },
            {
                "source": "SageAI Core Pod Fleet",
                "target": "Managed Cloud DB",
                "protocol": "PostgreSQL TLS",
                "authenticated": True,
            },
        ],
        "trust_boundaries": [
            {
                "name": "Cluster Ingress Boundary",
                "description": "Separates external Internet from Cluster Pod CIDR.",
            },
            {
                "name": "Kernel-to-Userspace Boundary",
                "description": "Protected boundary monitored by eBPF sensor probes.",
            },
        ],
    },
}
