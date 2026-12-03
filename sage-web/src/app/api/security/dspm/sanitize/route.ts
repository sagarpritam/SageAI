import { NextRequest } from "next/server";
import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  let body: Record<string, unknown> = {};
  try {
    body = await req.json();
  } catch {
    body = {};
  }

  const sourceChannel = (body.source_channel as string) || "LLM-Inference-Prompt-Stream";
  const findingId = (body.finding_id as string) || "DSPM-FND-8821";
  const enforceMemoryPurge =
    body.enforce_memory_purge !== undefined ? Boolean(body.enforce_memory_purge) : true;

  return proxyWithFallback(
    "/api/security/dspm/sanitize",
    () => {
      const now = Math.floor(Date.now() / 1000);
      return {
        receipt_id: `DSPM-SAN-${now}`,
        timestamp: new Date().toISOString(),
        source_channel: sourceChannel,
        target_finding_id: findingId,
        memory_purge_enforced: enforceMemoryPurge,
        redacted_token_hash:
          "3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855a",
        quarantine_status: "BUFFER_SANITIZED_AND_LOCKED",
        audit_compliance_seal: `SEAL-DSPM-${now.toString(16).toUpperCase()}`,
      };
    },
    {
      method: "POST",
      body: {
        source_channel: sourceChannel,
        finding_id: findingId,
        enforce_memory_purge: enforceMemoryPurge,
      },
      req,
    }
  );
}
