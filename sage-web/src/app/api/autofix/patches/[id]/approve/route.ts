import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid patch ID" }, { status: 400 });
  }

  const { searchParams } = new URL(req.url);
  const simulate = searchParams.get("simulate");
  const backendPath = simulate
    ? `/autofix/patches/${encodeURIComponent(id)}/approve?simulate=${encodeURIComponent(simulate)}`
    : `/autofix/patches/${encodeURIComponent(id)}/approve`;

  return proxyToBackend(backendPath, {
    method: "POST",
    body: {},
    requireAuth: true,
    offlineMessage: "Failed to connect to autofix service",
    invalidResponseMessage: "Invalid response from autofix service",
  });
}
