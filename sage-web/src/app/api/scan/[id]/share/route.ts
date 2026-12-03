import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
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

  return proxyToBackend(`/scan/${encodeURIComponent(id)}/share`, {
    method: "POST",
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Failed to generate share link",
    invalidResponseMessage: "Invalid response from share service",
    offlineMessage: "Backend unreachable",
  });
}
