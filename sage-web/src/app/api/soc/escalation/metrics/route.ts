import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_METRICS = {
  total_incidents_recorded: 4,
  sev1_critical_count: 2,
  mean_containment_latency_ms: 9.8,
  containment_sla_ceiling_ms: 15.0,
  sla_compliance_pct: 100.0,
  slack_dispatch_rate_pct: 100.0,
  pagerduty_ack_rate_pct: 100.0,
  active_soc_tier: "AUTONOMOUS_L3_ORCHESTRATOR",
  last_escalated_at: Date.now() / 1000 - 3600,
};

export async function GET() {
  return proxyWithFallback("/api/soc/escalation/metrics", FALLBACK_METRICS);
}
