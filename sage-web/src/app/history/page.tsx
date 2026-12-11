"use client";

import { useEffect, useState } from "react";
import { Shield, ArrowLeft, ExternalLink, Download, AlertTriangle, X, GitCompare, Search } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import axios from "axios";
import Link from "next/link";
import { motion } from "framer-motion";

interface ScanItem {
  id: string;
  target: string;
  status: string;
  risk_score: number | null;
  risk_level: string | null;
  created_at: string;
}

const riskColors: Record<string, string> = {
  Critical: "bg-red-600 text-white",
  High: "bg-orange-500 text-white",
  Medium: "bg-yellow-500 text-black",
  Low: "bg-emerald-500 text-white",
};

const statusColors: Record<string, string> = {
  completed: "bg-emerald-900/50 text-emerald-400 border-emerald-700",
  running: "bg-blue-900/50 text-blue-400 border-blue-700",
  failed: "bg-red-900/50 text-red-400 border-red-700",
  cancelled: "bg-amber-900/40 text-amber-300 border-amber-700",
  pending: "bg-zinc-800 text-zinc-400 border-zinc-700",
};

interface DiffFinding {
  title: string;
  severity: string;
  fingerprint?: string | null;
}

interface ScanDiffResult {
  baseScan: ScanItem;
  headScan: ScanItem;
  added: DiffFinding[];
  resolved: DiffFinding[];
  unchanged: DiffFinding[];
}

