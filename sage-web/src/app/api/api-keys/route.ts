import { NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId, safeJsonBody } from "@/lib/proxy-utils";

export async function GET() {
  return proxyToBackend("/api-keys", {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to API key service",
    invalidResponseMessage: "Invalid response from API key service",
  });
}

export async function POST(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ name?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const name = typeof parsed.data.name === "string" ? parsed.data.name.trim() : "";
  if (!name) {
    return NextResponse.json({ error: "API key name is required" }, { status: 400 });
  }

  return proxyToBackend(`/api-keys?name=${encodeURIComponent(name)}`, {
    method: "POST",
    requireAuth: true,
    offlineMessage: "Failed to connect to API key service",
    invalidResponseMessage: "Invalid response from API key service",
  });
}

export async function DELETE(req: Request) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const id = new URL(req.url).searchParams.get("id");
  if (!id) return NextResponse.json({ error: "Missing key id" }, { status: 400 });
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid key id" }, { status: 400 });
  }

  return proxyToBackend(`/api-keys/${encodeURIComponent(id)}`, {
    method: "DELETE",
    requireAuth: true,
    offlineMessage: "Failed to connect to API key service",
    invalidResponseMessage: "Invalid response from API key service",
  });
}
