import { proxyToBackend } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/autofix/status", {
    method: "GET",
    timeoutMs: 45000,
    requireAuth: true,
    offlineMessage: "Failed to connect to autofix service",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}

export async function POST(req: Request) {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/autofix/run", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 45000,
    requireAuth: true,
    offlineMessage: "Failed to connect to autofix service",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}
