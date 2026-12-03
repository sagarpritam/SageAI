import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import {
  ALLOWED_ORG_ROLES,
  isValidResourceId,
  safeJsonBody,
} from "@/lib/proxy-utils";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const action = searchParams.get("action") || "plan";

  const endpoints: Record<string, string> = {
    plan: "/org/plan",
    stats: "/org/stats",
    users: "/org/users",
    plans: "/org/plans",
  };

  return proxyToBackend(endpoints[action] || "/org/plan", {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    offlineMessage: "Failed to connect to organization service",
    invalidResponseMessage: "Invalid response from organization service",
  });
}

export async function PATCH(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ user_id?: unknown; role?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const { user_id, role } = parsed.data;
  if (!isValidResourceId(user_id)) {
    return NextResponse.json({ error: "Invalid user_id" }, { status: 400 });
  }
  if (typeof role !== "string" || !ALLOWED_ORG_ROLES.has(role)) {
    return NextResponse.json(
      { error: "Role must be 'admin' or 'member'" },
      { status: 400 }
    );
  }

  return proxyToBackend(
    `/org/users/${encodeURIComponent(user_id)}/role?role=${encodeURIComponent(role)}`,
    {
      method: "PATCH",
      body: {},
      timeoutMs: 8000,
      requireAuth: true,
      offlineMessage: "Failed to connect to organization service",
      invalidResponseMessage: "Invalid response from organization service",
    }
  );
}
