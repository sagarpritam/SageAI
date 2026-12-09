import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { safeJsonBody, validateScanTarget } from "@/lib/proxy-utils";

export async function POST(req: Request) {
  const parsed = await safeJsonBody<{ target?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const targetCheck = validateScanTarget(parsed.data.target);
  if (!targetCheck.ok) {
    return NextResponse.json({ error: targetCheck.error }, { status: 400 });
  }

  let domain = targetCheck.url;
  try {
    domain = new URL(targetCheck.url).hostname;
  } catch {
    // Fallback to validated string
  }

  return proxyToBackend("/assets/discover/sync", {
    method: "POST",
    requireAuth: true,
    body: { target: domain },
    timeoutMs: 30000,
    offlineMessage: "Failed to connect to asset discovery service",
    invalidResponseMessage: "Invalid response from asset discovery service",
  });
}
