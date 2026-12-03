import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/webhooks", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to webhook service",
    invalidResponseMessage: "Invalid response from webhook service",
  });
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/webhooks", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to webhook service",
    invalidResponseMessage: "Invalid response from webhook service",
  });
}

export async function DELETE(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const id = new URL(req.url).searchParams.get("id");
  if (!id) return NextResponse.json({ error: "Missing webhook ID" }, { status: 400 });
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid webhook ID" }, { status: 400 });
  }

  return proxyToBackend(`/webhooks/${encodeURIComponent(id)}`, {
    method: "DELETE",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to webhook service",
    invalidResponseMessage: "Invalid response from webhook service",
  });
}
