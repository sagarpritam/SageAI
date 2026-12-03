import { NextRequest } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function POST(req: NextRequest) {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/autofix/propose", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 45000,
    requireAuth: true,
    offlineMessage: "Failed to propose remediation patch",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}

