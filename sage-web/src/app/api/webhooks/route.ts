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

  const body = parsed.data as { url?: unknown; event?: unknown; events?: unknown };
  const targetUrl = typeof body.url === "string" ? body.url.trim() : "";
  if (!targetUrl) {
    return NextResponse.json({ error: "Webhook URL is required" }, { status: 400 });
  }
  const resolvedEvent =
    typeof body.event === "string" && body.event.trim()
      ? body.event.trim()
      : Array.isArray(body.events) && typeof body.events[0] === "string"
        ? body.events[0].trim()
        : "scan.completed";

  return proxyToBackend(
    `/webhooks?url=${encodeURIComponent(targetUrl)}&event=${encodeURIComponent(resolvedEvent)}`,
    {
      method: "POST",
      timeoutMs: 8000,
      requireAuth: true,
      offlineMessage: "Failed to connect to webhook service",
      invalidResponseMessage: "Invalid response from webhook service",
    },
  );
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
