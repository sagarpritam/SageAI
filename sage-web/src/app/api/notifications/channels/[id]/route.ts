import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

export async function PATCH(
  req: NextRequest,
  context: { params: Promise<{ id: string }> },
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await context.params;
  if (!id || !isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid channel ID" }, { status: 400 });
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend(`/notifications/channels/${encodeURIComponent(id)}`, {
    method: "PATCH",
    body: parsed.data,
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to alerting channels service",
    invalidResponseMessage: "Invalid response from alerting channels service",
  });
}

export async function DELETE(
  _req: NextRequest,
  context: { params: Promise<{ id: string }> },
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await context.params;
  if (!id || !isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid channel ID" }, { status: 400 });
  }

  return proxyToBackend(`/notifications/channels/${encodeURIComponent(id)}`, {
    method: "DELETE",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to alerting channels service",
    invalidResponseMessage: "Invalid response from alerting channels service",
  });
}
