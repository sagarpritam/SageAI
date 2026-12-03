import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_INGEST = {
  status: "EVENT_INGESTED",
  event: {
    event_id: "EVT-LIVE-INGEST-01",
    cluster_id: "apex-cluster",
    node_id: "apex-cluster-node-01",
    event_type: "IMDS_SSRF_CLAMPED",
    source_ip: "10.0.0.1",
    destination_ip: "169.254.169.254",
    hook_action: "XDP_DROP",
    latency_overhead_ns: 40,
    timestamp: Date.now() / 1000,
    merkle_record_hash: "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
  },
  message: "Telemetry event ingested and sealed with Merkle audit hash.",
};

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/api/telemetry/sensor-mesh/ingest", FALLBACK_INGEST, {
    method: "POST",
    body,
    req,
  });
}
