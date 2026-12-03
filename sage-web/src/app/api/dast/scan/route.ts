import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/dast/scan", {
    method: "POST",
    body: parsed.data,
    timeoutMs: 45000,
    requireAuth: true,
    offlineMessage: "Failed to connect to DAST service",
    invalidResponseMessage: "Invalid response from DAST service",
  });
}