export default function HistoryPage() {
  const [scans, setScans] = useState<ScanItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [targetQuery, setTargetQuery] = useState("");
  const [statusFilter, setStatusFilter] = useState("all");
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [comparing, setComparing] = useState(false);
  const [diffResult, setDiffResult] = useState<ScanDiffResult | null>(null);

  useEffect(() => {
    const fetchScans = async () => {
      try {
        const res = await axios.get("/api/scans");
        setScans(res.data || []);
      } catch (e: unknown) {
        const status = axios.isAxiosError(e) ? e.response?.status : undefined;
        const errData = axios.isAxiosError(e)
          ? (e.response?.data as { error?: string } | undefined)
          : undefined;
        if (status === 401) {
          setError("Please sign in to view your scan history.");
        } else {
          setError(errData?.error || "Could not load scan history. Backend service is offline or unreachable.");
        }
      } finally {
        setLoading(false);
      }
    };
    fetchScans();
  }, []);

  const downloadPdf = async (e: React.MouseEvent, id: string) => {
    e.preventDefault();
    setActionError(null);
    try {
      const res = await fetch(`/api/scan/${id}/pdf`);
      if (res.status === 401) {
        setActionError("Please sign in to export PDF reports.");
        return;
      }
      if (res.status === 402) {
        setActionError(
          "PDF Export requires a Pro or Enterprise plan. Please manage your billing in Settings to upgrade."
        );
        return;
      }
      if (!res.ok) {
        const errData = (await res.json().catch(() => ({}))) as { error?: string };
        throw new Error(errData.error || "PDF download failed.");
      }

      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `sageai-report-${id.toString().slice(0, 8)}.pdf`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (err: unknown) {
      setActionError(err instanceof Error ? err.message : "PDF download failed.");
    }
  };

  const toggleCompareId = (scanId: string) => {
    setDiffResult(null);
    setSelectedIds((prev) => {
      if (prev.includes(scanId)) {
        return prev.filter((id) => id !== scanId);
      }
      if (prev.length >= 2) {
        return [prev[1], scanId];
      }
      return [...prev, scanId];
    });
  };

  const runComparison = async () => {
    if (selectedIds.length !== 2) return;
    const first = scans.find((s) => s.id === selectedIds[0]);
    const second = scans.find((s) => s.id === selectedIds[1]);
    if (!first || !second) return;

    const [baseScan, headScan] =
      new Date(first.created_at).getTime() <= new Date(second.created_at).getTime()
        ? [first, second]
        : [second, first];

    setComparing(true);
    setActionError(null);
    try {
      const [baseRes, headRes] = await Promise.all([
        axios.get<DiffFinding[]>(`/api/scan/${encodeURIComponent(baseScan.id)}/findings`),
        axios.get<DiffFinding[]>(`/api/scan/${encodeURIComponent(headScan.id)}/findings`),
      ]);
      const baseList = Array.isArray(baseRes.data) ? baseRes.data : [];
      const headList = Array.isArray(headRes.data) ? headRes.data : [];

      const keyOf = (f: DiffFinding) =>
        f.fingerprint ||
        `${(f.title || "").trim().toLowerCase()}::${(f.severity || "").trim().toLowerCase()}`;
      const baseKeys = new Set(baseList.map(keyOf));
      const headKeys = new Set(headList.map(keyOf));

      setDiffResult({
        baseScan,
        headScan,
        added: headList.filter((f) => !baseKeys.has(keyOf(f))),
        resolved: baseList.filter((f) => !headKeys.has(keyOf(f))),
        unchanged: headList.filter((f) => baseKeys.has(keyOf(f))),
      });
    } catch {
      setActionError("Failed to compare selected scans.");
    } finally {
      setComparing(false);
    }
  };

  const filteredScans = scans.filter((scan) => {
    const qOk =
      !targetQuery.trim() ||
      scan.target.toLowerCase().includes(targetQuery.trim().toLowerCase());
    const sOk = statusFilter === "all" || scan.status === statusFilter;
    return qOk && sOk;
  });

  return (
    <main className="min-h-screen bg-black text-emerald-50 font-sans selection:bg-emerald-500/30">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-emerald-900/10 via-black to-black z-0 pointer-events-none" />

      <div className="relative z-10 max-w-6xl mx-auto px-4 py-12">
        {/* Header */}
        <div className="flex items-center justify-between mb-12">
          <div>
            <Link
              href="/"
              className="inline-flex items-center gap-2 text-emerald-500/70 hover:text-emerald-400 transition-colors text-sm font-mono mb-4"
            >
              <ArrowLeft className="w-4 h-4" />
              Back to Scanner
            </Link>
            <h1 className="text-4xl md:text-5xl font-black tracking-tighter bg-clip-text text-transparent bg-gradient-to-br from-emerald-100 to-emerald-600">
              Scan History
            </h1>
            <p className="text-emerald-500/60 font-mono mt-2">
              All previous reconnaissance missions
            </p>
          </div>
          <div className="hidden md:flex items-center gap-3 p-3 bg-emerald-900/20 rounded-full">
            <Shield className="w-8 h-8 text-emerald-400" />
          </div>
        </div>

        {/* Content */}
        {loading && (
          <div className="flex justify-center py-20">
            <div className="w-8 h-8 border-2 border-emerald-500/30 border-t-emerald-400 rounded-full animate-spin" />
          </div>
        )}

        {error && (
          <Card role="alert" className="bg-red-950/30 border-red-900/50">
            <CardContent className="py-8 text-center text-red-400 font-mono">
              {error}
            </CardContent>
          </Card>
        )}

        {actionError && (
          <div
            role="alert"
            className="mb-6 bg-red-950/30 border border-red-900/50 rounded-xl px-4 py-3 text-red-300 font-mono text-sm flex items-center justify-between gap-3"
          >
            <span className="flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 shrink-0 text-red-400" />
              {actionError}
            </span>
            <button
              type="button"
              onClick={() => setActionError(null)}
              className="text-red-400 hover:text-red-200 transition-colors"
              aria-label="Dismiss error"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        )}

        {!loading && !error && scans.length === 0 && (
          <Card className="bg-zinc-950/80 border-emerald-900/50">
            <CardContent className="py-16 text-center">
              <Shield className="w-12 h-12 text-emerald-500/30 mx-auto mb-4" />
              <p className="text-zinc-500 font-mono">No scans yet. Go run your first pentest!</p>
              <Link
                href="/"
                className="inline-block mt-4 px-6 py-2 bg-emerald-900/30 border border-emerald-500/40 rounded-lg text-emerald-400 font-mono text-sm hover:bg-emerald-800/40 transition-colors"
              >
                Start Scanning →
              </Link>
            </CardContent>
          </Card>
        )}

        {!loading && scans.length > 0 && (
          <div className="space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-zinc-800 bg-zinc-950/70 p-3">
              <div className="flex flex-wrap items-center gap-2 flex-1 min-w-[220px]">
                <div className="relative flex-1 min-w-[180px] max-w-sm">
                  <Search className="w-3.5 h-3.5 text-zinc-500 absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={targetQuery}
                    onChange={(e) => setTargetQuery(e.target.value)}
                    placeholder="Filter by target domain..."
                    aria-label="Filter scans by target"
                    className="w-full rounded-lg border border-zinc-800 bg-black/60 pl-8 pr-3 py-1.5 text-xs font-mono text-zinc-100 placeholder:text-zinc-600 focus:border-emerald-500/50 focus:outline-none"
                  />
                </div>
                <select
                  aria-label="Filter scans by status"
                  value={statusFilter}
                  onChange={(e) => setStatusFilter(e.target.value)}
                  className="rounded-lg border border-zinc-800 bg-black/60 px-2.5 py-1.5 text-xs font-mono text-zinc-200 focus:border-emerald-500/50 focus:outline-none"
                >
                  <option value="all">All Statuses</option>
                  <option value="completed">Completed</option>
                  <option value="running">Running</option>
                  <option value="cancelled">Cancelled</option>
                  <option value="failed">Failed</option>
                </select>
              </div>
              <div className="flex items-center gap-2">
                {selectedIds.length > 0 && (
                  <button
                    type="button"
                    onClick={() => {
                      setSelectedIds([]);
                      setDiffResult(null);
                    }}
                    className="text-xs font-mono text-zinc-400 hover:text-white px-2 py-1"
                  >
                    Clear ({selectedIds.length}/2)
                  </button>
                )}
                <button
                  type="button"
                  disabled={selectedIds.length !== 2 || comparing}
                  onClick={runComparison}
                  className="inline-flex items-center gap-1.5 rounded-lg border border-emerald-500/40 bg-emerald-950/40 px-3 py-1.5 text-xs font-mono text-emerald-300 hover:bg-emerald-900/40 disabled:opacity-40"
                >
                  <GitCompare className="w-3.5 h-3.5" />
                  {comparing ? "Comparing..." : `Compare Scans (${selectedIds.length}/2)`}
                </button>
              </div>
            </div>

            {diffResult && (
              <div className="rounded-xl border border-emerald-500/30 bg-zinc-950/90 p-5 space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-zinc-800 pb-3">
                  <div>
                    <h3 className="text-sm font-bold text-emerald-300 flex items-center gap-2">
                      <GitCompare className="w-4 h-4" /> Scan Comparison Diff
                    </h3>
                    <p className="text-xs font-mono text-zinc-400 mt-0.5">
                      Baseline: {diffResult.baseScan.target} ({diffResult.baseScan.id.slice(0, 8)}) → Latest: {diffResult.headScan.target} ({diffResult.headScan.id.slice(0, 8)})
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDiffResult(null)}
                    className="text-xs font-mono text-zinc-400 hover:text-white"
                  >
                    Close Diff
                  </button>
                </div>
                <div className="grid gap-3 md:grid-cols-3 text-xs font-mono">
                  <div className="rounded-lg border border-rose-500/30 bg-rose-950/20 p-3">
                    <div className="text-rose-300 font-bold mb-1">
                      New Findings ({diffResult.added.length})
                    </div>
                    {diffResult.added.length === 0 ? (
                      <div className="text-zinc-500">None</div>
                    ) : (
                      <ul className="space-y-1 text-zinc-300">
                        {diffResult.added.map((f, idx) => (
                          <li key={idx}>• [{f.severity}] {f.title}</li>
                        ))}
                      </ul>
                    )}
                  </div>
                  <div className="rounded-lg border border-emerald-500/30 bg-emerald-950/20 p-3">
                    <div className="text-emerald-300 font-bold mb-1">
                      Resolved Findings ({diffResult.resolved.length})
                    </div>
                    {diffResult.resolved.length === 0 ? (
                      <div className="text-zinc-500">None</div>
                    ) : (
                      <ul className="space-y-1 text-zinc-300">
                        {diffResult.resolved.map((f, idx) => (
                          <li key={idx}>• [{f.severity}] {f.title}</li>
                        ))}
                      </ul>
                    )}
                  </div>
                  <div className="rounded-lg border border-zinc-800 bg-black/40 p-3">
                    <div className="text-zinc-300 font-bold mb-1">
                      Persistent Findings ({diffResult.unchanged.length})
                    </div>
                    <div className="text-zinc-400">
                      Risk Delta:{" "}
                      <span className="text-white font-bold">
                        {typeof diffResult.headScan.risk_score === "number" &&
                        typeof diffResult.baseScan.risk_score === "number"
                          ? `${diffResult.headScan.risk_score - diffResult.baseScan.risk_score >= 0 ? "+" : ""}${diffResult.headScan.risk_score - diffResult.baseScan.risk_score}`
                          : "N/A"}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {filteredScans.map((scan, i) => (
              <motion.div
                key={scan.id}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}
              >
                <Card className="bg-zinc-950/80 border-emerald-900/30 hover:border-emerald-500/40 transition-all duration-300 group">
                  <CardContent className="p-0">
                    <div className="flex items-center justify-between p-5">
                      <div className="flex items-center gap-3 flex-1 min-w-0">
                        <input
                          type="checkbox"
                          checked={selectedIds.includes(scan.id)}
                          onChange={() => toggleCompareId(scan.id)}
                          aria-label={`Select scan ${scan.target} for comparison`}
                          className="rounded border-zinc-700 bg-black/60 text-emerald-500 focus:ring-emerald-500/50"
                        />
                        <div className="flex-1 min-w-0">
                        <div className="flex items-center gap-3 mb-2">
                          <h3 className="font-mono text-lg text-emerald-50 truncate">
                            {scan.target}
                          </h3>
                          <Badge
                            className={`font-mono text-xs ${statusColors[scan.status] || statusColors.pending}`}
                          >
                            {scan.status.toUpperCase()}
                          </Badge>
                        </div>
                        <p className="text-xs text-zinc-500 font-mono">
                          {new Date(scan.created_at).toLocaleString()} • ID: {scan.id.slice(0, 8)}…
                        </p>
                      </div>
                      </div>

                      <div className="flex items-center gap-3 ml-4">
                        {scan.risk_level && (
                          <Badge className={`font-mono ${riskColors[scan.risk_level] || "bg-zinc-700"}`}>
                            {scan.risk_score ?? "?"}/100 {scan.risk_level}
                          </Badge>
                        )}
                        {scan.status === "completed" && (
                          <button
                            onClick={(e) => downloadPdf(e, scan.id)}
                            className="text-zinc-500 hover:text-emerald-400 transition-colors"
                            title="Download PDF"
                          >
                            <Download className="w-4 h-4" />
                          </button>
                        )}
                        <Link
                          href={`/history/${scan.id}`}
                          className="text-emerald-500/60 hover:text-emerald-400 transition-colors"
                          title="View Details"
                        >
                          <ExternalLink className="w-5 h-5" />
                        </Link>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </main>
  );
}
