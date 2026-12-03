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
      `${resolveBackendUrl()}/reports/${encodeURIComponent(id)}/pdf`,
      { headers },
      45000
    );

    if (!res.ok) {
      if (res.status === 402) {
        const err = await safeUpstreamJson<{ detail?: string }>(res, {});
        return NextResponse.json(
          { error: err.detail || "Upgrade required" },
          { status: 402 }
        );
      }
      return NextResponse.json(
        { error: "PDF generation failed" },
        { status: res.status }
      );
    }

    const pdfBuffer = await res.arrayBuffer();
    const safePrefix = sanitizeFilenamePrefix(id, "report");

    return new NextResponse(pdfBuffer, {
      status: 200,
      headers: {
        "Content-Type": "application/pdf",
        "Content-Disposition": `attachment; filename="sageai-report-${safePrefix}.pdf"`,
      },
    });
  } catch {
    return NextResponse.json(
      { error: "Backend unreachable" },
      { status: 502 }
    );
  }
}
