import { cookies } from "next/headers";
import { NextResponse } from "next/server";
import { apiError } from "@/lib/api-response";
import {
  fetchBackend,
  isStandaloneOfflineMode,
  offlineBackendResponse,
  safeJsonBody,
  sanitizeBackendUrlCandidate,
  safeUpstreamJson,
} from "@/lib/proxy-utils";
import { getBackendAuthToken } from "@/lib/service-token";

export interface ProxyToBackendOptions {
  method?: "GET" | "POST" | "PUT" | "PATCH" | "DELETE";
  body?: unknown;
  timeoutMs?: number;
  requireAuth?: boolean;
  allowBearerHeader?: boolean;
  req?: Request;
  unauthorizedMessage?: string;
  offlineMessage?: string;
  invalidResponseMessage?: string;
  okFallback?: unknown;
  errorFallbackMessage?: string;
  normalizeErrorDetail?: boolean;
}

/**
 * Resolve the upstream FastAPI backend base URL across Cloud Run, Vercel, Docker, and local dev.
 */
export function resolveBackendUrl(): string {
  const rawBackend = process.env.BACKEND_URL?.trim();
  if (rawBackend) {
    return sanitizeBackendUrlCandidate(rawBackend) || "";
  }
  const rawPublic = process.env.NEXT_PUBLIC_API_URL?.trim();
  if (rawPublic) {
    return sanitizeBackendUrlCandidate(rawPublic) || "";
  }
  return "http://127.0.0.1:8000";
}

/**
 * Extract the authenticated session JWT from `sageai_jwt` cookie (or optional Bearer header),
 * returning a standardized 401 NextResponse when missing.
 */
export async function requireUserToken(
  req?: Request,
  options: { allowBearerHeader?: boolean; errorMessage?: string } = {}
): Promise<{ ok: true; token: string } | { ok: false; response: NextResponse }> {
  const { allowBearerHeader = false, errorMessage = "Unauthorized" } = options;
  let token: string | undefined;

  try {
    const cookieStore = await cookies();
    token = cookieStore.get("sageai_jwt")?.value;
  } catch {
    token = undefined;
  }

  if (!token && allowBearerHeader && req) {
    const authHeader = req.headers.get("authorization");
    if (authHeader?.startsWith("Bearer ")) {
      token = authHeader.slice(7).trim() || undefined;
    }
  }

  if (!token) {
    return {
      ok: false,
      response: NextResponse.json({ error: errorMessage }, { status: 401 }),
    };
  }

  return { ok: true, token };
}

/**
 * Build upstream request headers carrying a short-lived scoped service JWT (when configured)
 * plus any caller-specified headers such as Content-Type.
 */
export async function buildBackendAuthHeaders(
  userJwt?: string,
  extraHeaders: Record<string, string> = {}
): Promise<Record<string, string>> {
  const headers: Record<string, string> = { ...extraHeaders };
  if (userJwt) {
    const authToken = await getBackendAuthToken(userJwt);
    headers["Authorization"] = `Bearer ${authToken}`;
  }
  return headers;
}

/**
 * Prepare normalized upstream URL and auth/JSON headers for proxy calls.
 */
async function prepareProxyRequest(
  backendPath: string,
  options: {
    body?: unknown;
    requireAuth?: boolean;
    allowBearerHeader?: boolean;
    req?: Request;
    unauthorizedMessage?: string;
  }
): Promise<
  | { ok: true; url: string; headers: Record<string, string>; normalizedPath: string }
  | { ok: false; response: NextResponse }
> {
  const {
    body,
    requireAuth = false,
    allowBearerHeader = false,
    req,
    unauthorizedMessage = "Unauthorized",
  } = options;

  let userJwt: string | undefined;
  if (requireAuth) {
    const auth = await requireUserToken(req, {
      allowBearerHeader,
      errorMessage: unauthorizedMessage,
    });
    if (!auth.ok) {
      return auth;
    }
    userJwt = auth.token;
  } else {
    try {
      const cookieStore = await cookies();
      userJwt = cookieStore.get("sageai_jwt")?.value;
    } catch {
      userJwt = undefined;
    }
    if (!userJwt && allowBearerHeader && req) {
      const authHeader = req.headers.get("authorization");
      if (authHeader?.startsWith("Bearer ")) {
        userJwt = authHeader.slice(7).trim() || undefined;
      }
    }
  }

  const extraHeaders: Record<string, string> = {};
  if (body !== undefined) {
    extraHeaders["Content-Type"] = "application/json";
  }
  const headers = await buildBackendAuthHeaders(userJwt, extraHeaders);
  const normalizedPath = backendPath.startsWith("/") ? backendPath : `/${backendPath}`;

  return {
    ok: true,
    url: `${resolveBackendUrl()}${normalizedPath}`,
    headers,
    normalizedPath,
  };
}

/**
 * Proxy a Next.js App Router API request to the FastAPI backend with auth forwarding,
 * timeout protection, and graceful offline/502 handling.
 */
