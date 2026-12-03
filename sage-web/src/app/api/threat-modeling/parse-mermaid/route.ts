import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_MERMAID = {
  format: "Mermaid Architecture Diagram",
  components: [
    { id: "c-gw", name: "Edge Gateway", type: "API_GATEWAY", exposure: "PUBLIC" },
    { id: "c-app", name: "Core Service", type: "CORE_SERVICE", exposure: "PRIVATE" },
  ],
  data_flows: [],
  trust_boundaries: [],
};

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/threat-modeling/parse-mermaid", FALLBACK_MERMAID, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

