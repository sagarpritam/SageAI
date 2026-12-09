import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/gdpr/retention", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: false,
    offlineMessage: "Failed to connect to retention policy service",
    invalidResponseMessage: "Invalid response from retention policy service",
  });
}
