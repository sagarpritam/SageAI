import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  _req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const { id } = await context.params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid asset ID" }, { status: 400 });
  }

  return proxyToBackend(`/assets/${encodeURIComponent(id)}/challenge`, {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to asset verification service",
    invalidResponseMessage: "Invalid response from asset verification service",
  });
}
