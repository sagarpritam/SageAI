import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid patch ID" }, { status: 400 });
  }

  return proxyToBackend(`/autofix/patches/${encodeURIComponent(id)}`, {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to fetch remediation patch",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}
