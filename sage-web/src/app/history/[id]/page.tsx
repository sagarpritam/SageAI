"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import {
  ArrowLeft,
  Shield,
  Download,
  FileText,
  Bug,
  AlertTriangle,
  Info,
  Loader2,
  X,
} from "lucide-react";
import axios from "axios";
import { ShareButton } from "@/components/ShareButton";

interface Finding {
  id?: string;
  title: string;
  severity: string;
  description: string;
  status?: string;
  notes?: string | null;
  recommendation?: string;
  remediation_steps?: string | null;
  evidence?: string | null;
  source?: string | null;
  confidence?: number | null;
  advisory?: boolean;
  advisory_notice?: string | null;
  created_at?: string | null;
}

const FINDING_STATUS_OPTIONS = [
  { value: "new", label: "New" },
  { value: "confirmed", label: "Confirmed" },
  { value: "in_progress", label: "In Progress" },
  { value: "fixed", label: "Fixed" },
  { value: "accepted_risk", label: "Accepted Risk" },
  { value: "false_positive", label: "False Positive" },
  { value: "reopened", label: "Reopened" },
];

interface ReportData {
  id: string;
  target: string;
  risk_score: number;
  risk_level: string;
  findings: Finding[];
  executive_summary?: string;
}

const severityColor: Record<string, string> = {
  critical: "bg-red-600 text-white",
  high: "bg-orange-500 text-white",
  medium: "bg-yellow-500 text-black",
  low: "bg-emerald-600 text-white",
  info: "bg-blue-600 text-white",
};

const severityIcon: Record<string, typeof Bug> = {
  critical: AlertTriangle,
  high: AlertTriangle,
  medium: Info,
  low: Info,
  info: Info,
};

