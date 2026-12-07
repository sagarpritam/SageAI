import { serveBackendPdfWithFallback } from "@/lib/pdf-fallback";

export async function GET() {
  return serveBackendPdfWithFallback({
    backendPath: "/api/board/dossier/pdf",
    filename: "SageAI_Board_of_Directors_Security_Dossier_v8.7.pdf",
    artifactName: "SageAI_Board_of_Directors_Security_Dossier_v8.7.pdf",
    title: "SageAI Enterprise Board of Directors Security Dossier (v8.7)",
    useAuthCookie: true,
    summaryLines: [
      "Classification: BOARD RESTRICTED & AUDIT CERTIFIED",
      "Recognized ARR: $840,000 | Active Enterprise Pilots: 4 | Compliance: SOC 2 Type II, ISO 27001, DORA",
      "Defense Architecture: Post-Quantum ML-KEM-1024, Zero-Egress Enclaves, eBPF Runtime Guard, SagePatch AutoFix",
      "Governance Controls: Cryptographic hash-chained audit logs, RBAC policy enforcement, and automated triage",
      "Continuous Telemetry: Closed-loop verification, deterministic Merkle audit ledger, and multi-region failover SLA",
      "Incident Response: Autonomous containment playbooks, deception honeynet attribution, and board risk scoring",
      "Generated in Standalone Edge Fallback Mode — connect FastAPI backend for live tenant telemetry export.",
    ],
  });
}
