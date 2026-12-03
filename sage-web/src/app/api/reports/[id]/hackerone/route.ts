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
      `${resolveBackendUrl()}/reports/${encodeURIComponent(id)}/hackerone`,
      { headers }
    );

    if (!res.ok) {
      return NextResponse.json(
        { error: "HackerOne report generation failed" },
        { status: res.status }
      );
    }

    const mdBuffer = await res.arrayBuffer();
    const safePrefix = sanitizeFilenamePrefix(id.slice(0, 8), "scan");
    return new NextResponse(mdBuffer, {
      status: 200,
      headers: {
        "Content-Type": "text/markdown",
        "Content-Disposition": `attachment; filename="hackerone-${safePrefix}.md"`,
      },
    });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to report service" },
      { status: 502 }
    );
  }
}
