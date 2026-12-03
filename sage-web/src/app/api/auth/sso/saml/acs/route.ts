import { NextRequest } from "next/server";
import { proxyAuthTokenExchange } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  return proxyAuthTokenExchange(req, "/auth/sso/saml/acs", {
    failureMessage: "SAML Authentication failed",
    offlineMessage: "Failed to connect to SAML authentication service",
    invalidResponseMessage: "Invalid response from SAML service",
    unconfiguredMessage:
      "SSO authentication backend not configured (set BACKEND_URL on Vercel)",
  });
}
