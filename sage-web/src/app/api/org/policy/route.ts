import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function PATCH(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ require_verified_domains?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  if (typeof parsed.data.require_verified_domains !== "boolean") {
    return NextResponse.json(
      { error: "require_verified_domains must be a boolean" },
      { status: 400 }
    );
  }

  return proxyToBackend("/org/policy", {
    method: "PATCH",
    body: { require_verified_domains: parsed.data.require_verified_domains },
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to organization policy service",
    invalidResponseMessage: "Invalid response from organization policy service",
  });
}
