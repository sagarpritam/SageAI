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

  return proxyToBackend("/integrations/verify", {
    method: "POST",
    body: parsed.data,
    requireAuth: true,
    offlineMessage: "Verification failed to reach backend",
    invalidResponseMessage: "Invalid response from integrations service",
  });
}
