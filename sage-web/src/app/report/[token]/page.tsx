import { Shield, Sparkles, AlertTriangle } from "lucide-react";
import Link from "next/link";
import { RiskGauge } from "@/components/RiskGauge";
import { VulnerabilityList } from "@/components/VulnerabilityList";
import type { Metadata } from "next";
import { SITE_URL } from "@/lib/platform";
import { isStandaloneOfflineMode, isValidResourceId } from "@/lib/proxy-utils";

interface PublicScanData {
  target: string;
  timestamp: string;
  risk_summary: {
    risk_score: number;
    risk_level: string;
  };
  findings: Parameters<typeof VulnerabilityList>[0]["vulnerabilities"];
}

async function fetchPublicReport(token: string): Promise<{
  data: PublicScanData | null;
  error: string | null;
}> {
  if (!isValidResourceId(token)) {
    return { data: null, error: "Invalid report link token." };
  }

  if (isStandaloneOfflineMode()) {
    return {
      data: null,
      error: "Public report unavailable (backend not configured).",
    };
  }

  const backendUrl = process.env.BACKEND_URL || "http://localhost:8000";
  try {
    const res = await fetch(
      `${backendUrl}/scan/public/${encodeURIComponent(token)}`,
      {
        cache: "no-store",
        signal: AbortSignal.timeout(5000),
      }
    );
    if (!res.ok) {
      return { data: null, error: "Report not found or link has expired." };
    }
    const scanData = (await res.json()) as PublicScanData;
    return { data: scanData, error: null };
  } catch {
    return { data: null, error: "Could not load report data." };
  }
}

export async function generateMetadata(
  { params }: { params: Promise<{ token: string }> }
): Promise<Metadata> {
  const { token } = await params;
  const { data: scanData } = await fetchPublicReport(token);

  if (scanData) {
    const findingCount = scanData.findings?.length || 0;
    const title = `SageAI Pentest: ${scanData.target}`;
    const description = `Autonomous AI pentest found ${findingCount} vulnerabilities on ${scanData.target} with a ${scanData.risk_summary?.risk_level || "Medium"} risk level. View the full interactive security report.`;

    return {
      title,
      description,
      openGraph: {
        title,
        description,
        url: `${SITE_URL}/report/${token}`,
        type: "website",
      },
      twitter: {
        card: "summary_large_image",
        title,
        description,
      },
    };
  }

  return {
    title: "SageAI Security Report",
    description: "View the results of an autonomous AI pentest.",
  };
}

function computeGrade(score: number, findings: PublicScanData["findings"]) {
  const crit = findings.filter((f) => String(f.severity || "").toLowerCase() === "critical").length;
  const high = findings.filter((f) => String(f.severity || "").toLowerCase() === "high").length;
  const med = findings.filter((f) => String(f.severity || "").toLowerCase() === "medium").length;
  const penalty = Math.max(score || 0, crit * 35 + high * 15 + med * 5);
  const safety = Math.max(0, Math.min(100, Math.round(100 - penalty)));
  if (crit > 0 || safety < 40) return { grade: safety < 25 ? "F" : "D", safety };
  if (high >= 2 || safety < 65) return { grade: "C", safety };
  if (high === 1 || safety < 82) return { grade: "B", safety };
  if (safety >= 96 && med === 0) return { grade: "A+", safety };
  return { grade: "A", safety };
}

