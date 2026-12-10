import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  req: NextRequest,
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

  let body: { expires_in_hours?: number } | undefined;
  try {
    const raw = await req.json();
    if (
      raw &&
      typeof raw === "object" &&
      typeof (raw as { expires_in_hours?: unknown }).expires_in_hours === "number"
    ) {
      body = { expires_in_hours: (raw as { expires_in_hours: number }).expires_in_hours };
    }
  } catch {
    // Empty body defaults to backend 168h TTL
  }

  return proxyToBackend(`/scan/${encodeURIComponent(id)}/share`, {
    method: "POST",
    requireAuth: true,
    ...(body ? { body } : {}),
    normalizeErrorDetail: true,
    errorFallbackMessage: "Failed to generate share link",
    invalidResponseMessage: "Invalid response from share service",
    offlineMessage: "Backend unreachable",
  });
}

export async function DELETE(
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
    method: "DELETE",
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Failed to revoke share link",
    invalidResponseMessage: "Invalid response from share revocation service",
    offlineMessage: "Backend unreachable",
  });
}
