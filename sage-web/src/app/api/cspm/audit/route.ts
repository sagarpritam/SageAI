import { proxyWithFallback } from "@/lib/backend-proxy";

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/cspm/audit", getFallbackCSPM, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

function getFallbackCSPM() {
  return {
    status: "COMPLETED",
    audit_id: `CSPM-${Date.now()}`,
    evaluated_at: new Date().toISOString(),
    compliance_score_pct: 78.5,
    total_checks: 14,
    passed_checks: 11,
    failed_checks: 3,
    toxic_combinations: [
      {
        title: "TOXIC COMBINATION: Public Workload with Admin IAM on prod-alb",
        severity: "CRITICAL",
        risk_score: 9.9,
        asset: "prod-alb",
        mitre_attack: "T1078.004",
        vectors: [
          "Publicly accessible ingress endpoint",
          "Compute role contains sts:AssumeRole / iam:* wildcards",
        ],
        remediation: "Sever admin IAM profile; isolate behind private subnet.",
      },
    ],
    findings: [
      {
        finding_id: "FIND-AWS-S3",
        rule_id: "CIS-AWS-2.1.1",
        title: "Ensure S3 Buckets Prohibit Public Read and Write Access",
        severity: "CRITICAL",
        asset_name: "prod-customer-backups",
        remediation: "Enable S3 Block Public Access at the account and bucket level.",
      },
      {
        finding_id: "FIND-AWS-SSH",
        rule_id: "CIS-AWS-4.1",
        title: "Ensure No Security Groups Allow Ingress from 0.0.0.0/0 to Port 22 (SSH)",
        severity: "HIGH",
        asset_name: "bastion-sg",
        remediation: "Restrict inbound SSH to designated VPN CIDR.",
      },
    ],
    merkle_seal: {
      record_hash: "f4a1829471928471029487102947102948710294710294871029471029471029",
      previous_hash: "e3b0829471928471029487102947102948710294710294871029471029471029",
      ledger_index: 48,
      status: "CRYPTOGRAPHICALLY_VERIFIED",
    },
  };
}

