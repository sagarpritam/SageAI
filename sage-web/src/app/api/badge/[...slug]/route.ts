import { NextRequest, NextResponse } from "next/server";
import { resolveBackendUrl } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

const FALLBACK_SVG = `<svg xmlns="http://www.w3.org/2000/svg" width="168" height="20" role="img" aria-label="SageAI Security: Scan Free"><rect width="102" height="20" fill="#18181b"/><rect x="102" width="66" height="20" fill="#10b981"/><g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11"><text x="51" y="14">SageAI Security</text><text x="135" y="14" font-weight="bold">Scan Free</text></g></svg>`;

export async function GET(
  _req: NextRequest,
  context: { params: Promise<{ slug: string[] }> }
) {
  const { slug } = await context.params;
  if (!slug || slug.length === 0 || isStandaloneOfflineMode()) {
    return new NextResponse(FALLBACK_SVG, {
      status: 200,
      headers: {
        "Content-Type": "image/svg+xml",
        "Cache-Control": "public, max-age=60",
      },
    });
  }

  const safePath = slug.map((part) => encodeURIComponent(part)).join("/");
  try {
    const res = await fetch(`${resolveBackendUrl()}/badge/${safePath}`, {
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
    });
    if (!res.ok) {
      return new NextResponse(FALLBACK_SVG, {
        status: res.status,
        headers: { "Content-Type": "image/svg+xml" },
      });
    }
    const svg = await res.text();
    return new NextResponse(svg, {
      status: 200,
      headers: {
        "Content-Type": "image/svg+xml",
        "Cache-Control": "public, max-age=300",
      },
    });
  } catch {
    return new NextResponse(FALLBACK_SVG, {
      status: 200,
      headers: {
        "Content-Type": "image/svg+xml",
        "Cache-Control": "public, max-age=60",
      },
    });
  }
}
