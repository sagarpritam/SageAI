"use client";

import { useState, useEffect, useCallback } from "react";
import {
  Shield,
  Lock,
  CheckCircle2,
  AlertTriangle,
  Copy,
  Download,
  RefreshCw,
  Loader2,
} from "lucide-react";
import axios from "axios";

interface Soc2Control {
  control_id: string;
  title: string;
  status: string;
  evidence: Record<string, string | number | boolean>;
}

interface Soc2Type1Evidence {
  framework: string;
  organization_id: string;
  generated_at: string;
  audit_chain_head: string;
  overall_readiness: string;
  controls: Soc2Control[];
}

export function Soc2Type1EvidencePanel() {
  const [evidence, setEvidence] = useState<Soc2Type1Evidence | null>(null);
  const [loading, setLoading] = useState(true);
  const [copiedHead, setCopiedHead] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const fetchEvidence = useCallback(async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const { data } = await axios.get("/api/compliance/soc2-type1");
      setEvidence(data);
    } catch (err: unknown) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to load SOC 2 Type I audit evidence."
      );
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchEvidence();
  }, [fetchEvidence]);

  const handleCopyHead = async () => {
    if (!evidence?.audit_chain_head) return;
    try {
      await navigator.clipboard?.writeText(evidence.audit_chain_head);
      setCopiedHead(true);
      setTimeout(() => setCopiedHead(false), 2000);
    } catch {
      setErrorMsg("Unable to copy audit chain digest to clipboard.");
    }
  };

  const handleDownloadJson = () => {
    if (!evidence) return;
    const blob = new Blob([JSON.stringify(evidence, null, 2)], {
      type: "application/json",
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `SageAI_SOC2_TypeI_Evidence_${new Date().toISOString().slice(0, 10)}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  return (
    <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-6 space-y-5">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Shield className="w-5 h-5 text-emerald-400" />
            SOC 2 Type I Cryptographic Hash-Chain Evidence
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Live Trust Services Criteria (CC6.1–CC8.1) backed by tenant SHA-256 AuditLog chains, SCIM sync state, and SagePatch approvals.
          </p>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          <button
            type="button"
            onClick={fetchEvidence}
            disabled={loading}
            className="px-3 py-1.5 rounded-lg border border-zinc-700 hover:bg-zinc-800 text-xs text-zinc-300 flex items-center gap-1.5 disabled:opacity-50"
          >
            {loading ? (
              <Loader2 className="w-3.5 h-3.5 animate-spin" />
            ) : (
              <RefreshCw className="w-3.5 h-3.5" />
            )}
            Refresh
          </button>
          <button
            type="button"
            onClick={handleDownloadJson}
            disabled={!evidence}
            className="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center gap-1.5 disabled:opacity-50"
          >
            <Download className="w-3.5 h-3.5" />
            Export Evidence JSON
          </button>
        </div>
      </div>

      {errorMsg && (
        <div
          role="alert"
          className="text-xs font-mono text-red-300 bg-red-950/40 border border-red-800/50 rounded-lg px-3 py-2"
        >
          {errorMsg}
        </div>
      )}

      {evidence && (
        <div className="space-y-4">
          {/* Chain Head & Overall Status */}
          <div className="bg-black/50 border border-zinc-800 rounded-xl p-4 flex flex-col md:flex-row md:items-center justify-between gap-3">
            <div className="space-y-1 min-w-0">
              <div className="flex items-center gap-2">
                <Lock className="w-4 h-4 text-emerald-400" />
                <span className="text-xs font-mono text-zinc-300 font-semibold">
                  AuditLog SHA-256 Chain Head
                </span>
                <span className="px-2 py-0.5 rounded bg-emerald-950/60 border border-emerald-800/60 text-emerald-300 text-[10px] font-mono uppercase">
                  {evidence.overall_readiness}
                </span>
              </div>
              <p className="text-[11px] font-mono text-zinc-400 truncate">
                {evidence.audit_chain_head}
              </p>
            </div>
            <button
              type="button"
              onClick={handleCopyHead}
              className="shrink-0 px-3 py-1.5 rounded-lg bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-xs font-mono text-zinc-300 flex items-center gap-1.5"
            >
              {copiedHead ? (
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
              ) : (
                <Copy className="w-3.5 h-3.5" />
              )}
              {copiedHead ? "Copied Digest" : "Copy Digest"}
            </button>
          </div>

          {/* Controls Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {evidence.controls.map((ctrl) => {
              const isEffective = ctrl.status === "effective";
              return (
                <div
                  key={ctrl.control_id}
                  className="bg-zinc-950/80 border border-zinc-800 rounded-xl p-4 space-y-3"
                >
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <span className="text-xs font-mono font-bold text-emerald-400">
                        {ctrl.control_id}
                      </span>
                      <h4 className="text-sm font-semibold text-white">{ctrl.title}</h4>
                    </div>
                    <span
                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-[10px] font-mono uppercase shrink-0 ${
                        isEffective
                          ? "bg-emerald-950/60 text-emerald-300 border border-emerald-800/60"
                          : "bg-amber-950/60 text-amber-300 border border-amber-800/60"
                      }`}
                    >
                      {isEffective ? (
                        <CheckCircle2 className="w-3 h-3" />
                      ) : (
                        <AlertTriangle className="w-3 h-3" />
                      )}
                      {ctrl.status}
                    </span>
                  </div>

                  <div className="grid grid-cols-2 gap-2">
                    {Object.entries(ctrl.evidence).map(([k, v]) => (
                      <div
                        key={k}
                        className="bg-black/40 border border-zinc-800/80 rounded-lg px-2.5 py-1.5"
                      >
                        <span className="text-[10px] font-mono text-zinc-500 block truncate">
                          {k}
                        </span>
                        <span className="text-xs font-mono text-zinc-200 truncate block">
                          {String(v)}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
