import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

const ALLOWED_FINDING_STATUSES = new Set([
  "new",
  "confirmed",
  "in_progress",
  "fixed",
  "accepted_risk",
  "false_positive",
  "reopened",
]);

export async function PATCH(
  req: Request,
  context: { params: Promise<{ id: string; findingId: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id, findingId } = await context.params;
  if (!isValidResourceId(id) || !isValidResourceId(findingId)) {
    return NextResponse.json({ error: "Invalid scan or finding id" }, { status: 400 });
  }

  const parsed = await safeJsonBody<{
    status?: unknown;
    assigned_to?: unknown;
    notes?: unknown;
  }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const rawStatus =
    typeof parsed.data.status === "string" ? parsed.data.status.trim().toLowerCase() : "";
  if (!ALLOWED_FINDING_STATUSES.has(rawStatus)) {
    return NextResponse.json({ error: "Invalid finding status" }, { status: 400 });
  }

  return proxyToBackend(
    `/scan/${encodeURIComponent(id)}/findings/${encodeURIComponent(findingId)}/status`,
    {
      method: "PATCH",
      body: {
        status: rawStatus,
        ...(typeof parsed.data.assigned_to === "string"
          ? { assigned_to: parsed.data.assigned_to }
          : {}),
        ...(typeof parsed.data.notes === "string" ? { notes: parsed.data.notes } : {}),
      },
      timeoutMs: 10000,
      requireAuth: true,
      offlineMessage: "Failed to connect to finding triage service",
      invalidResponseMessage: "Invalid response from finding triage service",
    }
  );
}
