import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isAllowedPosturePath } from "@/lib/proxy-utils";

export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { path } = await params;
  if (!isAllowedPosturePath(path)) {
    return NextResponse.json(
      { error: "Invalid posture endpoint path" },
      { status: 400 }
    );
  }

  const subpath = path.join("/");
  const queryString = new URL(req.url).searchParams.toString();
  const backendPath = `/posture/${subpath}${queryString ? `?${queryString}` : ""}`;

  return proxyToBackend(backendPath, {
    method: "GET",
    timeoutMs: 8000,
    requireAuth: true,
    normalizeErrorDetail: true,
    errorFallbackMessage: "Posture request failed",
    invalidResponseMessage: "Invalid response from posture service",
    offlineMessage: "Failed to connect to posture service",
  });
}
