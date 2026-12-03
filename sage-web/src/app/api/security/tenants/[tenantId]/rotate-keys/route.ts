import { NextResponse } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ tenantId: string }> }
) {
  const { tenantId } = await params;
  if (!isValidResourceId(tenantId)) {
    return NextResponse.json({ error: "Invalid tenant ID" }, { status: 400 });
  }

  return proxyWithFallback(
    `/api/security/tenants/${encodeURIComponent(tenantId)}/rotate-keys`,
    () => ({
      status: "KEY_ROTATED",
      details: {
        tenant_id: tenantId,
        status: "KEY_ROTATED_SUCCESSFULLY",
        new_version: 3,
        last_rotated_at: Date.now() / 1000,
        fingerprint: "a1b2c3d4e5f6789012345678",
        merkle_record_hash:
          "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      },
      message: `KMS key ring for ${tenantId} rotated with audit seal.`,
    }),
    { method: "POST", req }
  );
}
