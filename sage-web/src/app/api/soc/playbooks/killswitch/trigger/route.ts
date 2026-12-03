import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_TRIGGER_RESULT = {
  killswitch_id: "KS-INGRESS-SEVER",
  status: "ENGAGED_ACTIVE",
  certificate_id: "CERT-KS-E3B0C442",
  certificate_sha256:
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  toggled_by: "Marcus Vance (ciso)",
  timestamp: Date.now() / 1000,
  reason: "Simulated CISO emergency killswitch trigger",
  impact_summary:
    "Killswitch KS-INGRESS-SEVER set to ENGAGED_ACTIVE across all active cloud clusters.",
};

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback(
    "/api/soc/playbooks/killswitch/trigger",
    FALLBACK_TRIGGER_RESULT,
    { method: "POST", body, req }
  );
}
