import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_ZTNA_POLICY = {
  status: "success",
  policy: {
    policy_type: "Cilium L7 Identity-Aware NetworkPolicy",
    yaml_policy: "apiVersion: cilium.io/v2\nkind: CiliumNetworkPolicy\n...",
    lateral_movement_blocked: true,
  },
};

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/ztna/synthesize-policy", FALLBACK_ZTNA_POLICY, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

