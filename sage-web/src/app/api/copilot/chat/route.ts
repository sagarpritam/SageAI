import { NextRequest, NextResponse } from "next/server";
import {
  buildBackendAuthHeaders,
  requireUserToken,
  resolveBackendUrl,
} from "@/lib/backend-proxy";
import { fetchBackend, safeJsonBody, safeUpstreamJson } from "@/lib/proxy-utils";

export async function POST(req: NextRequest) {
  const auth = await requireUserToken(req, { allowBearerHeader: true });
  if (!auth.ok) {
    return auth.response;
  }

  const parsed = await safeJsonBody<{ stream?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  try {
    const body = parsed.data;
    const isStream = body.stream !== false; // Default to streaming if not explicitly false
    const headers = await buildBackendAuthHeaders(auth.token, {
      "Content-Type": "application/json",
    });

    // Bound only initial connection/header handshake so long-running SSE streams complete uninterrupted.
    const connectController = new AbortController();
    const connectTimeout = setTimeout(() => connectController.abort(), 30000);
    let backendRes: Response;
    try {
      backendRes = await fetchBackend(
        `${resolveBackendUrl()}/copilot/chat`,
        {
          method: "POST",
          headers,
          body: JSON.stringify({
            ...body,
            stream: isStream,
          }),
          signal: connectController.signal,
        },
        30000
      );
    } finally {
      clearTimeout(connectTimeout);
    }

    if (!backendRes.ok) {
      return NextResponse.json(
        { error: `Backend error: ${backendRes.statusText || backendRes.status}` },
        { status: backendRes.status }
      );
    }

    if (isStream && backendRes.body) {
      // Pipe through the Server-Sent Events stream
      return new Response(backendRes.body, {
        headers: {
          "Content-Type": "text/event-stream",
          "Cache-Control": "no-cache",
          Connection: "keep-alive",
        },
      });
    }

    // JSON response fallback
    const data = await safeUpstreamJson(backendRes, {
      error: "Invalid response from SageAI Copilot backend",
    });
    return NextResponse.json(data);
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to SageAI Copilot backend" },
      { status: 502 }
    );
  }
}
