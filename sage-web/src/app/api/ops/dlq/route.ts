import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

const ALLOWED_DLQ_STATUSES = new Set(["pending", "replayed", "failed"]);

export async function GET(req: Request) {
  if (isStandaloneOfflineMode()) {
    return NextResponse.json({ count: 0, jobs: [] });
  }

  const { searchParams } = new URL(req.url);
  const rawStatus = searchParams.get("status")?.trim().toLowerCase() || "";
  const statusFilter = ALLOWED_DLQ_STATUSES.has(rawStatus) ? rawStatus : "";

  const parsedLimit = Number.parseInt(searchParams.get("limit") || "50", 10);
  const limit = Number.isFinite(parsedLimit) ? Math.min(Math.max(parsedLimit, 1), 200) : 50;

  const qs = new URLSearchParams({ limit: String(limit) });
  if (statusFilter) {
    qs.set("status", statusFilter);
  }

  return proxyToBackend(`/ops/dlq?${qs.toString()}`, { method: "GET" });
}
