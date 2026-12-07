import { NextRequest } from "next/server";
import { proxyAuthTokenExchange } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  return proxyAuthTokenExchange(req, "/org/invites/accept", {
    failureMessage: "Failed to accept invite",
    offlineMessage: "Failed to connect to organization service",
  });
}
