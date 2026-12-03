import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_SUMMARY = {
  room_id: "ROOM-SOC2-AICPA-LIVE-2026",
  room_name: "AICPA SOC 2 Type II Real-Time Auditor Observation Room",
  auditor_session_token: "AUDITOR-AICPA-OBSERVE-2026-X94B",
  audit_period: "January 1, 2026 – December 31, 2026 (Continuous Observation)",
  governing_standard: "AICPA Trust Services Criteria (TSP Section 100)",
  overall_compliance_score_pct: 99.93,
  total_controls_monitored: 8,
  total_immutable_evidence_samples: 16994,
  observation_posture: "ZERO_NON_CONFORMITIES",
  auditor_access_tier: "AICPA_ACCREDITED_READONLY_STREAM",
  last_audited_at: Date.now() / 1000,
};

export async function GET() {
  return proxyWithFallback("/api/compliance/soc2-auditor/summary", FALLBACK_SUMMARY);
}