export default function ScanDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [report, setReport] = useState<ReportData | null>(null);
  const [persistedFindings, setPersistedFindings] = useState<Finding[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [downloadError, setDownloadError] = useState("");
  const [downloading, setDownloading] = useState<string | null>(null);
  const [updatingFindingId, setUpdatingFindingId] = useState<string | null>(null);
  const [triageError, setTriageError] = useState("");
  const [severityFilter, setSeverityFilter] = useState<string>("all");
  const [statusFilter, setStatusFilter] = useState<string>("all");
  const [noteDrafts, setNoteDrafts] = useState<Record<string, string>>({});
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [bulkStatus, setBulkStatus] = useState<string>("confirmed");
  const [bulkUpdating, setBulkUpdating] = useState(false);

  useEffect(() => {
    const loadReport = async () => {
      try {
        const [reportRes, findingsRes] = await Promise.all([
          axios.get(`/api/reports/${id}`),
          axios.get(`/api/scan/${id}/findings`).catch(() => ({ data: [] })),
        ]);
        setReport(reportRes.data);
        if (Array.isArray(findingsRes.data)) {
          setPersistedFindings(findingsRes.data);
        }
      } catch (err: unknown) {
        const status = axios.isAxiosError(err) ? err.response?.status : undefined;
        const errData = axios.isAxiosError(err)
          ? (err.response?.data as { error?: string } | undefined)
          : undefined;
        if (status === 401) {
          setError("Please sign in to view this scan report.");
        } else {
          setError(
            errData?.error ||
              "Failed to load scan report. The scan may still be running or backend service is offline."
          );
        }
      } finally {
        setLoading(false);
      }
    };
    if (id) loadReport();
  }, [id]);

  const downloadPdf = async () => {
    setDownloading("pdf");
    setDownloadError("");
    try {
      const res = await fetch(`/api/scan/${id}/pdf`);
      if (res.status === 401) {
        setDownloadError("Please sign in to export PDF reports.");
        return;
      }
      if (res.status === 402) {
        setDownloadError(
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
      a.download = `sageai-report-${id?.toString().slice(0, 8)}.pdf`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (err: unknown) {
      setDownloadError(err instanceof Error ? err.message : "PDF download failed.");
    } finally {
      setDownloading(null);
    }
  };

  const downloadHackerOne = async () => {
    setDownloading("h1");
    setDownloadError("");
    try {
      const res = await fetch(`/api/reports/${id}/hackerone`);
      if (res.status === 401) {
        setDownloadError("Please sign in to export HackerOne reports.");
        return;
      }
      if (!res.ok) {
        const errData = (await res.json().catch(() => ({}))) as { error?: string };
        throw new Error(errData.error || "HackerOne report export failed.");
      }

      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `hackerone-${id?.toString().slice(0, 8)}.md`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (err: unknown) {
      setDownloadError(
        err instanceof Error ? err.message : "HackerOne report export failed."
      );
    } finally {
      setDownloading(null);
    }
  };

  const downloadSarif = async () => {
    setDownloading("sarif");
    setDownloadError("");
    try {
      const res = await fetch(`/api/reports/${id}/sarif`);
      if (!res.ok) {
        const err = (await res.json().catch(() => null)) as { error?: string } | null;
        throw new Error(err?.error || `SARIF export failed (${res.status})`);
      }
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `sageai-${id?.toString().slice(0, 8)}.sarif.json`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (err: unknown) {
      setDownloadError(
        err instanceof Error ? err.message : "SARIF export failed."
      );
    } finally {
      setDownloading(null);
    }
  };

  const escapeCsvCell = (value: unknown): string => {
    const raw = String(value ?? "");
    const safe = /^[=+\-@\t\r]/.test(raw) ? `'${raw}` : raw;
    return `"${safe.replace(/"/g, '""')}"`;
  };

  const downloadCsv = () => {
    const header = [
      "Title",
      "Severity",
      "Status",
      "Source",
      "Confidence",
      "Evidence",
      "Remediation",
      "Notes",
      "Created At",
    ].join(",");
    const rows = filteredFindings.map((f) =>
      [
        escapeCsvCell(f.title),
        escapeCsvCell(f.severity),
        escapeCsvCell(f.status || "new"),
        escapeCsvCell(f.source || ""),
        escapeCsvCell(
          typeof f.confidence === "number" ? `${Math.round(f.confidence * 100)}%` : ""
        ),
        escapeCsvCell(f.evidence || ""),
        escapeCsvCell(f.remediation_steps || f.recommendation || ""),
        escapeCsvCell(f.notes || ""),
        escapeCsvCell(f.created_at || ""),
      ].join(",")
    );
    const csvContent = [header, ...rows].join("\n");
    const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `sageai-findings-${id?.toString().slice(0, 8)}.csv`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleTriageStatus = async (findingId: string, newStatus: string) => {
    setUpdatingFindingId(findingId);
    setTriageError("");
    try {
      await axios.patch(`/api/scan/${id}/findings/${findingId}/status`, {
        status: newStatus,
      });
      setPersistedFindings((prev) =>
        prev.map((f) => (f.id === findingId ? { ...f, status: newStatus } : f))
      );
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? err.response?.data?.error || err.response?.data?.detail || "Failed to update finding status."
        : "Failed to update finding status.";
      setTriageError(String(msg));
    } finally {
      setUpdatingFindingId(null);
    }
  };

  const handleSaveNote = async (findingId: string, currentStatus: string) => {
    setUpdatingFindingId(findingId);
    setTriageError("");
    const noteText = noteDrafts[findingId] ?? "";
    try {
      await axios.patch(`/api/scan/${id}/findings/${findingId}/status`, {
        status: currentStatus || "new",
        notes: noteText,
      });
      setPersistedFindings((prev) =>
        prev.map((f) => (f.id === findingId ? { ...f, notes: noteText } : f))
      );
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? err.response?.data?.error || err.response?.data?.detail || "Failed to save triage note."
        : "Failed to save triage note.";
      setTriageError(String(msg));
    } finally {
      setUpdatingFindingId(null);
    }
  };

  const toggleFindingSelection = (findingId: string) => {
    setSelectedIds((prev) =>
      prev.includes(findingId) ? prev.filter((item) => item !== findingId) : [...prev, findingId]
    );
  };

  const handleBulkTriage = async () => {
    if (selectedIds.length === 0 || bulkUpdating) return;
    setBulkUpdating(true);
    setTriageError("");
    try {
      await axios.patch(`/api/scan/${id}/findings/bulk-status`, {
        finding_ids: selectedIds,
        status: bulkStatus,
      });
      const updatedSet = new Set(selectedIds);
      setPersistedFindings((prev) =>
        prev.map((f) => (f.id && updatedSet.has(f.id) ? { ...f, status: bulkStatus } : f))
      );
      setSelectedIds([]);
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? err.response?.data?.error || err.response?.data?.detail || "Bulk triage update failed."
        : "Bulk triage update failed.";
      setTriageError(String(msg));
    } finally {
      setBulkUpdating(false);
    }
  };

  const displayFindings =
    persistedFindings.length > 0 ? persistedFindings : report?.findings || [];
  const triagedCount = displayFindings.filter(
    (f) => f.status && f.status !== "new"
  ).length;
  const severityCounts = displayFindings.reduce<Record<string, number>>(
    (acc, f) => {
      const sev = (f.severity || "info").toLowerCase();
      acc[sev] = (acc[sev] || 0) + 1;
      return acc;
    },
    {}
  );
  const filteredFindings = displayFindings.filter((f) => {
    const sevOk =
      severityFilter === "all" ||
      (f.severity || "").toLowerCase() === severityFilter;
    const statusOk =
      statusFilter === "all" || (f.status || "new") === statusFilter;
    return sevOk && statusOk;
  });

  const riskGradient =
    report?.risk_level === "Critical"
      ? "from-red-600 to-red-900"
      : report?.risk_level === "High"
        ? "from-orange-500 to-orange-800"
        : report?.risk_level === "Medium"
          ? "from-yellow-500 to-yellow-800"
          : "from-emerald-500 to-emerald-800";

  return (
    <main className="min-h-screen bg-black text-emerald-50 font-sans selection:bg-emerald-500/30">
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-emerald-900/10 via-black to-black z-0 pointer-events-none" />

      <div className="relative z-10 max-w-5xl mx-auto px-4 py-8">
        {/* Header */}
        <Link
          href="/history"
          className="inline-flex items-center gap-2 text-emerald-500/70 hover:text-emerald-400 transition-colors text-sm font-mono mb-6"
        >
          <ArrowLeft className="w-4 h-4" /> Back to History
        </Link>

        {loading && (
          <div className="flex justify-center py-32">
            <Loader2 className="w-8 h-8 text-emerald-400 animate-spin" />
          </div>
        )}

        {error && (
          <div role="alert" className="bg-red-950/30 border border-red-900/50 rounded-xl p-8 text-center">
            <AlertTriangle className="w-8 h-8 text-red-400 mx-auto mb-3" />
            <p className="text-red-400 font-mono">{error}</p>
          </div>
        )}

        {report && (
          <>
            {/* Hero Card */}
            <div className={`bg-gradient-to-br ${riskGradient} rounded-2xl p-8 mb-8 shadow-2xl relative overflow-hidden`}>
              <div className="absolute top-0 right-0 w-40 h-40 bg-white/5 rounded-full -translate-y-1/2 translate-x-1/2" />
              <div className="relative z-10">
                <div className="flex items-center gap-3 mb-4">
                  <Shield className="w-8 h-8 text-white/80" />
                  <h1 className="text-3xl font-black tracking-tight text-white">
                    {report.target}
                  </h1>
                </div>
                <div className="flex items-center gap-6 mt-4">
                  <div>
                    <p className="text-white/60 text-xs font-mono uppercase tracking-wider">Risk Score</p>
                    <p className="text-5xl font-black text-white">{report.risk_score}<span className="text-2xl text-white/60">/100</span></p>
                  </div>
                  <div>
                    <p className="text-white/60 text-xs font-mono uppercase tracking-wider">Level</p>
                    <p className="text-2xl font-black text-white">{report.risk_level}</p>
                  </div>
                  <div>
                    <p className="text-white/60 text-xs font-mono uppercase tracking-wider">Findings</p>
                    <p className="text-2xl font-black text-white">{report.findings?.length ?? 0}</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Action Bar */}
            <div className="flex flex-wrap gap-3 mb-8">
              <button
                onClick={downloadPdf}
                disabled={downloading === "pdf"}
                className="flex items-center gap-2 px-5 py-2.5 bg-emerald-600 hover:bg-emerald-500 disabled:bg-zinc-700 text-white font-bold rounded-lg transition-colors text-sm"
              >
                {downloading === "pdf" ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
                Download PDF Report
              </button>
              <button
                onClick={downloadHackerOne}
                disabled={downloading === "h1"}
                className="flex items-center gap-2 px-5 py-2.5 bg-zinc-800 hover:bg-zinc-700 disabled:bg-zinc-800/50 text-white font-bold rounded-lg transition-colors text-sm border border-zinc-700"
              >
                {downloading === "h1" ? <Loader2 className="w-4 h-4 animate-spin" /> : <FileText className="w-4 h-4" />}
                HackerOne Report
              </button>
              <button
                onClick={downloadSarif}
                disabled={downloading === "sarif"}
                className="flex items-center gap-2 px-5 py-2.5 bg-zinc-800 hover:bg-zinc-700 disabled:bg-zinc-800/50 text-white font-bold rounded-lg transition-colors text-sm border border-zinc-700"
              >
                {downloading === "sarif" ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
                SARIF 2.1.0
              </button>
              <button
                type="button"
                onClick={downloadCsv}
                disabled={filteredFindings.length === 0}
                className="flex items-center gap-2 px-5 py-2.5 bg-zinc-800 hover:bg-zinc-700 disabled:bg-zinc-800/50 text-white font-bold rounded-lg transition-colors text-sm border border-zinc-700"
              >
                <Download className="w-4 h-4" />
                Export CSV
              </button>
              <ShareButton scanId={id} />
            </div>

            {downloadError && (
              <div
                role="alert"
                className="mb-6 bg-red-950/30 border border-red-900/50 rounded-xl px-4 py-3 text-red-300 font-mono text-sm flex items-center justify-between gap-3"
              >
                <span className="flex items-center gap-2">
                  <AlertTriangle className="w-4 h-4 shrink-0 text-red-400" />
                  {downloadError}
                </span>
                <button
                  type="button"
                  onClick={() => setDownloadError("")}
                  className="text-red-400 hover:text-red-200 transition-colors"
                  aria-label="Dismiss export error"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            )}

            {report.executive_summary && (
              <div className="mb-8 rounded-xl border border-amber-500/30 bg-zinc-900/70 p-5 space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <h2 className="text-sm font-bold text-amber-300 uppercase tracking-wider font-mono">
                    Advisory Executive Summary
                  </h2>
                  <span className="rounded border border-amber-500/30 bg-amber-950/40 px-2 py-0.5 text-[10px] font-mono text-amber-300">
                    Advisory AI
                  </span>
                </div>
                <p className="text-sm text-zinc-300 leading-relaxed whitespace-pre-line">
                  {report.executive_summary}
                </p>
              </div>
            )}

            {displayFindings.length > 0 && (
              <div className="mb-6 rounded-xl border border-zinc-800 bg-zinc-950/70 p-4 flex flex-wrap items-center justify-between gap-4">
                <div className="flex flex-wrap items-center gap-2">
                  {(["critical", "high", "medium", "low", "info"] as const).map((sev) => {
                    const count = severityCounts[sev] || 0;
                    if (count === 0) return null;
                    const active = severityFilter === sev;
                    return (
                      <button
                        key={sev}
                        type="button"
                        onClick={() => setSeverityFilter(active ? "all" : sev)}
                        className={`inline-flex items-center gap-1.5 rounded-md px-2.5 py-1 text-xs font-mono transition ${
                          active
                            ? "ring-2 ring-emerald-400 " + (severityColor[sev] || "bg-zinc-700 text-white")
                            : (severityColor[sev] || "bg-zinc-800 text-zinc-300") + " opacity-85 hover:opacity-100"
                        }`}
                      >
                        <span className="uppercase font-bold">{sev}</span>
                        <span>{count}</span>
                      </button>
                    );
                  })}
                </div>
                <div className="flex items-center gap-3 text-xs font-mono text-zinc-400">
                  <span>
                    Triaged:{" "}
                    <span className="text-emerald-400 font-bold">
                      {triagedCount}/{displayFindings.length}
                    </span>
                  </span>
                  <div className="w-24 h-1.5 rounded-full bg-zinc-800 overflow-hidden">
                    <div
                      className="h-full bg-emerald-500 transition-all"
                      style={{
                        width: `${Math.round((triagedCount / displayFindings.length) * 100)}%`,
                      }}
                    />
                  </div>
                </div>
              </div>
            )}

            {/* Findings */}
            <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
              <h2 className="text-xl font-black text-white flex items-center gap-2">
                <Bug className="w-5 h-5 text-emerald-400" /> Vulnerability Findings ({filteredFindings.length}/{displayFindings.length})
              </h2>
              <div className="flex flex-wrap items-center gap-2">
                <select
                  aria-label="Filter findings by severity"
                  value={severityFilter}
                  onChange={(e) => setSeverityFilter(e.target.value)}
                  className="bg-zinc-900 border border-zinc-800 rounded-lg px-2.5 py-1.5 text-xs font-mono text-zinc-200 focus:outline-none focus:border-emerald-500"
                >
                  <option value="all">All Severities</option>
                  <option value="critical">Critical</option>
                  <option value="high">High</option>
                  <option value="medium">Medium</option>
                  <option value="low">Low</option>
                  <option value="info">Info</option>
                </select>
                <select
                  aria-label="Filter findings by status"
                  value={statusFilter}
                  onChange={(e) => setStatusFilter(e.target.value)}
                  className="bg-zinc-900 border border-zinc-800 rounded-lg px-2.5 py-1.5 text-xs font-mono text-zinc-200 focus:outline-none focus:border-emerald-500"
                >
                  <option value="all">All Statuses</option>
                  {FINDING_STATUS_OPTIONS.map((opt) => (
                    <option key={opt.value} value={opt.value}>
                      {opt.label}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            {selectedIds.length > 0 && (
              <div className="mb-4 rounded-xl border border-emerald-500/30 bg-emerald-950/20 px-4 py-3 flex flex-wrap items-center justify-between gap-3 text-xs font-mono">
                <span className="text-emerald-300 font-bold">
                  {selectedIds.length} finding(s) selected
                </span>
                <div className="flex flex-wrap items-center gap-2">
                  <select
                    aria-label="Bulk triage status"
                    value={bulkStatus}
                    onChange={(e) => setBulkStatus(e.target.value)}
                    className="bg-black/60 border border-zinc-700 rounded-lg px-2.5 py-1 text-xs font-mono text-white"
                  >
                    {FINDING_STATUS_OPTIONS.map((opt) => (
                      <option key={opt.value} value={opt.value}>
                        {opt.label}
                      </option>
                    ))}
                  </select>
                  <button
                    type="button"
                    disabled={bulkUpdating}
                    onClick={handleBulkTriage}
                    className="rounded-lg bg-emerald-600 hover:bg-emerald-500 px-3 py-1.5 font-bold text-white disabled:opacity-50"
                  >
                    {bulkUpdating ? "Updating..." : "Apply Bulk Triage"}
                  </button>
                  <button
                    type="button"
                    onClick={() => setSelectedIds([])}
                    className="rounded-lg border border-zinc-700 px-2.5 py-1.5 text-zinc-400 hover:text-white"
                  >
                    Clear
                  </button>
                </div>
              </div>
            )}

            {triageError && (
              <div
                role="alert"
                className="mb-4 bg-red-950/30 border border-red-900/50 rounded-xl px-4 py-3 text-red-300 font-mono text-xs flex items-center gap-2"
              >
                <AlertTriangle className="w-4 h-4 shrink-0 text-red-400" />
                <span>{triageError}</span>
              </div>
            )}

            {filteredFindings.length === 0 ? (
              <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-8 text-center">
                <Shield className="w-10 h-10 text-emerald-400/40 mx-auto mb-3" />
                <p className="text-zinc-500 font-mono">
                  {displayFindings.length === 0
                    ? "No vulnerabilities found. Target appears secure."
                    : "No findings match the current severity/status filter."}
                </p>
              </div>
            ) : (
              <div className="space-y-4">
                {filteredFindings.map((f, i) => {
                  const sev = f.severity?.toLowerCase() || "info";
                  const Icon = severityIcon[sev] || Info;
                  const remediation = f.remediation_steps || f.recommendation;
                  return (
                    <div key={f.id || i} className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-5 hover:border-emerald-900/40 transition-colors">
                      <div className="flex flex-wrap items-center gap-3 mb-3">
                        {f.id && (
                          <input
                            type="checkbox"
                            aria-label={`Select ${f.title}`}
                            checked={selectedIds.includes(f.id)}
                            onChange={() => toggleFindingSelection(f.id!)}
                            className="h-4 w-4 rounded border-zinc-700 bg-black text-emerald-500"
                          />
                        )}
                        <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-bold uppercase ${severityColor[sev] || "bg-zinc-700 text-white"}`}>
                          <Icon className="w-3 h-3" /> {f.severity}
                        </span>
                        <h3 className="font-bold text-white text-sm flex-1">{f.title}</h3>
                        {f.source && (
                          <span className="rounded bg-zinc-800 px-2 py-0.5 text-[10px] font-mono text-zinc-300">
                            {f.source}
                          </span>
                        )}
                        {typeof f.confidence === "number" && (
                          <span className="rounded bg-zinc-800 px-2 py-0.5 text-[10px] font-mono text-emerald-400">
                            {Math.round(f.confidence * 100)}%
                          </span>
                        )}
                        {f.advisory && (
                          <span className="rounded border border-amber-500/40 bg-amber-950/40 px-2 py-0.5 text-[10px] font-mono text-amber-300">
                            Advisory AI
                          </span>
                        )}
                        {f.created_at && (
                          <span className="text-[11px] font-mono text-zinc-500">
                            {new Date(f.created_at).toLocaleString()}
                          </span>
                        )}
                        {f.id && (
                          <select
                            aria-label={`Triage status for ${f.title}`}
                            value={f.status || "new"}
                            disabled={updatingFindingId === f.id}
                            onChange={(e) => handleTriageStatus(f.id!, e.target.value)}
                            className="bg-black/60 border border-zinc-700 rounded-lg px-2.5 py-1 text-xs font-mono text-white focus:outline-none focus:border-emerald-500 disabled:opacity-50"
                          >
                            {FINDING_STATUS_OPTIONS.map((opt) => (
                              <option key={opt.value} value={opt.value}>
                                {opt.label}
                              </option>
                            ))}
                          </select>
                        )}
                      </div>
                      <p className="text-sm text-zinc-400 leading-relaxed mb-3">{f.description}</p>
                      {f.evidence && (
                        <div className="bg-black/50 border border-zinc-800 rounded-lg p-3 mb-3">
                          <p className="text-xs text-zinc-500 font-mono uppercase mb-1">Evidence</p>
                          <code className="text-xs text-amber-400 font-mono whitespace-pre-wrap break-all">{f.evidence}</code>
                        </div>
                      )}
                      {remediation && (
                        <div className="bg-emerald-950/30 border border-emerald-900/30 rounded-lg p-3">
                          <p className="text-xs text-emerald-500 font-mono uppercase mb-1">Recommendation</p>
                          <p className="text-sm text-emerald-300/80">{remediation}</p>
                        </div>
                      )}
                      {f.id && (
                        <div className="mt-3 flex flex-wrap items-center gap-2">
                          <input
                            type="text"
                            aria-label={`Analyst triage note for ${f.title}`}
                            value={noteDrafts[f.id] ?? f.notes ?? ""}
                            onChange={(e) =>
                              setNoteDrafts((prev) => ({
                                ...prev,
                                [f.id!]: e.target.value,
                              }))
                            }
                            placeholder="Add analyst triage note (e.g., ticket ID or verification context)..."
                            className="flex-1 min-w-[220px] bg-black/50 border border-zinc-800 rounded-lg px-3 py-1.5 text-xs font-mono text-zinc-200 placeholder:text-zinc-600 focus:outline-none focus:border-emerald-500"
                          />
                          <button
                            type="button"
                            disabled={updatingFindingId === f.id}
                            onClick={() => handleSaveNote(f.id!, f.status || "new")}
                            className="rounded-lg border border-zinc-700 bg-zinc-800 hover:bg-zinc-700 px-3 py-1.5 text-xs font-mono text-zinc-200 disabled:opacity-50"
                          >
                            Save Note
                          </button>
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            )}
          </>
        )}
      </div>
    </main>
  );
}
