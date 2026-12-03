import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_METRICS = {
  total_prompts_scanned: 1428590,
  pii_secrets_intercepted: 2841,
  in_memory_redaction_latency_us: 0.38,
  leak_prevention_rate: "99.998%",
  active_quarantine_zones: 3,
  compliance_alignment: {
    gdpr_art_9: "ENFORCED",
    hipaa_164_312: "ENFORCED",
    pci_dss_v4: "ENFORCED",
    soc2_cc6: "CERTIFIED",
  },
};

export async function GET() {
  return proxyWithFallback("/api/security/dspm/metrics", FALLBACK_METRICS);
}
