import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

export async function GET() {
  if (isStandaloneOfflineMode()) {
    return NextResponse.json({
      organization_id: "offline",
      tenant: {
        exploit_telemetry: {
          total_evaluated: 0,
          poc_verified: 0,
          false_positives: 0,
          false_positive_rate: 0,
          precision: 1,
        },
        patch_telemetry: {
          total_feedback: 0,
          ci_passed: 0,
          merged_without_edits: 0,
          rejected: 0,
          clean_merge_rate: 1,
        },
      },
      provider_leaderboard: [],
    });
  }

  return proxyToBackend("/growth/flywheel", { method: "GET" });
}
