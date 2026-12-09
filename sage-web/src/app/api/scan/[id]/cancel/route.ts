import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  _req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await context.params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid scan id" }, { status: 400 });
  }

  return proxyToBackend(`/scan/${encodeURIComponent(id)}/cancel`, {
    method: "POST",
    body: {},
    timeoutMs: 10000,
    requireAuth: true,
    offlineMessage: "Failed to connect to scan cancellation service",
    invalidResponseMessage: "Invalid response from scan cancellation service",
  });
}
