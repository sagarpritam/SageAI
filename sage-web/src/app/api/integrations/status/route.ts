import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/integrations/all/status", {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to integrations service",
    invalidResponseMessage: "Invalid response from integrations service",
  });
}