export async function proxyToBackend(
  backendPath: string,
  options: ProxyToBackendOptions = {}
): Promise<NextResponse> {
  const {
    method = "GET",
    body,
    timeoutMs = 10000,
    requireAuth = false,
    allowBearerHeader = false,
    req,
    unauthorizedMessage = "Unauthorized",
    offlineMessage,
    invalidResponseMessage,
    okFallback,
    errorFallbackMessage,
    normalizeErrorDetail = false,
  } = options;

  const prepared = await prepareProxyRequest(backendPath, {
    body,
    requireAuth,
    allowBearerHeader,
    req,
    unauthorizedMessage,
  });
  if (!prepared.ok) {
    return prepared.response;
  }
  const { url, headers, normalizedPath } = prepared;

  try {
    const res = await fetchBackend(
      url,
      {
        method,
        headers,
        cache: "no-store",
        ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
      },
      timeoutMs
    );

    if (!res.ok) {
      const fallbackErr = {
        error: errorFallbackMessage || invalidResponseMessage || `Invalid upstream response from ${normalizedPath}`,
      };
      const rawData = await safeUpstreamJson<Record<string, unknown>>(res, fallbackErr);
      if (normalizeErrorDetail && typeof rawData === "object" && rawData !== null && !("error" in rawData)) {
        const detail = typeof rawData.detail === "string" ? rawData.detail : undefined;
        return NextResponse.json(
          {
            ...rawData,
            error: detail || errorFallbackMessage || "Upstream request failed",
          },
          { status: res.status }
        );
      }
      return NextResponse.json(rawData, { status: res.status });
    }

    if (res.status === 204 || res.status === 205) {
      return new NextResponse(null, { status: res.status });
    }

    const data = await safeUpstreamJson(
      res,
      okFallback !== undefined
        ? okFallback
        : { error: invalidResponseMessage || `Invalid upstream response from ${normalizedPath}` }
    );
    return NextResponse.json(data, { status: res.status });
  } catch {
    return offlineBackendResponse(offlineMessage);
  }
}

/**
 * Proxy a Next.js API route to the FastAPI backend with service-JWT forwarding,
 * returning the provided fallback JSON payload when offline or non-OK.
 */
export async function proxyWithFallback<T>(
  backendPath: string,
  fallback: T | (() => T),
  options: Omit<
    ProxyToBackendOptions,
    "requireAuth" | "invalidResponseMessage" | "offlineMessage" | "errorFallbackMessage" | "okFallback"
  > = {}
): Promise<NextResponse> {
  const resolveFallback = (): T =>
    typeof fallback === "function" ? (fallback as () => T)() : fallback;

  const {
    method = "GET",
    body,
    timeoutMs = 10000,
    allowBearerHeader = false,
    req,
  } = options;

  const prepared = await prepareProxyRequest(backendPath, {
    body,
    requireAuth: false,
    allowBearerHeader,
    req,
  });
  if (!prepared.ok) {
    return NextResponse.json(resolveFallback());
  }

  try {
    const res = await fetchBackend(
      prepared.url,
      {
        method,
        headers: prepared.headers,
        cache: "no-store",
        ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
      },
      timeoutMs
    );
    if (!res.ok) {
      return NextResponse.json(resolveFallback());
    }
    const data = await safeUpstreamJson<T>(res, resolveFallback());
    return NextResponse.json(data);
  } catch {
    return NextResponse.json(resolveFallback());
  }
}

/**
 * Exchange user credentials or SAML assertions for a backend session JWT,
 * setting the `sageai_jwt` HttpOnly cookie on success while enforcing offline/timeout guards.
 */
export async function proxyAuthTokenExchange(
  req: Request,
  backendPath: string,
  options: {
    failureMessage: string;
    offlineMessage: string;
    invalidResponseMessage?: string;
    unconfiguredMessage?: string;
  }
): Promise<NextResponse> {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  if (isStandaloneOfflineMode()) {
    return offlineBackendResponse(
      options.unconfiguredMessage ||
        "Authentication backend not configured (set BACKEND_URL on Vercel)"
    );
  }

  const normalizedPath = backendPath.startsWith("/") ? backendPath : `/${backendPath}`;

  try {
    const clientIp = req.headers.get("x-forwarded-for") || req.headers.get("x-real-ip");
    const headers: Record<string, string> = { "Content-Type": "application/json" };
    if (clientIp) {
      headers["X-Forwarded-For"] = clientIp;
    }

    const backendRes = await fetchBackend(
      `${resolveBackendUrl()}${normalizedPath}`,
      {
        method: "POST",
        headers,
        body: JSON.stringify(parsed.data),
      },
      8000
    );

    const data = await safeUpstreamJson<{ detail?: string; access_token?: unknown }>(
      backendRes,
      {}
    );
    if (!backendRes.ok) {
      return apiError(data.detail || options.failureMessage, backendRes.status);
    }

    if (typeof data.access_token !== "string" || !data.access_token) {
      return NextResponse.json(
        {
          error:
            options.invalidResponseMessage ||
            "Invalid response from authentication service",
        },
        { status: 502 }
      );
    }

    const access_token = data.access_token;
    const response = NextResponse.json({ success: true, access_token });
    response.cookies.set("sageai_jwt", access_token, {
      httpOnly: true,
      secure: process.env.NODE_ENV === "production",
      sameSite: "lax",
      maxAge: 60 * 60 * 24 * 7,
      path: "/",
    });

    return response;
  } catch {
    return NextResponse.json({ error: options.offlineMessage }, { status: 502 });
  }
}
