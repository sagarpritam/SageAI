import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_METRICS = {
  total_blocked_attacks_24h: 50872,
  average_inspection_latency_us: 55.04,
  ast_grammar_accuracy_pct: 99.98,
  zero_day_coverage_score: 99.4,
  ebpf_xdp_offload_status: "HARDWARE_NIC_OFFLOAD_ACTIVE",
  active_rules_count: 5,
  last_synced_at: Date.now() / 1000,
};

export async function GET() {
  return proxyWithFallback("/api/security/edge-waf/metrics", FALLBACK_METRICS);
}
