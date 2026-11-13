import { NextResponse } from "next/server";
import { fetchBackend, safeUpstreamJson } from "@/lib/proxy-utils";

const BACKEND = process.env.BACKEND_URL || "http://localhost:8000";

function buildFallbackInvite(leadId: string) {
  const token = "sageai_pilot_" + Math.random().toString(36).substring(2, 12);
  const domain = leadId === "LEAD-APEX-01" ? "apex-securities.io" : "target-enterprise.com";
  return {
    lead_id: leadId,
    company_name: leadId === "LEAD-APEX-01" ? "Apex Global Securities" : "Target Enterprise",
    domain: domain,
    ciso_name: "Executive Security Leader",
    email: `security@${domain}`,
    token: token,
    dns_challenge_txt: `sageai-verification=${token}`,
    wizard_url: `/onboarding?token=${token}&domain=${domain}&lead=${leadId}&tier=enterprise_pilot`,
    email_subject: `Confidential: External Attack Surface & Zero-Trust Sandbox Invitation`,
    status: "INVITATION_PACKET_COMPILED",
    timestamp: Date.now() / 1000,
  };
}

export async function POST(req: Request) {
  let body: Record<string, unknown> = {};
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    body = {};
  }

  const leadId = typeof body.lead_id === "string" ? body.lead_id : "LEAD-APEX-01";

  try {
    const res = await fetchBackend(
      `${BACKEND}/api/revops/generate-invite`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lead_id: leadId }),
        cache: "no-store",
      },
      5000
    );
    if (res.ok) {
      return NextResponse.json(await safeUpstreamJson(res, buildFallbackInvite(leadId)));
    }
  } catch {
    // fallback
  }

  return NextResponse.json(buildFallbackInvite(leadId));
}

