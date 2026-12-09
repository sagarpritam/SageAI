"use client";

import { useState, useEffect } from "react";
import {
  Database,
  Download,
  Loader2,
  FileJson,
  FileSpreadsheet,
  FileText,
  AlertTriangle,
  Trash2,
  ShieldCheck,
} from "lucide-react";

interface RetentionPolicyInfo {
  scans_retention_days?: number;
  expired_invites_retention_days?: number;
  audit_logs_retention_days?: number;
}

interface PurgeResult {
  status: string;
  retention_days: number;
  scans_affected: number;
  invites_affected: number;
}

const exportTypes = [
  { id: "scans", label: "Scan Results", desc: "All completed scans with findings", icon: FileText },
  { id: "findings", label: "Vulnerability Findings", desc: "All unique vulnerabilities discovered", icon: FileJson },
  { id: "audit", label: "Audit Logs", desc: "Organization activity history", icon: FileSpreadsheet },
];

const formats = [
  { id: "json", label: "JSON" },
  { id: "csv", label: "CSV" },
  { id: "pdf", label: "PDF" },
];

export function DataExport() {
  const [selectedType, setSelectedType] = useState("scans");
  const [selectedFormat, setSelectedFormat] = useState("json");
  const [exporting, setExporting] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [policy, setPolicy] = useState<RetentionPolicyInfo | null>(null);
  const [retentionDays, setRetentionDays] = useState(90);
  const [purging, setPurging] = useState(false);
  const [confirmPurge, setConfirmPurge] = useState(false);
  const [purgeResult, setPurgeResult] = useState<PurgeResult | null>(null);
  const [purgeError, setPurgeError] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/gdpr/retention")
      .then((r) => (r.ok ? r.json() : null))
      .then((data: RetentionPolicyInfo | null) => {
        if (data) setPolicy(data);
      })
      .catch(() => null);
  }, []);

  const handleExport = async () => {
    setExporting(true);
    setErrorMsg(null);
    try {
      const res = await fetch("/api/export", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: selectedType, format: selectedFormat }),
      });
      if (!res.ok) {
        const errData = (await res.json().catch(() => ({}))) as { error?: string; detail?: string };
        throw new Error(errData.error || errData.detail || "Export failed. Please try again.");
      }
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `sageai-${selectedType}.${selectedFormat}`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (err: unknown) {
      setErrorMsg(err instanceof Error ? err.message : "Export failed. Please try again.");
    } finally {
      setExporting(false);
    }
  };

  const runRetentionPurge = async (dryRun: boolean) => {
    setPurging(true);
    setPurgeError(null);
    try {
      const res = await fetch("/api/gdpr/retention/purge", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ retention_days: retentionDays, dry_run: dryRun }),
      });
      const data = (await res.json().catch(() => ({}))) as PurgeResult & {
        error?: string;
        detail?: string;
      };
      if (!res.ok) {
        throw new Error(data.error || data.detail || "Retention operation failed.");
      }
      setPurgeResult(data);
      if (!dryRun) setConfirmPurge(false);
    } catch (err: unknown) {
      setPurgeError(err instanceof Error ? err.message : "Retention operation failed.");
    } finally {
      setPurging(false);
    }
  };

  return (
    <div className="space-y-8">
      <div className="space-y-6">
        <div className="flex items-center gap-2 mb-2">
          <Database className="w-5 h-5 text-emerald-400" />
          <h3 className="text-sm font-bold text-white">Data Export</h3>
        </div>

        {errorMsg && (
          <div
            role="alert"
            className="bg-red-950/40 border border-red-700/50 rounded-lg px-4 py-3 text-xs font-mono text-red-300 flex items-center gap-2"
          >
            <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{errorMsg}</span>
          </div>
        )}

        {/* Export Type */}
        <div className="space-y-2">
          {exportTypes.map((et) => (
            <button
              key={et.id}
              onClick={() => setSelectedType(et.id)}
              className={`w-full flex items-center gap-4 p-4 rounded-xl border transition-all text-left ${
                selectedType === et.id
                  ? "bg-emerald-900/30 border-emerald-500/50"
                  : "bg-zinc-900/60 border-zinc-800 hover:border-zinc-700"
              }`}
            >
              <et.icon
                className={`w-5 h-5 shrink-0 ${
                  selectedType === et.id ? "text-emerald-400" : "text-zinc-500"
                }`}
              />
              <div>
                <p className="text-sm font-bold text-white">{et.label}</p>
                <p className="text-xs text-zinc-500">{et.desc}</p>
              </div>
            </button>
          ))}
        </div>

        {/* Format */}
        <div>
          <p className="text-xs text-zinc-500 font-mono uppercase tracking-wider mb-2">Format</p>
          <div className="flex gap-2">
            {formats.map((f) => (
              <button
                key={f.id}
                onClick={() => setSelectedFormat(f.id)}
                className={`px-5 py-2 rounded-lg text-xs font-bold uppercase transition-all ${
                  selectedFormat === f.id
                    ? "bg-emerald-900/40 text-emerald-400 border border-emerald-500/50"
                    : "bg-zinc-800/50 text-zinc-400 border border-zinc-800 hover:border-zinc-700"
                }`}
              >
                {f.label}
              </button>
            ))}
          </div>
        </div>

        {/* Export Button */}
        <button
          onClick={handleExport}
          disabled={exporting}
          className="flex items-center gap-2 px-5 py-2.5 bg-emerald-600 hover:bg-emerald-500 disabled:bg-zinc-700 text-white font-bold rounded-lg transition-colors text-sm w-full justify-center"
        >
          {exporting ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
          {exporting ? "Exporting..." : "Export Data"}
        </button>
      </div>

      {/* Data Retention & Cleanup */}
      <div className="pt-6 border-t border-zinc-800 space-y-4">
        <div className="flex items-center gap-2">
          <ShieldCheck className="w-5 h-5 text-emerald-400" />
          <div>
            <h3 className="text-sm font-bold text-white">Data Retention & Cleanup</h3>
            <p className="text-xs text-zinc-500">
              Default policy: {policy?.scans_retention_days ?? 90}d scans ·{" "}
              {policy?.expired_invites_retention_days ?? 30}d expired invites ·{" "}
              {policy?.audit_logs_retention_days ?? 365}d audit logs (preserved)
            </p>
          </div>
        </div>

        {purgeError && (
          <div
            role="alert"
            className="bg-red-950/40 border border-red-700/50 rounded-lg px-4 py-3 text-xs font-mono text-red-300 flex items-center gap-2"
          >
            <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{purgeError}</span>
          </div>
        )}

        {purgeResult && (
          <div
            role="status"
            className="bg-emerald-950/30 border border-emerald-700/40 rounded-lg px-4 py-3 text-xs font-mono text-emerald-300"
          >
            {purgeResult.status === "dry_run"
              ? `Preview (older than ${purgeResult.retention_days} days): ${purgeResult.scans_affected} scan(s) and ${purgeResult.invites_affected} expired invite(s) eligible.`
              : `Purged ${purgeResult.scans_affected} scan(s) and ${purgeResult.invites_affected} expired invite(s) older than ${purgeResult.retention_days} days.`}
          </div>
        )}

        <div className="flex flex-wrap items-center gap-3">
          <select
            aria-label="Retention window in days"
            value={retentionDays}
            onChange={(e) => {
              setRetentionDays(Number(e.target.value));
              setConfirmPurge(false);
            }}
            className="bg-black/60 border border-zinc-700 rounded-lg px-3 py-2 text-xs text-white font-mono focus:outline-none focus:border-emerald-500"
          >
            <option value={30}>Older than 30 days</option>
            <option value={90}>Older than 90 days</option>
            <option value={180}>Older than 180 days</option>
            <option value={365}>Older than 365 days</option>
          </select>

          <button
            type="button"
            onClick={() => void runRetentionPurge(true)}
            disabled={purging}
            className="px-4 py-2 bg-zinc-800 hover:bg-zinc-700 disabled:opacity-50 border border-zinc-700 rounded-lg text-xs font-bold text-white"
          >
            {purging ? "Checking..." : "Preview Eligible"}
          </button>

          {!confirmPurge ? (
            <button
              type="button"
              onClick={() => setConfirmPurge(true)}
              disabled={purging}
              className="px-4 py-2 bg-red-950/50 hover:bg-red-900/60 border border-red-800/50 rounded-lg text-xs font-bold text-red-300 flex items-center gap-1.5"
            >
              <Trash2 className="w-3.5 h-3.5" /> Purge Expired
            </button>
          ) : (
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => void runRetentionPurge(false)}
                disabled={purging}
                className="px-3.5 py-2 bg-red-600 hover:bg-red-500 disabled:opacity-50 rounded-lg text-xs font-bold text-white"
              >
                {purging ? "Purging..." : "Confirm Purge"}
              </button>
              <button
                type="button"
                onClick={() => setConfirmPurge(false)}
                disabled={purging}
                className="px-3 py-2 bg-zinc-800 hover:bg-zinc-700 rounded-lg text-xs text-zinc-300"
              >
                Cancel
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
