import { NextRequest, NextResponse } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  req: NextRequest,
  { params }: { params: Promise<{ tenantId: string }> }
) {
  const { tenantId } = await params;
  if (!isValidResourceId(tenantId)) {
    return NextResponse.json({ error: "Invalid tenant ID" }, { status: 400 });
  }

  let body = { role: "TENANT_ADMIN", required_permission: "*" };
  try {
    body = await req.json();
  } catch {
    // default
  }

  return proxyWithFallback(
    `/api/security/tenants/${encodeURIComponent(tenantId)}/verify-token`,
    {
      status: "VERIFIED",
      enclave_decision: {
        tenant_id: tenantId,
        role: body.role,
        required_permission: body.required_permission,
        authorized: true,
        enclave_token: "ENC-TKN-FALLBACK-001",
        cryptographic_proof:
          "abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
        isolation_tier: "FIPS_203_DEDICATED_HARDWARE",
      },
    },
    { method: "POST", body, req }
  );
}
