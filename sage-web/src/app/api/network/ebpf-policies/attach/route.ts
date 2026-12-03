import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_ATTACH = {
  status: "ATTACHED",
  policy: {
    policy_id: "BPF-POL-IMDS-SSRF-01",
    attached: true,
    target_interface: "eth0",
  },
  message: "Policy BPF-POL-IMDS-SSRF-01 attached to eth0 with XDP_DROP hook",
};

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/api/network/ebpf-policies/attach", FALLBACK_ATTACH, {
    method: "POST",
    body,
    req,
  });
}
