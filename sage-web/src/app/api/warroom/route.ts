import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/warroom/events", {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to fetch warroom events",
    invalidResponseMessage: "Invalid response from warroom service",
  });
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  return proxyToBackend("/warroom/events", {
    method: "POST",
    body: parsed.data,
    requireAuth: true,
    offlineMessage: "Failed to post warroom event",
    invalidResponseMessage: "Invalid response from warroom service",
  });
}
