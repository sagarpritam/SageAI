import { NextRequest, NextResponse } from "next/server";
import {
  buildBackendAuthHeaders,
  requireUserToken,
  resolveBackendUrl,
} from "@/lib/backend-proxy";
import { fetchBackend } from "@/lib/proxy-utils";

const ALLOWED_ASSET_EXPORT_FORMATS = new Set(["csv", "json"]);

export async function GET(req: NextRequest) {
  const auth = await requireUserToken(req);
  if (!auth.ok) {
    return auth.response;
  }

  const sp = req.nextUrl.searchParams;
  const rawFormat = (sp.get("format") || "csv").trim().toLowerCase();
  if (!ALLOWED_ASSET_EXPORT_FORMATS.has(rawFormat)) {
    return NextResponse.json(
      { error: "Export format must be csv or json" },
      { status: 400 }
    );
  }

  const upstreamParams = new URLSearchParams({ format: rawFormat });
  for (const key of ["asset_type", "risk_level", "status", "is_verified", "q"]) {
    const val = sp.get(key);
    if (val !== null && val !== "") {
      upstreamParams.set(key, val.slice(0, 128));
    }
  }

  try {
    const headers = await buildBackendAuthHeaders(auth.token);
    const res = await fetchBackend(
      `${resolveBackendUrl()}/assets/export?${upstreamParams.toString()}`,
      { headers }
    );
    if (!res.ok) {
      return NextResponse.json(
        { error: "Asset inventory export failed" },
        { status: res.status }
      );
    }

    const body = await res.arrayBuffer();
    const contentType =
      rawFormat === "json" ? "application/json" : "text/csv; charset=utf-8";
    return new NextResponse(body, {
      status: 200,
      headers: {
        "Content-Type": contentType,
        "Content-Disposition": `attachment; filename="sageai-assets.${rawFormat}"`,
      },
    });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to asset inventory service" },
      { status: 502 }
    );
  }
}
