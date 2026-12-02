import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode, safeJsonBody } from "@/lib/proxy-utils";

export async function POST(req: Request) {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const body = parsed.data as Record<string, unknown>;
  if (typeof body.patch_id !== "string" || body.patch_id.trim().length < 2) {
    return NextResponse.json({ error: "patch_id is required" }, { status: 400 });
  }

  if (isStandaloneOfflineMode()) {
    const mergedWithoutEdits = Boolean(body.merged_without_edits);
    const rejected = Boolean(body.rejected);
    return NextResponse.json(
      {
        status: "recorded",
        feedback_id: "offline-feedback",
        patch_status: mergedWithoutEdits && !rejected ? "applied" : "approved",
      },
      { status: 201 }
    );
  }

  return proxyToBackend("/growth/flywheel/patch-outcome", {
    method: "POST",
    body,
  });
}
