import { proxyToBackend } from "@/lib/backend-proxy";

export async function GET() {
  return proxyToBackend("/api/asm/events", {
    method: "GET",
    requireAuth: true,
    offlineMessage: "Failed to connect to ASM service",
    invalidResponseMessage: "Invalid response from ASM service",
  });
}
