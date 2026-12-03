import { NextResponse } from "next/server";
import { cookies } from "next/headers";
import {
  buildBackendAuthHeaders,
  proxyToBackend,
  requireUserToken,
  resolveBackendUrl,
} from "@/lib/backend-proxy";
import {
  fetchBackend,
  isStandaloneOfflineMode,
} from "@/lib/proxy-utils";

export async function GET() {
  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token || isStandaloneOfflineMode()) return NextResponse.json([], { status: 200 });

  try {
    const headers = await buildBackendAuthHeaders(token);
    const res = await fetchBackend(
      `${resolveBackendUrl()}/notifications`,
      { headers },
      5000
    );
    if (!res.ok) return NextResponse.json([], { status: 200 });
    return NextResponse.json(await res.json());
  } catch {
    return NextResponse.json([], { status: 200 });
  }
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { searchParams } = new URL(req.url);
  const action = searchParams.get("action");
  const id = searchParams.get("id");

  if (action === "read" && id && /^\d+$/.test(id)) {
    return proxyToBackend(`/notifications/${encodeURIComponent(id)}/read`, {
      method: "POST",
      timeoutMs: 5000,
      requireAuth: true,
      okFallback: { ok: true },
      offlineMessage: "Failed to connect to notifications service",
    });
  }

  if (action === "read-all") {
    return proxyToBackend("/notifications/read-all", {
      method: "POST",
      timeoutMs: 5000,
      requireAuth: true,
      okFallback: { ok: true },
      offlineMessage: "Failed to connect to notifications service",
    });
  }

  return NextResponse.json({ error: "Invalid action" }, { status: 400 });
}
