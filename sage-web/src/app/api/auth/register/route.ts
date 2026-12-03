import { NextRequest } from "next/server";
import { proxyAuthTokenExchange } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  return proxyAuthTokenExchange(req, "/auth/register", {
    failureMessage: "Registration failed",
    offlineMessage: "Failed to connect to authentication service",
  });
}