// Server Component
export default async function PublicReportPage({
  params,
}: {
  params: Promise<{ token: string }>;
}) {
  const { token } = await params;
  const { data: scanData, error } = await fetchPublicReport(token);

  if (error || !scanData) {
    return (
      <div className="min-h-screen bg-black text-emerald-50 flex flex-col items-center justify-center p-4">
        <Shield className="w-16 h-16 text-zinc-700 mb-6" />
        <h1 className="text-2xl font-mono text-zinc-400 mb-4">{error || "Loading..."}</h1>
        <Link href="/" className="text-emerald-500 hover:text-emerald-400 font-mono underline">
          Run your own scan with SageAI
        </Link>
      </div>
    );
  }

  const { grade, safety } = computeGrade(scanData.risk_summary.risk_score, scanData.findings);
  const badgeUrl = `${SITE_URL}/api/badge/scan/${token}`;
  const reportUrl = `${SITE_URL}/report/${token}`;
  const badgeSnippet = `[![SageAI Grade ${grade}](${badgeUrl})](${reportUrl})`;

  return (
    <main className="min-h-screen bg-black text-emerald-50 font-sans selection:bg-emerald-500/30">
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-emerald-900/20 via-black to-black z-0 pointer-events-none" />

      {/* Viral CTA Banner */}
      <div className="relative z-20 w-full bg-emerald-500 text-black py-3 px-4 flex flex-col sm:flex-row items-center justify-center gap-4 shadow-[0_0_20px_rgba(16,185,129,0.4)]">
        <div className="flex items-center gap-2 font-bold flex-wrap justify-center text-sm sm:text-base">
          <Sparkles className="w-5 h-5" />
          <span>This is a read-only security report generated by SageAI.</span>
        </div>
        <Link 
          href="/" 
          className="bg-black text-emerald-400 px-5 py-1.5 rounded-full font-bold text-sm hover:bg-zinc-900 transition-colors whitespace-nowrap"
        >
          Run a Free Scan
        </Link>
      </div>

      <div className="relative z-10 max-w-5xl mx-auto px-4 py-12 space-y-16">
        
        {/* Header */}
        <div className="text-center space-y-4">
          <div className="inline-flex p-4 bg-emerald-900/30 rounded-full mb-2">
            <Shield className="w-10 h-10 text-emerald-500" />
          </div>
          <h1 className="text-4xl md:text-5xl font-black mb-2">Security Assessment Report</h1>
          <p className="text-xl text-zinc-400 font-mono">Target: <span className="text-emerald-400">{scanData.target}</span></p>
          <p className="text-sm text-zinc-500 font-mono">Scanned on: {new Date(scanData.timestamp).toLocaleString()}</p>
        </div>

        {/* Risk Overview */}
        <section className="flex flex-col items-center bg-zinc-950/50 border border-emerald-900/30 rounded-2xl p-8 space-y-6">
          <div className="inline-flex items-center gap-3 px-4 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/30 font-mono text-sm">
            <span className="text-zinc-300">Security Grade</span>
            <span className="font-black text-emerald-400 text-base">{grade}</span>
            <span className="text-zinc-500">({safety}/100)</span>
          </div>
          <h2 className="text-2xl font-bold mb-4 text-emerald-400">Risk Assessment</h2>
          <RiskGauge 
            score={scanData.risk_summary.risk_score} 
            level={scanData.risk_summary.risk_level} 
            totalFindings={scanData.findings.length} 
          />
          <div className="w-full max-w-xl bg-black/70 border border-zinc-800 rounded-xl p-4 text-left space-y-2">
            <div className="text-xs font-mono uppercase tracking-wider text-emerald-400">
              Embeddable README Security Badge
            </div>
            <pre className="text-xs font-mono text-zinc-300 overflow-x-auto select-all">{badgeSnippet}</pre>
          </div>
        </section>

        {/* Findings List */}
        <section>
          <div className="flex items-center justify-between border-b border-white/10 pb-4 mb-6">
            <h2 className="text-2xl font-black text-emerald-400 flex items-center gap-2">
              <AlertTriangle className="w-6 h-6" /> Identified Vulnerabilities
            </h2>
            <span className="font-mono text-zinc-500 text-sm">{scanData.findings.length} findings</span>
          </div>
          
          <VulnerabilityList vulnerabilities={scanData.findings} />
        </section>

        {/* Footer CTA */}
        <div className="mt-20 py-12 border-t border-emerald-900/30 text-center space-y-6">
          <h3 className="text-3xl font-black tracking-tight text-white">Protect your own attack surface</h3>
          <p className="text-zinc-400 max-w-lg mx-auto">
            SageAI autonomous agents find critical vulnerabilities in 60 seconds.
          </p>
          <Link 
            href="/"
            className="inline-block px-8 py-4 bg-emerald-500 hover:bg-emerald-400 text-black font-bold rounded-lg shadow-[0_0_30px_rgba(16,185,129,0.3)] transition-all hover:scale-105"
          >
            Start your free scan today →
          </Link>
        </div>

      </div>
    </main>
  );
}
