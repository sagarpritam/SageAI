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

  return proxyToBackend("/integrations/save", {
    method: "POST",
    body: parsed.data,
    requireAuth: true,
    offlineMessage: "Save failed to reach backend",
    invalidResponseMessage: "Invalid response from integrations service",
  });
}
