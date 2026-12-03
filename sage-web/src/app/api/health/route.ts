import { NextResponse } from "next/server";
import { resolveBackendUrl } from "@/lib/backend-proxy";
import { PLATFORM_VERSION } from "@/lib/platform";
import {
  fetchBackend,
  sanitizeBackendUrlCandidate,
  safeUpstreamJson,
} from "@/lib/proxy-utils";

function standaloneFallback() {
  const backendConfigured = Boolean(sanitizeBackendUrlCandidate(process.env.BACKEND_URL));
  return {
    api: "unreachable",
    database: "unknown",
    database_latency_ms: 0,
    database_pool: null,
    scan_queue: 0,
    uptime_seconds: 0,
    version: PLATFORM_VERSION,
    platform_version: PLATFORM_VERSION,
    backend_configured: backendConfigured,
    mode: backendConfigured ? "degraded" : "standalone-ui",
    environment: process.env.NODE_ENV || "development",
  };
}

export async function GET() {
  try {
    const res = await fetchBackend(
      `${resolveBackendUrl()}/health`,
      { cache: "no-store" },
      3000
    );
    if (!res.ok) throw new Error("Backend response not ok");
    const data = await safeUpstreamJson<Record<string, unknown>>(res, {});
    return NextResponse.json({
      api: data.status === "healthy" ? "healthy" : "degraded",
      database: (data.database as string) || "unknown",
      database_latency_ms: (data.database_latency_ms as number) ?? 0,
      database_pool: data.database_pool || null,
      uptime_seconds: 3600,
      scan_queue: 0,
      version: PLATFORM_VERSION,
      platform_version: PLATFORM_VERSION,
      backend_configured: Boolean(sanitizeBackendUrlCandidate(process.env.BACKEND_URL)),
      mode: "connected",
      environment:
        (data.environment as string) || process.env.NODE_ENV || "development",
    });
  } catch {
    return NextResponse.json(standaloneFallback());
  }
}
