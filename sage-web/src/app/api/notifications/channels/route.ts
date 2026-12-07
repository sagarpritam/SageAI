import { NextRequest } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/notifications/channels", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to alerting channels service",
    invalidResponseMessage: "Invalid response from alerting channels service",
  });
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
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to alerting channels service",
    invalidResponseMessage: "Invalid response from alerting channels service",
  });
}
