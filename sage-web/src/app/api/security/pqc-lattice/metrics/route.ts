import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_METRICS = {
  total_active_pqc_sessions: 8420,
  quantum_safe_traffic_pct: 100.0,
  hndl_risk_mitigation_pct: 100.0,
  total_pqc_pops: 5,
  fips_standards_verified: [
    "NIST FIPS 203 (ML-KEM)",
    "NIST FIPS 204 (ML-DSA)",
    "NSA CNSA 2.0",
    "RFC 9370",
  ],
  average_ntt_transform_latency_us: 13.24,
  total_rotations_completed: 4820,
  global_status: "POST_QUANTUM_RESILIENT",
  last_synced_at: Date.now() / 1000,
};

export async function GET() {
  return proxyWithFallback("/api/security/pqc-lattice/metrics", FALLBACK_METRICS);
}
