import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const params = new URLSearchParams();

  const rawLimit = Number.parseInt(searchParams.get("limit") || "", 10);
  if (Number.isFinite(rawLimit) && rawLimit >= 1 && rawLimit <= 200) {
    params.set("limit", String(rawLimit));
  }

  const rawOffset = Number.parseInt(searchParams.get("offset") || "", 10);
  if (Number.isFinite(rawOffset) && rawOffset >= 0) {
    params.set("offset", String(rawOffset));
  }

  const action = searchParams.get("action")?.trim();
  if (action) {
    params.set("action", action);
  }

  const qs = params.toString();
  const path = qs ? `/org/audit-logs?${qs}` : "/org/audit-logs";

  return proxyToBackend(path, {
    method: "GET",
    requireAuth: true,
    okFallback: [],
    errorFallbackMessage: "Failed to fetch audit log",
    normalizeErrorDetail: true,
    offlineMessage: "Failed to connect to audit log service",
  });
}
