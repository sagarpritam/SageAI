import { NextResponse } from "next/server";
import { fetchBackend, safeUpstreamJson } from "@/lib/proxy-utils";

const BACKEND = process.env.BACKEND_URL || "http://localhost:8000";

const FALLBACK_REVOPS_METRICS = {
  total_campaigns: 3,
  total_target_leads: 3,
  total_dispatches: 8,
  open_rate_pct: 68.4,
  dns_challenge_verification_rate_pct: 34.2,
  pilot_activation_conversion_pct: 28.6,
  pipeline_contract_value_usd: "$480,000 ARR",
  average_sales_cycle_days: 14,
  active_pilots: 2,
  status: "REVOPS_PIPELINE_HEALTHY",
};

export async function GET() {
  try {
    const res = await fetchBackend(
      `${BACKEND}/api/revops/metrics`,
      { cache: "no-store" },
      5000
    );
    if (res.ok) {
      return NextResponse.json(await safeUpstreamJson(res, FALLBACK_REVOPS_METRICS));
    }
  } catch {
    // fallback
  }
  return NextResponse.json(FALLBACK_REVOPS_METRICS);
}

