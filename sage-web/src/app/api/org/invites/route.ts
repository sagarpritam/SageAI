import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { ALLOWED_ORG_ROLES, safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/org/invites", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to organization service",
    invalidResponseMessage: "Invalid response from organization service",
  });
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ email?: unknown; role?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const email = typeof parsed.data.email === "string" ? parsed.data.email.trim() : "";
  const role = typeof parsed.data.role === "string" ? parsed.data.role : "member";

  if (!email || !email.includes("@")) {
    return NextResponse.json({ error: "Valid email is required" }, { status: 400 });
  }
  if (!ALLOWED_ORG_ROLES.has(role)) {
    return NextResponse.json(
      { error: "Role must be one of 'admin', 'lead', 'reviewer', or 'member'" },
      { status: 400 }
    );
  }

  return proxyToBackend("/org/invites", {
    method: "POST",
    body: { email, role },
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to organization service",
    invalidResponseMessage: "Invalid response from organization service",
  });
}
