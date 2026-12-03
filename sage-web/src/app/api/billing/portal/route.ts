import { proxyToBackend } from "@/lib/backend-proxy";

export async function POST() {
  return proxyToBackend("/billing/portal", {
    method: "GET",
    timeoutMs: 15000,
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Failed to create portal session",
    invalidResponseMessage: "Invalid response from billing service",
    offlineMessage: "Backend unreachable",
  });
}
