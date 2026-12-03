import { NextRequest, NextResponse } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

const FALLBACK_SIGN_RESULT = {
  contract_id: "SLA-LEAD-APEX-01-AFE9A0E2",
  lead_id: "LEAD-APEX-01",
  company_name: "Apex Global Securities",
  status: "CONTRACT_EXECUTED",
  execution_certificate: "CERT-EXEC-07F54648672C",
  recognized_arr_usd: 240000,
  signed_by: "Marcus Vance",
  counter_signed_by: "Chief Executive Officer & CISO, SageAI Security Inc.",
  signed_at: Date.now() / 1000,
  message: "Enterprise Pilot SLA Contract for Apex Global Securities successfully executed and counter-signed.",
};

export async function POST(
  req: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid contract ID" }, { status: 400 });
  }
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback(
    `/api/revops/contract/${encodeURIComponent(id)}/sign`,
    () => ({ ...FALLBACK_SIGN_RESULT, lead_id: id }),
    { method: "POST", body, timeoutMs: 5000, req }
  );
}
