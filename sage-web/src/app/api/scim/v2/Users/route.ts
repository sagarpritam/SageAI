import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode, safeJsonBody } from "@/lib/proxy-utils";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const rawStart = Number.parseInt(searchParams.get("startIndex") || "1", 10);
  const startIndex = Number.isFinite(rawStart) ? Math.max(rawStart, 1) : 1;

  const rawCount = Number.parseInt(searchParams.get("count") || "50", 10);
  const count = Number.isFinite(rawCount) ? Math.min(Math.max(rawCount, 1), 200) : 50;

  const filterExpr = searchParams.get("filter")?.trim() || "";

  if (isStandaloneOfflineMode()) {
    return NextResponse.json({
      schemas: ["urn:ietf:params:scim:api:messages:2.0:ListResponse"],
      totalResults: 0,
      startIndex,
      itemsPerPage: 0,
      Resources: [],
    });
  }

  const qs = new URLSearchParams({
    startIndex: String(startIndex),
    count: String(count),
  });
  if (filterExpr) {
    qs.set("filter", filterExpr);
  }

  return proxyToBackend(`/scim/v2/Users?${qs.toString()}`, { method: "GET" });
}

export async function POST(req: Request) {
  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  if (isStandaloneOfflineMode()) {
    return NextResponse.json(
      { error: "SCIM user provisioning requires a connected backend (set BACKEND_URL)" },
      { status: 503 }
    );
  }

  return proxyToBackend("/scim/v2/Users", {
    method: "POST",
    body: parsed.data,
  });
}
