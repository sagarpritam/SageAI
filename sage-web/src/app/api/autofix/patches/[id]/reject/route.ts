import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid patch ID" }, { status: 400 });
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend(`/autofix/patches/${encodeURIComponent(id)}/reject`, {
    method: "POST",
    body: parsed.data,
    requireAuth: true,
    offlineMessage: "Failed to connect to autofix service",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}
