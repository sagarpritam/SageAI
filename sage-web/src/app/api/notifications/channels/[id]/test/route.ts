import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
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

  return proxyToBackend(`/notifications/channels/${encodeURIComponent(id)}/test`, {
    method: "POST",
    timeoutMs: 15000,
    requireAuth: true,
    offlineMessage: "Failed to connect to alerting channels service",
    invalidResponseMessage: "Invalid response from alerting channels service",
  });
}
