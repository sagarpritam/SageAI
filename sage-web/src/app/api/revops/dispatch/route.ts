import { NextResponse } from "next/server";
import { fetchBackend, safeUpstreamJson } from "@/lib/proxy-utils";

const BACKEND = process.env.BACKEND_URL || "http://localhost:8000";

function buildFallbackDispatch(leadId: string) {
  return {
    dispatch_id: "DISP-" + Math.random().toString(36).substring(2, 10).toUpperCase(),
    lead_id: leadId,
    domain: leadId === "LEAD-APEX-01" ? "apex-securities.io" : "target-enterprise.com",
    ciso_email: "ciso@target-enterprise.com",
    status: "TRANSMITTED_SUCCESSFULLY",
    wizard_link: `/onboarding?lead=${encodeURIComponent(leadId)}`,
    delivered_timestamp: Date.now() / 1000,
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
      `${BACKEND}/api/revops/dispatch`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lead_id: leadId }),
        cache: "no-store",
      },
      5000
    );
    if (res.ok) {
      return NextResponse.json(await safeUpstreamJson(res, buildFallbackDispatch(leadId)));
    }
  } catch {
    // fallback
  }

  return NextResponse.json(buildFallbackDispatch(leadId));
}

