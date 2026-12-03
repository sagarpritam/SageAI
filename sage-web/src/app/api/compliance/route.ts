import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { ALLOWED_COMPLIANCE_QUERY_FRAMEWORKS } from "@/lib/proxy-utils";

export async function GET(req: NextRequest) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const framework = (req.nextUrl.searchParams.get("framework") || "soc2")
    .trim()
    .toLowerCase();
  if (!ALLOWED_COMPLIANCE_QUERY_FRAMEWORKS.has(framework)) {
    return NextResponse.json(
      { error: "Unsupported compliance framework" },
      { status: 400 }
    );
  }

  return proxyToBackend(`/compliance/report?framework=${encodeURIComponent(framework)}`, {
    method: "GET",
    timeoutMs: 45000,
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Compliance report generation failed",
    invalidResponseMessage: "Invalid response from compliance service",
    offlineMessage: "Failed to connect to compliance service",
  });
}
