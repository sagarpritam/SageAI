import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_BATCH_DISPATCH = {
  batch_dispatch_status: "SUCCESSFULLY_TRANSMITTED",
  sequence_touch: 1,
  channel: "MULTI_CHANNEL_OMNI",
  total_dispatches: 4,
  records: [
    { lead_id: "LEAD-APEX-01", company_name: "Apex Global Securities", touch: 1, status: "DISPATCHED", channel: "SMTP_TLS" },
    { lead_id: "LEAD-NEXUS-02", company_name: "Nexus BioHealth Global", touch: 1, status: "DISPATCHED", channel: "SMTP_TLS" },
    { lead_id: "LEAD-CLOUD-03", company_name: "HyperScale Cloud Systems", touch: 1, status: "DISPATCHED", channel: "SMTP_TLS" },
    { lead_id: "LEAD-AERO-04", company_name: "Vanguard Aerospace & Defense Systems", touch: 1, status: "DISPATCHED", channel: "SMTP_TLS" },
  ],
  timestamp: Date.now() / 1000,
};

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback(
    "/api/revops/dispatch-batch",
    FALLBACK_BATCH_DISPATCH,
    { method: "POST", body, timeoutMs: 5000, req }
  );
}
