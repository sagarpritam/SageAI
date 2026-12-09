import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { safeJsonBody } from "@/lib/proxy-utils";

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{
    retention_days?: unknown;
    dry_run?: unknown;
  }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const retentionDays = Number(parsed.data.retention_days ?? 90);
  if (!Number.isInteger(retentionDays) || retentionDays < 7 || retentionDays > 3650) {
    return NextResponse.json(
      { error: "retention_days must be an integer between 7 and 3650" },
      { status: 400 }
    );
  }

  const dryRun =
    typeof parsed.data.dry_run === "boolean" ? parsed.data.dry_run : true;

  return proxyToBackend("/gdpr/retention/purge", {
    method: "POST",
    body: { retention_days: retentionDays, dry_run: dryRun },
    timeoutMs: 15000,
    requireAuth: true,
    offlineMessage: "Failed to connect to retention purge service",
    invalidResponseMessage: "Invalid response from retention purge service",
  });
}
