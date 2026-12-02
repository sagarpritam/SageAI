import { cookies } from "next/headers";
import { NextResponse } from "next/server";
import {
  fetchBackend,
  offlineBackendResponse,
  safeUpstreamJson,
} from "@/lib/proxy-utils";
import { getBackendAuthToken } from "@/lib/service-token";

/**
 * Resolve the upstream FastAPI backend base URL across Cloud Run, Vercel, Docker, and local dev.
 */
export function resolveBackendUrl(): string {
  return (
    process.env.BACKEND_URL ||
    process.env.NEXT_PUBLIC_API_URL ||
    "http://127.0.0.1:8000"
  ).replace(/\/+$/, "");
}

/**
 * Proxy a Next.js App Router API request to the FastAPI backend with auth forwarding,
 * timeout protection, and graceful offline/502 handling.
 */
export async function proxyToBackend(
  backendPath: string,
  options: { method?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE"; body?: unknown; timeoutMs?: number } = {}
): Promise<NextResponse> {
  const { method = "GET", body, timeoutMs = 10000 } = options;
  const headers: Record<string, string> = {};

  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
  }

  try {
    const cookieStore = await cookies();
    const userJwt = cookieStore.get("sageai_jwt")?.value;
    if (userJwt) {
      const authToken = await getBackendAuthToken(userJwt);
      headers["Authorization"] = `Bearer ${authToken}`;
    }
  } catch {
    // Allow non-request contexts without cookies when calling public/telemetry routes
  }

  const normalizedPath = backendPath.startsWith("/") ? backendPath : `/${backendPath}`;

  try {
    const res = await fetchBackend(
      `${resolveBackendUrl()}${normalizedPath}`,
      {
        method,
        headers,
        cache: "no-store",
        ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
      },
      timeoutMs
    );
    const data = await safeUpstreamJson(res, {
      error: `Invalid upstream response from ${normalizedPath}`,
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return offlineBackendResponse();
  }
}
