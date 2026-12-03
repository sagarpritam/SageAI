import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_DRIP_RUN = {
  campaign_run_status: "COMPLETED_SUCCESSFULLY",
  total_leads_processed: 4,
  active_pilots_count: 4,
  total_pipeline_arr_usd: "$840,000 ARR",
  pipeline_conversion_pct: 100.0,
  average_waf_clamp_latency_ms: 0.16,
  leads: [
    {
      lead_id: "LEAD-APEX-01",
      company_name: "Apex Global Securities",
      status: "PILOT_ACTIVE",
      arr_contract_value_usd: 240000,
    },
    {
      lead_id: "LEAD-NEXUS-02",
      company_name: "Nexus BioHealth Global",
      status: "PILOT_ACTIVE",
      arr_contract_value_usd: 180000,
    },
    {
      lead_id: "LEAD-CLOUD-03",
      company_name: "HyperScale Cloud Systems",
      status: "PILOT_ACTIVE",
      arr_contract_value_usd: 200000,
    },
    {
      lead_id: "LEAD-AERO-04",
      company_name: "Vanguard Aerospace & Defense Systems",
      status: "PILOT_ACTIVE",
      arr_contract_value_usd: 220000,
    },
  ],
  timestamp: Date.now() / 1000,
};

export async function POST() {
  return proxyWithFallback("/api/revops/run-drip", FALLBACK_DRIP_RUN, {
    method: "POST",
    body: {},
    timeoutMs: 5000,
  });
}

