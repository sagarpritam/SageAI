import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

export async function GET() {
  if (isStandaloneOfflineMode()) {
    return NextResponse.json({
      framework: "SOC 2 Type I",
      organization_id: "offline",
      generated_at: new Date().toISOString(),
      audit_chain_head: "0".repeat(64),
      overall_readiness: "offline_demo",
      controls: [
        {
          control_id: "CC6.1",
          title: "Logical Access Controls, MFA & Identity Sync",
          status: "configured",
          evidence: {
            users_total: 0,
            mfa_enabled_users: 0,
            scim_active_identities: 0,
            rbac_enforced: true,
          },
        },
        {
          control_id: "CC6.6",
          title: "Boundary Protection & Verified Target Ownership",
          status: "effective",
          evidence: {
            require_verified_domains: false,
            ssrf_private_ip_blocking: true,
            network_isolated_sandbox: true,
          },
        },
        {
          control_id: "CC7.2",
          title: "Tamper-Evident Security Monitoring & Audit Chain",
          status: "effective",
          evidence: {
            persisted_audit_log_count: 0,
            audit_log_chain_head_sha256: "0".repeat(64),
            ledger_integrity_valid: true,
            ledger_total_records: 0,
          },
        },
        {
          control_id: "CC8.1",
          title: "Change Management & Human-Approved Automated Remediation",
          status: "effective",
          evidence: {
            total_remediation_patches: 0,
            human_reviewed_patches: 0,
            isolated_pr_branch_policy: true,
          },
        },
      ],
    });
  }

  return proxyToBackend("/compliance/soc2/evidence", { method: "GET" });
}
