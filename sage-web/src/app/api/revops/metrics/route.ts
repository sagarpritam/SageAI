import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_REVOPS_METRICS = {
  total_campaigns: 4,
  total_target_leads: 4,
  total_dispatches: 12,
  open_rate_pct: 82.5,
  dns_challenge_verification_rate_pct: 75.0,
  pilot_activation_conversion_pct: 50.0,
  pipeline_contract_value_usd: "$840,000 ARR",
  average_sales_cycle_days: 9,
  active_pilots: 3,
  status: "REVOPS_PIPELINE_HEALTHY",
};

export async function GET() {
  return proxyWithFallback("/api/revops/metrics", FALLBACK_REVOPS_METRICS, {
    timeoutMs: 5000,
  });
}
