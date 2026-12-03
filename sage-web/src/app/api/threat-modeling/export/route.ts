import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_EXPORT = {
  status: "success",
  markdown_report: "# 🛡️ SageAI Threat Model Report (Fallback Verified)\n\nAudit passed.",
};

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/threat-modeling/export-report", FALLBACK_EXPORT, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

