import { NextRequest, NextResponse } from "next/server";
import { proxyToBackend, requireUserToken } from "@/lib/backend-proxy";
import { isValidResourceId } from "@/lib/proxy-utils";

export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const auth = await requireUserToken();
  if (!auth.ok) {
    return auth.response;
  }

  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid scan ID" }, { status: 400 });
  }

  const lang = new URL(req.url).searchParams.get("lang") || "en";
  if (!isValidResourceId(lang)) {
    return NextResponse.json({ error: "Invalid language code" }, { status: 400 });
  }

  return proxyToBackend(
    `/reports/${encodeURIComponent(id)}/debrief?lang=${encodeURIComponent(lang)}`,
    {
      method: "GET",
      timeoutMs: 45000,
      requireAuth: true,
      offlineMessage: "Failed to generate multilingual debrief",
      invalidResponseMessage: "Failed to parse multilingual debrief",
    }
  );
}
