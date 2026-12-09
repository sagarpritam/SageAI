import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

export async function POST(
  req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const { id } = await context.params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid asset ID" }, { status: 400 });
  }

  const parsed = await safeJsonBody<{ method?: unknown }>(req);
  const method =
    parsed.ok && parsed.data.method === "http" ? "http" : "dns";

  return proxyToBackend(
    `/assets/${encodeURIComponent(id)}/verify?method=${method}`,
    {
      method: "POST",
      requireAuth: true,
      timeoutMs: 20000,
      offlineMessage: "Failed to connect to asset verification service",
      invalidResponseMessage: "Invalid response from asset verification service",
    }
  );
}
