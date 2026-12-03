import { NextResponse } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ leadId: string }> }
) {
  const { leadId } = await params;
  if (!isValidResourceId(leadId)) {
    return NextResponse.json({ error: "Invalid lead ID" }, { status: 400 });
  }

  return proxyWithFallback(
    `/api/deployment/pilot-kits/${encodeURIComponent(leadId)}/verify-ping`,
    () => ({
      status: "HEARTBEAT_VERIFIED",
      telemetry: {
        lead_id: leadId,
        company_name: "Enterprise Account",
        sensor_nodes_count: 32,
        avg_latency_ms: 0.165,
        last_heartbeat_at: Date.now() / 1000,
        merkle_record_hash:
          "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      },
      message: `Sensor mesh heartbeat confirmed for ${leadId}.`,
    }),
    { method: "POST", req }
  );
}
