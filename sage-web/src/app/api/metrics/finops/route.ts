import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

export async function GET() {
  if (isStandaloneOfflineMode()) {
    return NextResponse.json({
      organization_id: "offline",
      plan: "starter",
      llm_quota: {
        organization_id: "offline",
        prompt_tokens: 0,
        completion_tokens: 0,
        request_count: 0,
        total_cost_usd: 0,
        monthly_budget_usd: 10,
        remaining_budget_usd: 10,
        quota_exceeded: false,
      },
      scan_quota: {
        scans_this_month: 0,
        max_scans_per_month: 20,
        remaining_scans: 20,
      },
    });
  }

  return proxyToBackend("/metrics/finops", { method: "GET" });
}
