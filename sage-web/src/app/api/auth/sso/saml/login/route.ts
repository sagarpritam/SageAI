import { NextRequest } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { safeOptionalJsonBody } from "@/lib/proxy-utils";

export async function POST(req: NextRequest) {
  const parsed = await safeOptionalJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/auth/sso/saml/login", {
    method: "POST",
    body: parsed.data,
    req,
    offlineMessage: "Failed to initiate SAML login flow",
    invalidResponseMessage: "Invalid response from SAML service",
  });
}

