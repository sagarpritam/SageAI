import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

export async function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const parsedLimit = Number.parseInt(searchParams.get("limit") || "30", 10);
  const limit = Number.isFinite(parsedLimit) ? Math.min(Math.max(parsedLimit, 1), 100) : 30;

  if (isStandaloneOfflineMode()) {
    return NextResponse.json({
      resourceSpans: [
        {
          resource: {
            attributes: [
              { key: "service.name", value: { stringValue: "sageai-api" } },
              { key: "deployment.environment", value: { stringValue: "offline" } },
            ],
          },
          scopeSpans: [
            {
              scope: { name: "sageai.telemetry", version: "1.0.0" },
              spans: [],
            },
          ],
        },
      ],
    });
  }

  return proxyToBackend(`/telemetry/otel?limit=${limit}`, { method: "GET" });
}
