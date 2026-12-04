import { NextRequest } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET(req: NextRequest) {
  const orgId = new URL(req.url).searchParams.get("org_id");
  const backendPath = orgId
    ? `/auth/sso/config?org_id=${encodeURIComponent(orgId)}`
    : "/auth/sso/config";

  return proxyToBackend(backendPath, {
    method: "GET",
    req,
    offlineMessage: "Failed to fetch SSO configuration",
    invalidResponseMessage: "Invalid response from SSO service",
  });
}

export async function POST(req: NextRequest) {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/auth/sso/configure", {
    method: "POST",
    req,
    body: parsed.data,
    requireAuth: true,
    offlineMessage: "Failed to save SSO configuration",
    invalidResponseMessage: "Invalid response from SSO service",
  });
}

