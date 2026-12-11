import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import {
  isValidResourceId,
  normalizeFindingStatus,
  safeJsonBody,
} from "@/lib/proxy-utils";

export async function PATCH(
  req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await context.params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid scan id" }, { status: 400 });
  }

  const parsed = await safeJsonBody<{
    finding_ids?: unknown;
    status?: unknown;
    assigned_to?: unknown;
    notes?: unknown;
  }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const rawIds = parsed.data.finding_ids;
  if (
    !Array.isArray(rawIds) ||
    rawIds.length === 0 ||
    rawIds.length > 200 ||
    !rawIds.every((fid) => isValidResourceId(fid))
  ) {
    return NextResponse.json(
      { error: "finding_ids must contain 1-200 valid finding IDs" },
      { status: 400 }
    );
  }

  const normalizedStatus = normalizeFindingStatus(parsed.data.status);
  if (!normalizedStatus) {
    return NextResponse.json({ error: "Invalid finding status" }, { status: 400 });
  }

  return proxyToBackend(`/scan/${encodeURIComponent(id)}/findings/bulk-status`, {
    method: "PATCH",
    body: {
      finding_ids: rawIds,
      status: normalizedStatus,
      ...(typeof parsed.data.assigned_to === "string"
        ? { assigned_to: parsed.data.assigned_to }
        : {}),
      ...(typeof parsed.data.notes === "string" ? { notes: parsed.data.notes } : {}),
    },
    timeoutMs: 15000,
    requireAuth: true,
    offlineMessage: "Failed to connect to bulk triage service",
    invalidResponseMessage: "Invalid response from bulk triage service",
  });
}
