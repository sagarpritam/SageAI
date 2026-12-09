import { NextRequest } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET(req: NextRequest) {
  const qs = req.nextUrl.searchParams.toString();
  const path = qs ? `/assets?${qs}` : "/assets";
  return proxyToBackend(path, {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to asset inventory service",
    invalidResponseMessage: "Invalid response from asset inventory service",
  });
}
