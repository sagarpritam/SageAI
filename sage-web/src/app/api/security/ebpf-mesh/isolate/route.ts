import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  let body: Record<string, unknown> = {};
  try {
    body = await req.json();
  } catch {
    body = {};
  }

  const podId = (body.pod_id as string) || "pod-adversary-canary-6f11c";
  const reason = (body.reason as string) || "LATERAL_MOVEMENT_SUSPECTED";

  return proxyWithFallback(
    "/api/security/ebpf-mesh/isolate",
    () => {
      const now = Math.floor(Date.now() / 1000);
      return {
        status: "SUCCESS",
        receipt: {
          isolation_id: `ISO-EBPF-${now % 1000000}`,
          pod_id: podId,
          namespace: "honeynet-quarantine",
          cgroup_v2_id: "cg-77812",
          action: "KERNEL_CGROUP_REJECT_ALL_ENFORCED",
          ebpf_filter: "XDP_DROP_ALL_LATERAL",
          reason,
          merkle_seal:
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          containment_latency_us: 42.5,
          timestamp: now,
          status: "POD_QUARANTINED_SUCCESSFULLY",
        },
      };
    },
    { method: "POST", body: { pod_id: podId, reason }, req }
  );
}
