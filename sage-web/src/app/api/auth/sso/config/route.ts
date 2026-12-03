import { NextRequest } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";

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

