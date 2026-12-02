import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode, isValidResourceId } from "@/lib/proxy-utils";

export async function POST(
  _req: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid DLQ job ID" }, { status: 400 });
  }

  if (isStandaloneOfflineMode()) {
    return NextResponse.json(
      { error: "DLQ replay requires a connected backend (set BACKEND_URL)" },
      { status: 503 }
    );
  }

  return proxyToBackend(`/ops/dlq/${encodeURIComponent(id)}/replay`, {
    method: "POST",
  });
}
