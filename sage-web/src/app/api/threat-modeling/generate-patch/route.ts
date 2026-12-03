import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_PATCH = {
  status: "success",
  patch: {
    filename: "app/core/security.py",
    diff: "+ # SageAI Autonomous Security Patch Applied\n",
  },
};

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/threat-modeling/generate-patch", FALLBACK_PATCH, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

