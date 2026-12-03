import { NextRequest, NextResponse } from "next/server";
import {
  buildBackendAuthHeaders,
  requireUserToken,
  resolveBackendUrl,
} from "@/lib/backend-proxy";
import {
  fetchBackend,
  isValidResourceId,
  sanitizeFilenamePrefix,
  safeUpstreamJson,
} from "@/lib/proxy-utils";

export async function GET(
  _req: NextRequest,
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

  try {
    const headers = await buildBackendAuthHeaders(auth.token);
    const res = await fetchBackend(
      `${resolveBackendUrl()}/reports/${encodeURIComponent(id)}/sarif`,
      { headers }
    );

    if (!res.ok) {
      const data = await safeUpstreamJson<{ detail?: string }>(res, {
        detail: "SARIF export failed",
      });
      return NextResponse.json(
        { error: data.detail || "SARIF export failed" },
        { status: res.status }
      );
    }

    const sarifBuffer = await res.arrayBuffer();
    const safePrefix = sanitizeFilenamePrefix(id.slice(0, 8), "scan");
    return new NextResponse(sarifBuffer, {
      status: 200,
      headers: {
        "Content-Type": "application/json",
        "Content-Disposition": `attachment; filename="SageAI_sarif_${safePrefix}.sarif.json"`,
      },
    });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to report service" },
      { status: 502 }
    );
  }
}
