import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  _req: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid scan ID" }, { status: 400 });
  }

  return proxyToBackend(`/reports/${encodeURIComponent(id)}`, {
    method: "GET",
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Failed",
    invalidResponseMessage: "Invalid response from report service",
    offlineMessage: "Failed to connect to report service",
  });
}
