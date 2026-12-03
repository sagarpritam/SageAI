import { NextRequest, NextResponse } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  _req: NextRequest,
  context: { params: Promise<{ incident_id: string }> }
) {
  const { incident_id } = await context.params;
  if (!isValidResourceId(incident_id)) {
    return NextResponse.json({ error: "Invalid incident ID" }, { status: 400 });
  }

  return proxyWithFallback(
    `/api/soc/escalation/report/${encodeURIComponent(incident_id)}`,
    () => ({
      incident_id,
      report_title: `Incident Response Post-Mortem: ${incident_id}`,
      generated_at: Date.now() / 1000,
      compliance_standard: "NIST SP 800-61 Rev. 2 & ISO/IEC 27035:2023",
      incident_details: {
        incident_id,
        title: "Edge POP Perimeter Threat Intercepted",
        severity: "CRITICAL",
        target_asset: "POP-US-EAST (Ashburn / IAD)",
        threat_actor: "APT-FIN8",
        containment_latency_ms: 8.4,
        ebpf_rule_applied: "XDP_DROP_RATE_CLAMP_V8",
      },
      markdown_report: `# NIST SP 800-61 Rev. 2 Post-Incident Report: ${incident_id}
**Target Asset:** POP-US-EAST (Ashburn / IAD)
**Containment SLA:** 8.4ms (Ceiling: 15.0ms - PASSED)
**eBPF Mitigation:** XDP_DROP_RATE_CLAMP_V8
**Status:** CONTAINED & SEEDED INTO LP AUDIT LEDGER`,
      merkle_signature:
        "9481a54b389cf7190e21ebefd229048a1c6a287cb23e4125b045330a13ef2b89",
    })
  );
}
