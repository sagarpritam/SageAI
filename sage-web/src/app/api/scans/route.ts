import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/scans", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    okFallback: [],
    errorFallbackMessage: "Failed to fetch scans",
    normalizeErrorDetail: true,
    offlineMessage: "Backend unreachable",
  });
}
