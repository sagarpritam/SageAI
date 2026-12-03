import { NextRequest, NextResponse } from "next/server";
import {
  buildBackendAuthHeaders,
  proxyToBackend,
  requireUserToken,
  resolveBackendUrl,
} from "@/lib/backend-proxy";
import {
  fetchBackend,
  safeJsonBody,
  safeUpstreamJson,
} from "@/lib/proxy-utils";

export async function GET() {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  try {
    const headers = await buildBackendAuthHeaders(auth.token);
    const res = await fetchBackend(
      `${resolveBackendUrl()}/notifications/channels`,
      { headers },
      5000
    );
    if (!res.ok) return NextResponse.json([], { status: 200 });
    const data = await safeUpstreamJson(res, []);
    return NextResponse.json(data, { status: 200 });
  } catch {
    return NextResponse.json([], { status: 200 });
  }
}

export async function POST(req: NextRequest) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/notifications/channels", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 5000,
    requireAuth: true,
    offlineMessage: "Failed to connect to notification channels service",
    invalidResponseMessage: "Invalid response from notification channels service",
  });
}
