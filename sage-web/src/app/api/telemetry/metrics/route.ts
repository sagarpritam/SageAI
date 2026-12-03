import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/metrics/operations", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    invalidResponseMessage: "Invalid response from telemetry service",
    offlineMessage: "Failed to connect to telemetry service",
  });
}
