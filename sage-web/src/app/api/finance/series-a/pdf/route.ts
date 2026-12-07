import { serveBackendPdfWithFallback } from "@/lib/pdf-fallback";

export async function GET() {
  return serveBackendPdfWithFallback({
    backendPath: "/api/finance/series-a/pdf",
    filename: "SageAI_Series_A_Due_Diligence_Dossier_v8.7.pdf",
    artifactName: "SageAI_Series_A_Due_Diligence_Dossier_v8.7.pdf",
    title: "SageAI Series A Institutional Investment Memorandum (v8.7)",
    summaryLines: [
      "Classification: CONFIDENTIAL INVESTOR DATA ROOM",
      "Recognized ARR: $840,000 | Projected Year 1 ARR: $3,400,000 | Net Revenue Retention: 142.0%",
      "Target Raise: $6,000,000 | Pre-Money Valuation: $25,000,000 | CAC Payback: <= 2.0 months",
      "Platform Capabilities: Autonomous Multi-Agent Pentesting, SagePatch Remediation, Sovereign Compliance Fabric",
      "Enterprise Traction: Design-partner deployments across regulated financial, defense, and cloud workloads",
      "Capital Efficiency: Disciplined R&D velocity, multi-cloud FinOps governance, and durable gross margins",
      "Generated in Standalone Edge Fallback Mode — connect FastAPI backend for full live financial model export.",
    ],
  });
}
