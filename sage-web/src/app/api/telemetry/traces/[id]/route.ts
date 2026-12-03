import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid trace ID" }, { status: 400 });
  }

  return proxyToBackend(`/telemetry/traces/${encodeURIComponent(id)}`, {
    method: "GET",
    requireAuth: true,
    invalidResponseMessage: "Invalid response from telemetry service",
    offlineMessage: "Failed to connect to telemetry service",
  });
}
