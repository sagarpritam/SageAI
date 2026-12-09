"use client";

import { useState, useEffect, useRef } from "react";
import { Shield } from "lucide-react";
import Link from "next/link";
import { ScanInput } from "@/components/ScanInput";
import { HackerMode } from "@/components/HackerMode";
import { VulnerabilityList, Vulnerability } from "@/components/VulnerabilityList";
import { ReportView, ScanReport } from "@/components/ReportView";
import { AttackGraph, GraphData } from "@/components/AttackGraph";
import { RiskGauge } from "@/components/RiskGauge";
import { ExportButton } from "@/components/ExportButton";
import { ShareButton } from "@/components/ShareButton";
import axios from "axios";
import posthog from "posthog-js";
import { PLATFORM_VERSION, SITE_URL } from "@/lib/platform";

interface RiskData {
  risk_score: number;
  risk_level: string;
  total_findings: number;
}

export default function Home() {
  const [scanState, setScanState] = useState<"idle" | "running" | "completed">("idle");
  const [scanId, setScanId] = useState<string | null>(null);
  const [scanError, setScanError] = useState<string | null>(null);
  const [cancelling, setCancelling] = useState(false);
  const [logs, setLogs] = useState<string[]>([]);
  
  // Results State
  const [vulnerabilities, setVulnerabilities] = useState<Vulnerability[]>([]);
  const [report, setReport] = useState<ScanReport | null>(null);
  const [graphData, setGraphData] = useState<GraphData | null>(null);
  const [riskData, setRiskData] = useState<RiskData | null>(null);

  // Connection & Polling State Refs
  const activeWsRef = useRef<WebSocket | null>(null);
  const pollTimerRef = useRef<NodeJS.Timeout | null>(null);
  const isPollingRef = useRef<boolean>(false);
  const isCompletedRef = useRef<boolean>(false);

  // Clean up timers and sockets on unmount
  useEffect(() => {
    const handleCancelScan = async () => {
    if (!scanId || cancelling) return;
    setCancelling(true);
    try {
      await axios.post(`/api/scan/${encodeURIComponent(scanId)}/cancel`);
      if (activeWsRef.current) {
        activeWsRef.current.close();
        activeWsRef.current = null;
      }
      if (pollTimerRef.current) {
        clearTimeout(pollTimerRef.current);
        pollTimerRef.current = null;
      }
      isPollingRef.current = false;
      setScanState("idle");
      setLogs((prev) => [...prev, "[-] Scan cancelled by user."]);
    } catch {
      setScanError("Failed to cancel scan. It may have already completed.");
    } finally {
      setCancelling(false);
    }
  };

  return () => {
      if (activeWsRef.current) {
        activeWsRef.current.close();
        activeWsRef.current = null;
      }
      if (pollTimerRef.current) {
        clearTimeout(pollTimerRef.current);
        pollTimerRef.current = null;
      }
    };
  }, []);

  const startScan = async (target: string, allowActiveProbes = false) => {
    // Reset connection refs for new scan
    if (activeWsRef.current) {
      activeWsRef.current.close();
      activeWsRef.current = null;
    }
    if (pollTimerRef.current) {
      clearTimeout(pollTimerRef.current);
      pollTimerRef.current = null;
    }
    isPollingRef.current = false;
    isCompletedRef.current = false;

    setScanState("running");
    setScanError(null);
    setCancelling(false);
    setLogs([]);
    posthog.capture('scan_initiated', { target, allow_active_probes: allowActiveProbes });

    let newScanId: string | null = null;

    try {
      // Proxy through Next.js API for rate limiting 
      const res = await axios.post("/api/scan", {
        target,
        allow_active_probes: allowActiveProbes,
      });
      
      if (res.data?.limitReached) {
        setScanState("idle");
        const limitMsg = "Free scan limit reached! Upgrade on Pricing or configure Founder Mode to continue.";
        setScanError(limitMsg);
        setLogs([`[-] ${limitMsg}`]);
        return;
      }

      if (typeof res.data?.scan_id === "string" && res.data.scan_id) {
        newScanId = res.data.scan_id;
      }
    } catch (e: unknown) {
      const status = axios.isAxiosError(e) ? e.response?.status : undefined;
      const errData = axios.isAxiosError(e)
        ? (e.response?.data as { error?: string; detail?: string; limitReached?: boolean } | undefined)
        : undefined;

      if (status === 401) {
        setScanState("idle");
        const authMsg = "Please sign in to launch an autonomous scan.";
        setScanError(authMsg);
        setLogs([`[-] ${authMsg}`]);
        return;
      }
      if (status === 402) {
        setScanState("idle");
        const msg = errData?.error || "Monthly scan limit reached. Upgrade to Pro for unlimited scans.";
        setScanError(msg);
        setLogs([`[-] ${msg}`]);
        return;
      }
      if (status === 403 && errData?.limitReached) {
        setScanState("idle");
        const limitMsg = "Free scan limit reached! Upgrade on Pricing or configure Founder Mode to continue.";
        setScanError(limitMsg);
        setLogs([`[-] ${limitMsg}`]);
        return;
      }

      const fallbackMsg =
        errData?.error ||
        errData?.detail ||
        "Scan engine backend unreachable (configure BACKEND_URL).";
      setScanState("idle");
      setScanError(fallbackMsg);
      setLogs([`[-] ${fallbackMsg}`]);
      return;
    }

    if (!newScanId) {
      const missingIdMsg = "Scan engine did not return a scan ID.";
      setScanState("idle");
      setScanError(missingIdMsg);
      setLogs([`[-] ${missingIdMsg}`]);
      return;
    }
    
    setScanId(newScanId);
    
    // Clear initial logs
    setLogs(["[+] Initializing neural exploit engine...", "[+] Binding to OSINT streams..."]);

    // Connect WebSocket for real-time logs
    connectWebSocket(newScanId, target);
  };

  const connectWebSocket = (id: string, target: string) => {
    const wsBase =
      process.env.NEXT_PUBLIC_WS_URL ||
      (typeof window !== "undefined" && window.location.hostname !== "localhost"
        ? `${window.location.protocol === "https:" ? "wss:" : "ws:"}//${window.location.host}`
        : "ws://localhost:8000");

    let ws: WebSocket;
    try {
      ws = new WebSocket(`${wsBase}/ws/scan/${id}`);
      activeWsRef.current = ws;
    } catch (err: unknown) {
      console.warn("WebSocket initialization failed, falling back to telemetry polling", err);
      pollScan(id);
      return;
    }
    
    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.type === "ping") return;

        if (data.status === "failed" || data.status === "error") {
          ws.close();
          setScanState("idle");
          const msg = data.message || data.error || "Scan execution failed.";
          setScanError(msg);
          setLogs(prev => [...prev, `[-] Scan execution error: ${msg}`]);
          return;
        }
        
        const phaseName = data.phase ? data.phase.toUpperCase() : "PROGRESS";
        const findings = data.findings_count || 0;
        const progressStr = data.progress !== undefined && data.total !== undefined
          ? `${data.progress}/${data.total}`
          : (data.progress !== undefined ? `${data.progress}%` : "Running");
        const logLine = `[+] Phase: ${phaseName} | Progress: ${progressStr} | Findings: ${findings}`;
        
        setLogs(prev => {
          // Avoid duplicate logs if phase doesn't change
          if (prev[prev.length - 1] === logLine) return prev;
          return [...prev, logLine];
        });
        
        if (data.status === "complete" || data.status === "completed") {
          isCompletedRef.current = true;
          ws.close();
          fetchFinalResults(id);
        }
      } catch (e: unknown) {
        console.error("WS Parse Error", e);
      }
    };
    
    ws.onerror = (e) => {
      console.warn("WebSocket stream error, transitioning to polling", e);
      if (!isCompletedRef.current) {
        pollScan(id);
      }
    };

    ws.onclose = (e) => {
      // Seamlessly fall back to polling if connection drops prematurely before completion
      if (!isCompletedRef.current && e.code !== 1000) {
        console.log(`WebSocket closed unexpectedly (code: ${e.code}), transitioning to polling fallback`);
        pollScan(id);
      }
    };
  };

  const applyCompletedScan = (data: {
    analyzed_findings?: Vulnerability[];
    report?: ScanReport | null;
    graph?: GraphData | null;
    risk?: RiskData | null;
  }) => {
    setVulnerabilities(data.analyzed_findings || []);
    setReport(data.report || null);
    setGraphData(data.graph || null);
    setRiskData(data.risk || null);
    setScanState("completed");
    setLogs(prev => [...prev, "[!] Finalizing OSINT Aggregation...", "[+] Scan Completed Successfully!"]);
  };

  const fetchFinalResults = async (id: string) => {
    try {
      const res = await axios.get(`/api/scan/${id}`);
      if (res.data.status === "completed") {
        applyCompletedScan(res.data);
      }
    } catch (e: unknown) {
      console.error("Failed to fetch final results via proxy", e);
      const msg = axios.isAxiosError(e)
        ? (e.response?.data as { error?: string; detail?: string } | undefined)?.error ||
          (e.response?.data as { error?: string; detail?: string } | undefined)?.detail ||
          e.message
        : "Failed to fetch scan results.";
      setScanError(msg || "Failed to fetch scan results.");
      setScanState("idle");
    }
  };

  // Resilient fallback polling if WebSocket is unavailable or dropped
  const pollScan = (id: string) => {
    if (isPollingRef.current || isCompletedRef.current) return;
    isPollingRef.current = true;

    if (pollTimerRef.current) {
      clearTimeout(pollTimerRef.current);
      pollTimerRef.current = null;
    }

    let consecutiveErrors = 0;

    const checkStatus = async () => {
      if (isCompletedRef.current) return;

      try {
        const res = await axios.get(`/api/scan/${id}`);
        consecutiveErrors = 0;
        const data = res.data;

        if (data.status === "completed") {
          isCompletedRef.current = true;
          isPollingRef.current = false;
          applyCompletedScan(data);
          return;
        }

        if (data.status === "failed" || data.status === "error") {
          isPollingRef.current = false;
          setScanState("idle");
          setLogs(prev => [...prev, "[-] Scan failed during execution."]);
          return;
        }

        // Live progress update during polling
        if (data.stage || data.progress !== undefined) {
          const phaseName = data.stage ? data.stage.toUpperCase() : "ANALYSIS";
          const progressStr = data.progress !== undefined ? `${data.progress}%` : "In Progress";
          const logLine = `[+] Phase: ${phaseName} | Progress: ${progressStr} (via telemetry poll)`;
          setLogs(prev => {
            if (prev[prev.length - 1] === logLine) return prev;
            return [...prev, logLine];
          });
        }
      } catch (e: unknown) {
        consecutiveErrors += 1;
        const status = axios.isAxiosError(e) ? e.response?.status : undefined;
        if (status === 401 || status === 404 || status === 502 || status === 503 || consecutiveErrors >= 3) {
          isPollingRef.current = false;
          setScanState("idle");
          const msg = "Scan telemetry interrupted: backend engine unavailable.";
          setScanError(msg);
          setLogs(prev => [...prev, `[-] ${msg}`]);
          return;
        }
      }

      setScanState(current => {
        if (current === "running" && !isCompletedRef.current) {
          pollTimerRef.current = setTimeout(checkStatus, 2000);
        } else {
          isPollingRef.current = false;
        }
        return current;
      });
    };

    checkStatus();
  };

  const handleCancelScan = async () => {
    if (!scanId || cancelling) return;
    setCancelling(true);
    try {
      await axios.post(`/api/scan/${encodeURIComponent(scanId)}/cancel`);
      if (activeWsRef.current) {
        activeWsRef.current.close();
        activeWsRef.current = null;
      }
      if (pollTimerRef.current) {
        clearTimeout(pollTimerRef.current);
        pollTimerRef.current = null;
      }
      isPollingRef.current = false;
      setScanState("idle");
      setLogs((prev) => [...prev, "[-] Scan cancelled by user."]);
    } catch {
      setScanError("Failed to cancel scan. It may have already completed.");
    } finally {
      setCancelling(false);
    }
  };

  return (
    <main className="min-h-screen bg-black text-emerald-50 font-sans selection:bg-emerald-500/30 selection:text-emerald-200">
      {/* Background aesthetics */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-emerald-900/10 via-black to-black z-0 pointer-events-none" />
      
      <div className="relative z-10 max-w-6xl mx-auto px-4 py-12 flex flex-col items-center">
        {/* Hero Section */}
        <div className="text-center mb-12 space-y-6">
          <div className="inline-flex items-center justify-center p-4 bg-emerald-900/30 rounded-full mb-4 shadow-[0_0_20px_rgba(16,185,129,0.3)]">
            <Shield className="w-12 h-12 text-emerald-400" />
          </div>
          <h1 className="text-5xl md:text-7xl font-black tracking-tighter bg-clip-text text-transparent bg-gradient-to-br from-emerald-100 to-emerald-600">
            Autonomous AI Pentester
          </h1>
          <p className="text-xl text-emerald-500/80 font-mono tracking-widest uppercase shadow-sm">
            Run a full pentest in 60 seconds
          </p>
          <Link href="/history" className="text-sm font-mono text-emerald-500/50 hover:text-emerald-400 transition-colors underline underline-offset-4">
            View Past Scans →
          </Link>
        </div>

        {/* Scan Input */}
        <div className="w-full flex flex-col items-center mb-16 gap-4">
          {scanState === "idle" && (
            <ScanInput onStartScan={startScan} isLoading={false} />
          )}
          {scanState === "running" && (
            <div className="w-full max-w-2xl text-center space-y-4">
              <ScanInput onStartScan={() => {}} isLoading={true} />
              <div className="w-full h-2 bg-emerald-900/30 rounded-full overflow-hidden">
                <div className="h-full bg-emerald-500 w-full rounded-full animate-[progress_7s_ease-in-out_forwards]" />
              </div>
              {scanId && (
                <div className="flex justify-center">
                  <button
                    type="button"
                    onClick={handleCancelScan}
                    disabled={cancelling}
                    className="px-4 py-1.5 rounded-md border border-rose-500/40 bg-rose-950/40 text-xs font-mono text-rose-300 hover:bg-rose-900/50 transition disabled:opacity-50"
                  >
                    {cancelling ? "Cancelling..." : "Cancel Scan"}
                  </button>
                </div>
              )}
            </div>
          )}
          {scanError && (
            <div
              role="alert"
              className="w-full max-w-2xl rounded-lg border border-amber-500/40 bg-amber-950/30 px-4 py-3 text-sm font-mono text-amber-300 text-center space-y-2"
            >
              <div>{scanError}</div>
              <div className="flex items-center justify-center gap-4 text-xs">
                {scanError.toLowerCase().includes("sign in") && (
                  <Link href="/login" className="underline text-emerald-400 hover:text-emerald-300">
                    Sign In →
                  </Link>
                )}
                {scanError.toLowerCase().includes("limit") && (
                  <Link href="/pricing" className="underline text-emerald-400 hover:text-emerald-300">
                    View Plans →
                  </Link>
                )}
                {(scanError.toLowerCase().includes("verif") ||
                  scanError.toLowerCase().includes("ownership") ||
                  scanError.toLowerCase().includes("scope")) && (
                  <Link href="/dashboard?tab=asm" className="underline text-emerald-400 hover:text-emerald-300">
                    Verify Asset Ownership →
                  </Link>
                )}
                <button
                  type="button"
                  onClick={() => setScanError(null)}
                  className="text-zinc-400 hover:text-white underline"
                >
                  Dismiss
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Live Hacker Mode Logs */}
        {(scanState === "running" || scanState === "completed") && (
          <div className="w-full mb-16 transition-all duration-700">
            <h2 className="text-2xl font-black mb-6 flex items-center gap-2 border-b border-white/10 pb-4">
              <span className="text-emerald-500">_</span> Live Scan Feed
            </h2>
            <HackerMode logs={logs} isScanning={scanState === "running"} />
          </div>
        )}

        {/* Results Sections */}
        {scanState === "completed" && (
          <div className="w-full space-y-16 animate-in fade-in slide-in-from-bottom-8 duration-1000">

            {/* Risk Score Gauge */}
            {riskData && (
              <section className="flex flex-col items-center">
                <h2 className="text-3xl font-black mb-8 border-b border-white/10 pb-4 text-emerald-400 w-full">
                  Threat Assessment
                </h2>
                <RiskGauge
                  score={riskData.risk_score}
                  level={riskData.risk_level}
                  totalFindings={riskData.total_findings}
                />
              </section>
            )}
            
            {/* Viral Share Option */}
            <div className="bg-emerald-900/20 border border-emerald-500/30 rounded-lg p-6 text-center space-y-4 shadow-[0_0_20px_rgba(16,185,129,0.1)]">
              <h3 className="text-xl font-bold text-emerald-400">Scan Complete!</h3>
              <p className="text-zinc-300 max-w-lg mx-auto">
                Share your Hacker Mode run with the world to get a free comprehensive export.
              </p>
              <div className="flex justify-center gap-4 pt-2 flex-wrap">
                {scanId && <ShareButton scanId={scanId} />}
                {scanId && <ExportButton scanId={scanId} />}
                <a 
                  href={`https://twitter.com/intent/tweet?text=${encodeURIComponent(`I just scanned my site with SageAI v${PLATFORM_VERSION} — found ` + vulnerabilities.length + " vulnerabilities. Run your own autonomous pentest in 60 seconds.")}&url=${encodeURIComponent(SITE_URL)}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  onClick={() => posthog.capture('viral_share_twitter_clicked')}
                  className="bg-[#1DA1F2] hover:bg-[#1DA1F2]/80 text-white px-6 py-2 rounded-md font-bold transition flex items-center"
                >
                  Share on Twitter
                </a>
                <a 
                  href={`https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(SITE_URL)}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  onClick={() => posthog.capture('viral_share_linkedin_clicked')}
                  className="bg-[#0A66C2] hover:bg-[#0A66C2]/80 text-white px-6 py-2 rounded-md font-bold transition flex items-center"
                >
                  Share on LinkedIn
                </a>
              </div>
            </div>

            {/* Vulnerabilities */}
            <section>
              <h2 className="text-3xl font-black mb-6 flex items-center gap-2 border-b border-white/10 pb-4 text-emerald-400">
                Identified Vulnerabilities
              </h2>
              <VulnerabilityList vulnerabilities={vulnerabilities} />
            </section>

            {/* AI Report */}
            {report && (
              <section>
                 <h2 className="text-3xl font-black mb-6 border-b border-white/10 pb-4 text-emerald-400">
                  AI Report Summary
                </h2>
                <ReportView report={report} />
              </section>
            )}

            {/* Attack Graph */}
            {graphData && (
              <section>
                 <h2 className="text-3xl font-black mb-6 border-b border-white/10 pb-4 text-emerald-400">
                  Attack Surface Graph
                </h2>
                <AttackGraph data={graphData} />
              </section>
            )}

          </div>
        )}
      </div>

    </main>
  );
}
