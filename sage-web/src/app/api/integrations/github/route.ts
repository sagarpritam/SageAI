import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/integrations/github/status", {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to GitHub integration service",
    invalidResponseMessage: "Invalid response from GitHub integration service",
  });
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ pat?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const pat = parsed.data.pat;
  if (!pat || typeof pat !== "string" || !pat.trim()) {
    return NextResponse.json({ error: "GitHub PAT is required" }, { status: 400 });
  }

  return proxyToBackend("/integrations/github/setup", {
    method: "POST",
    body: { token: pat.trim() },
    requireAuth: true,
    offlineMessage: "Failed to connect to GitHub integration service",
    invalidResponseMessage: "Invalid response from GitHub integration service",
  });
}

export async function DELETE() {
  return proxyToBackend("/integrations/github/remove", {
    method: "POST",
    requireAuth: true,
    offlineMessage: "Failed to connect to GitHub integration service",
    invalidResponseMessage: "Invalid response from GitHub integration service",
  });
}
