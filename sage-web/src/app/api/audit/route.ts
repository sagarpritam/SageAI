import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/org/audit-logs", {
    method: "GET",
    requireAuth: true,
    okFallback: [],
    errorFallbackMessage: "Failed to fetch audit log",
    normalizeErrorDetail: true,
    offlineMessage: "Failed to connect to audit log service",
  });
}
