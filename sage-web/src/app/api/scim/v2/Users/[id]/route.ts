import { NextResponse } from "next/server";
import { cookies } from "next/headers";
import { proxyToBackend, resolveBackendUrl } from "@/lib/backend-proxy";
import {
  fetchBackend,
  isStandaloneOfflineMode,
  isValidResourceId,
  offlineBackendResponse,
  safeJsonBody,
  safeUpstreamJson,
} from "@/lib/proxy-utils";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid SCIM user ID" }, { status: 400 });
  }

  if (isStandaloneOfflineMode()) {
    return NextResponse.json(
      { error: "SCIM directory requires a connected backend" },
      { status: 404 }
    );
  }

  return proxyToBackend(`/scim/v2/Users/${encodeURIComponent(id)}`, {
    method: "GET",
  });
}

export async function PATCH(
  req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid SCIM user ID" }, { status: 400 });
  }

  const parsed = await safeJsonBody(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  if (isStandaloneOfflineMode()) {
    return NextResponse.json(
      { error: "SCIM directory requires a connected backend (set BACKEND_URL)" },
      { status: 503 }
    );
  }

  return proxyToBackend(`/scim/v2/Users/${encodeURIComponent(id)}`, {
    method: "PATCH",
    body: parsed.data,
  });
}

export async function DELETE(
  _req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid SCIM user ID" }, { status: 400 });
  }

  if (isStandaloneOfflineMode()) {
    return offlineBackendResponse("SCIM directory requires a connected backend (set BACKEND_URL)");
  }

  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const backendUrl = resolveBackendUrl();
  if (!backendUrl) {
    return offlineBackendResponse("Backend URL is not configured");
  }

  try {
    const res = await fetchBackend(
      `${backendUrl}/scim/v2/Users/${encodeURIComponent(id)}`,
      {
        method: "DELETE",
        headers: { Authorization: `Bearer ${token}` },
      }
    );

    if (res.status === 204) {
      return new NextResponse(null, { status: 204 });
    }

    const data = await safeUpstreamJson(res, {
      error: "Invalid response from SCIM service",
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to SCIM service" },
      { status: 502 }
    );
  }
}
