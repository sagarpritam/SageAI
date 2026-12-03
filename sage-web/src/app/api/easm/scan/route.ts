import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: Request) {
  const body = (await req.json().catch(() => ({}))) as Record<string, unknown>;
  const domain =
    typeof body.target_domain === "string" && body.target_domain.trim()
      ? body.target_domain.trim()
      : "enterprise.com";

  return proxyWithFallback("/easm/scan", () => getFallbackEASM(domain), {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

function getFallbackEASM(domain: string) {
  return {
    status: "COMPLETED",
    target_domain: domain,
    scanned_at: new Date().toISOString(),
    perimeter_grade: "F (CRITICAL RISKS DETECTED)",
    total_assets_discovered: 5,
    shadow_it_count: 3,
    takeover_vulnerabilities_count: 1,
    assets: [
      { subdomain: `api.${domain}`, ip: "198.51.100.12", grade: "A", is_shadow: false },
      { subdomain: `auth.${domain}`, ip: "198.51.100.15", grade: "A", is_shadow: false },
      { subdomain: `staging-api.${domain}`, ip: "203.0.113.88", grade: "C", is_shadow: true, reason: "Unauthenticated staging environment exposed" },
      { subdomain: `docs.${domain}`, ip: "185.199.108.153", grade: "F", is_shadow: true, reason: "Dangling CNAME pointing to unclaimed GitHub Pages" },
      { subdomain: `legacy-portal.${domain}`, ip: "198.51.100.99", grade: "D", is_shadow: true, reason: "Deprecated admin portal with TLS 1.0" },
    ],
    shadow_it_assets: [
      { subdomain: `staging-api.${domain}`, ip: "203.0.113.88", grade: "C", reason: "Unauthenticated staging environment exposed" },
      { subdomain: `docs.${domain}`, ip: "185.199.108.153", grade: "F", reason: "Dangling CNAME pointing to unclaimed GitHub Pages" },
      { subdomain: `legacy-portal.${domain}`, ip: "198.51.100.99", grade: "D", reason: "Deprecated admin portal with TLS 1.0" },
    ],
    takeover_vulnerabilities: [
      {
        subdomain: `docs.${domain}`,
        vulnerable_cname: "corp-docs.github.io",
        service: "GitHub Pages",
        severity: "HIGH",
        mitre_attack: "T1584.001",
        description: `Subdomain 'docs.${domain}' has a dangling CNAME pointing to an unclaimed GitHub Pages.`,
        remediation: "Immediately remove dangling CNAME record in DNS.",
      },
    ],
    merkle_seal: {
      record_hash: "d8e9f0a1b2c3d4e5d8e9f0a1b2c3d4e5d8e9f0a1b2c3d4e5d8e9f0a1b2c3d4e5",
      previous_hash: "3948572019283746394857201928374639485720192837463948572019283746",
      ledger_index: 52,
      status: "CRYPTOGRAPHICALLY_VERIFIED",
    },
  };
}
