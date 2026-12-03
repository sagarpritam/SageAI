import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET(req: Request) {
  const url = new URL(req.url);
  const rawLimit = Number.parseInt(url.searchParams.get("limit") || "30", 10);
  const limit = Number.isFinite(rawLimit)
    ? Math.min(Math.max(rawLimit, 1), 100)
    : 30;

  return proxyToBackend(`/telemetry/traces?limit=${limit}`, {
    method: "GET",
    requireAuth: true,
    invalidResponseMessage: "Invalid response from telemetry service",
    offlineMessage: "Failed to connect to telemetry service",
  });
}
