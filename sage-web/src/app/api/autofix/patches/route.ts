import { proxyToBackend } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET(req: Request) {
  const url = new URL(req.url);
  const statusFilter = url.searchParams.get("status");
  const backendPath = statusFilter
    ? `/autofix/patches?status=${encodeURIComponent(statusFilter)}`
    : "/autofix/patches";

  return proxyToBackend(backendPath, {
    method: "GET",
    timeoutMs: 10000,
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

  return proxyToBackend("/autofix/propose", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 45000,
    requireAuth: true,
    offlineMessage: "Failed to connect to autofix service",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}
