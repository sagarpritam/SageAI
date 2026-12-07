import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function DELETE(
  _req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await context.params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid invite id" }, { status: 400 });
  }

  return proxyToBackend(`/org/invites/${encodeURIComponent(id)}`, {
    method: "DELETE",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to organization service",
    invalidResponseMessage: "Invalid response from organization service",
  });
}
