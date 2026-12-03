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
    return NextResponse.json({ error: "Invalid scan ID" }, { status: 400 });
  }

  return proxyToBackend(`/scan/${encodeURIComponent(id)}`, {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    normalizeErrorDetail: true,
    offlineMessage: "Failed to connect to scan status service",
    invalidResponseMessage: "Invalid response from scan service",
  });
}
