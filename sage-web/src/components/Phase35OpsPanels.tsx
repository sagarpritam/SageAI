"use client";

import { useState, useEffect, useCallback } from "react";
import {
  RefreshCw,
  DollarSign,
  RotateCcw,
  TrendingUp,
  Download,
  Loader2,
  ShieldAlert,
  CheckCircle2,
  XCircle,
  Sparkles,
} from "lucide-react";
import axios from "axios";

interface FinOpsMetrics {
  organization_id: string;
  plan: string;
  llm_quota: {
    prompt_tokens: number;
    completion_tokens: number;
    request_count: number;
    total_cost_usd: number;
    monthly_budget_usd: number;
    remaining_budget_usd: number;
    quota_exceeded: boolean;
  };
  scan_quota: {
    scans_this_month: number;
    max_scans_per_month: number;
    remaining_scans: number;
  };
}

interface DlqJob {
  id: string;
  queue_name: string;
  job_type: string;
  error_message: string;
  attempts: number;
  status: string;
  created_at?: string | null;
}

interface FlywheelResponse {
  organization_id: string;
  tenant: {
    exploit_telemetry: {
      total_evaluated: number;
      poc_verified: number;
      false_positives: number;
      false_positive_rate: number;
      precision: number;
    };
    patch_telemetry: {
      total_feedback: number;
      ci_passed: number;
      merged_without_edits: number;
      rejected: number;
      clean_merge_rate: number;
    };
  };
  provider_leaderboard: Array<{
    provider: string;
    precision: number;
    false_positive_rate: number;
    clean_merge_rate: number;
    routing_score: number;
    samples: number;
  }>;
}

interface OtelPayload {
  resourceSpans?: Array<{
    scopeSpans?: Array<{
      spans?: Array<Record<string, unknown>>;
    }>;
  }>;
}

export function Phase35OpsPanels() {
  const [loading, setLoading] = useState(true);
  const [finops, setFinops] = useState<FinOpsMetrics | null>(null);
  const [flywheel, setFlywheel] = useState<FlywheelResponse | null>(null);
  const [dlqJobs, setDlqJobs] = useState<DlqJob[]>([]);
  const [dlqFilter, setDlqFilter] = useState<"" | "pending" | "replayed">("");
  const [dlqForbidden, setDlqForbidden] = useState(false);
  const [dlqError, setDlqError] = useState<string | null>(null);
  const [finopsError, setFinopsError] = useState<string | null>(null);
  const [replayingId, setReplayingId] = useState<string | null>(null);
  const [otelPayload, setOtelPayload] = useState<OtelPayload | null>(null);
  const [opsMessage, setOpsMessage] = useState<{
    text: string;
    isError: boolean;
  } | null>(null);

  const loadDlq = useCallback(async (statusFilter: "" | "pending" | "replayed") => {
    setDlqError(null);
    try {
      const qs = statusFilter ? `?status=${encodeURIComponent(statusFilter)}` : "";
      const res = await axios.get(`/api/ops/dlq${qs}`);
      setDlqJobs(Array.isArray(res.data?.jobs) ? res.data.jobs : []);
      setDlqForbidden(false);
    } catch (err: unknown) {
      if (axios.isAxiosError(err) && err.response?.status === 403) {
        setDlqForbidden(true);
        setDlqJobs([]);
      } else {
        setDlqJobs([]);
        const msg = axios.isAxiosError(err)
          ? err.response?.data?.detail ||
            err.response?.data?.error ||
            err.message ||
            "Failed to load dead-letter queue jobs."
          : "Failed to load dead-letter queue jobs.";
        setDlqError(msg);
      }
    }
  }, []);

  const loadAll = useCallback(async () => {
    setLoading(true);
    setOpsMessage(null);
    setFinopsError(null);
    await Promise.all([
      axios
        .get("/api/metrics/finops")
        .then((res) => setFinops(res.data))
        .catch((err: unknown) => {
          setFinops(null);
          const msg = axios.isAxiosError(err)
            ? err.response?.data?.detail ||
              err.response?.data?.error ||
              err.message ||
              "FinOps quota data unavailable."
            : "FinOps quota data unavailable.";
          setFinopsError(msg);
        }),
      axios
        .get("/api/growth/flywheel")
        .then((res) => setFlywheel(res.data))
        .catch(() => setFlywheel(null)),
      axios
        .get("/api/telemetry/otel?limit=25")
        .then((res) => setOtelPayload(res.data))
        .catch(() => setOtelPayload(null)),
      loadDlq(dlqFilter),
    ]);
    setLoading(false);
  }, [dlqFilter, loadDlq]);

  useEffect(() => {
    loadAll();
  }, [loadAll]);

  const handleReplayDlq = async (jobId: string) => {
    setReplayingId(jobId);
    setOpsMessage(null);
    try {
      await axios.post(`/api/ops/dlq/${encodeURIComponent(jobId)}/replay`);
      setOpsMessage({
        text: `Replayed DLQ job ${jobId} cleanly.`,
        isError: false,
      });
      await loadDlq(dlqFilter);
    } catch (err: unknown) {
      if (axios.isAxiosError(err)) {
        setOpsMessage({
          text:
            err.response?.data?.detail ||
            err.response?.data?.error ||
            "DLQ replay failed.",
          isError: true,
        });
      } else {
        setOpsMessage({ text: "DLQ replay failed.", isError: true });
      }
    } finally {
      setReplayingId(null);
    }
  };

  const handleDownloadOtel = () => {
    if (!otelPayload) return;
    const blob = new Blob([JSON.stringify(otelPayload, null, 2)], {
      type: "application/json",
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `sageai-otlp-traces-${new Date().toISOString().slice(0, 10)}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  const otelSpanCount =
    otelPayload?.resourceSpans?.reduce(
      (sum, rs) =>
        sum +
        (rs.scopeSpans?.reduce((inner, ss) => inner + (ss.spans?.length || 0), 0) || 0),
      0
    ) || 0;

  const llmSpentPct =
    finops && finops.llm_quota.monthly_budget_usd > 0
      ? Math.min(
          Math.round((finops.llm_quota.total_cost_usd / finops.llm_quota.monthly_budget_usd) * 100),
          100
        )
      : 0;

  return (
    <div className="space-y-6">
      {/* FinOps Quotas & OTLP Export Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-5 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-bold text-white flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-emerald-400" />
              Tenant FinOps LLM &amp; Scan Quotas
            </h3>
            <div className="flex items-center gap-2">
              {finops && (
                <span className="px-2 py-0.5 rounded bg-emerald-950/60 border border-emerald-800/60 text-emerald-300 text-[11px] font-mono uppercase">
                  Plan: {finops.plan}
                </span>
              )}
              <button
                type="button"
                onClick={loadAll}
                disabled={loading}
                className="p-1.5 rounded-lg border border-zinc-700 hover:bg-zinc-800 text-zinc-300 disabled:opacity-50"
                title="Refresh FinOps, DLQ, and Flywheel telemetry"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${loading ? "animate-spin" : ""}`} />
              </button>
            </div>
          </div>

          {finops ? (
            <div className="space-y-3">
              <div className="grid grid-cols-3 gap-3 text-xs">
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-3">
                  <span className="text-zinc-500 font-mono block">Monthly AI Spend</span>
                  <span className="text-base font-bold text-white font-mono">
                    ${finops.llm_quota.total_cost_usd.toFixed(4)}
                  </span>
                  <span className="text-[10px] text-zinc-500 block font-mono">
                    of ${finops.llm_quota.monthly_budget_usd.toFixed(2)} budget
                  </span>
                </div>
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-3">
                  <span className="text-zinc-500 font-mono block">Tokens Processed</span>
                  <span className="text-base font-bold text-zinc-200 font-mono">
                    {(
                      finops.llm_quota.prompt_tokens + finops.llm_quota.completion_tokens
                    ).toLocaleString()}
                  </span>
                  <span className="text-[10px] text-zinc-500 block font-mono">
                    {finops.llm_quota.request_count} LLM calls
                  </span>
                </div>
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-3">
                  <span className="text-zinc-500 font-mono block">Scans This Month</span>
                  <span className="text-base font-bold text-emerald-400 font-mono">
                    {finops.scan_quota.scans_this_month}
                    {finops.scan_quota.max_scans_per_month === -1
                      ? " / ∞"
                      : ` / ${finops.scan_quota.max_scans_per_month}`}
                  </span>
                  <span className="text-[10px] text-zinc-500 block font-mono">
                    {finops.scan_quota.remaining_scans === -1
                      ? "Unlimited quota"
                      : `${finops.scan_quota.remaining_scans} remaining`}
                  </span>
                </div>
              </div>

              <div>
                <div className="flex justify-between text-[11px] font-mono text-zinc-400 mb-1">
                  <span>Monthly LLM Budget Utilization</span>
                  <span>{llmSpentPct}%</span>
                </div>
                <div className="w-full h-2 bg-zinc-950 rounded-full overflow-hidden border border-zinc-800">
                  <div
                    className={`h-full transition-all ${
                      finops.llm_quota.quota_exceeded
                        ? "bg-red-500"
                        : llmSpentPct > 80
                        ? "bg-amber-500"
                        : "bg-emerald-500"
                    }`}
                    style={{ width: `${llmSpentPct}%` }}
                  />
                </div>
              </div>
            </div>
          ) : (
            <p className="text-xs font-mono text-zinc-500">
              {loading
                ? "Loading FinOps usage..."
                : finopsError || "FinOps quota data unavailable."}
            </p>
          )}
        </div>

        {/* Closed-Loop Telemetry Flywheel */}
        <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-5 space-y-4">
          <div className="flex items-center justify-between flex-wrap gap-2">
            <h3 className="text-sm font-bold text-white flex items-center gap-2">
              <TrendingUp className="w-4 h-4 text-emerald-400" />
              Closed-Loop Telemetry Flywheel &amp; OTLP
            </h3>
            <div className="flex items-center gap-2">
              <span className="text-[11px] font-mono text-zinc-400 bg-black/40 border border-zinc-800 px-2 py-1 rounded">
                {otelSpanCount} OTLP Spans
              </span>
              <button
                type="button"
                onClick={handleDownloadOtel}
                disabled={!otelPayload}
                className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-zinc-800 hover:bg-zinc-700 border border-zinc-700 text-xs text-zinc-200 font-medium disabled:opacity-50"
              >
                <Download className="w-3.5 h-3.5 text-emerald-400" /> Export OTLP JSON
              </button>
            </div>
          </div>

          {flywheel ? (
            <div className="space-y-3">
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-2.5">
                  <span className="text-zinc-500 font-mono block text-[10px]">Exploit Precision</span>
                  <span className="text-sm font-bold text-emerald-400 font-mono">
                    {Math.round(flywheel.tenant.exploit_telemetry.precision * 100)}%
                  </span>
                </div>
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-2.5">
                  <span className="text-zinc-500 font-mono block text-[10px]">FP Rate</span>
                  <span className="text-sm font-bold text-amber-300 font-mono">
                    {Math.round(flywheel.tenant.exploit_telemetry.false_positive_rate * 100)}%
                  </span>
                </div>
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-2.5">
                  <span className="text-zinc-500 font-mono block text-[10px]">Clean Merge Rate</span>
                  <span className="text-sm font-bold text-emerald-300 font-mono">
                    {Math.round(flywheel.tenant.patch_telemetry.clean_merge_rate * 100)}%
                  </span>
                </div>
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-2.5">
                  <span className="text-zinc-500 font-mono block text-[10px]">Patch Feedback</span>
                  <span className="text-sm font-bold text-white font-mono">
                    {flywheel.tenant.patch_telemetry.total_feedback}
                  </span>
                </div>
              </div>

              {flywheel.provider_leaderboard.length > 0 && (
                <div className="bg-black/40 border border-zinc-800 rounded-lg p-2.5">
                  <span className="text-[10px] font-mono text-zinc-400 uppercase flex items-center gap-1 mb-1.5">
                    <Sparkles className="w-3 h-3 text-emerald-400" /> AI Provider Routing Leaderboard
                  </span>
                  <div className="space-y-1">
                    {flywheel.provider_leaderboard.slice(0, 4).map((row) => (
                      <div
                        key={row.provider}
                        className="flex items-center justify-between text-xs font-mono text-zinc-300"
                      >
                        <span className="font-semibold text-white">{row.provider}</span>
                        <span className="text-zinc-400">
                          Precision {Math.round(row.precision * 100)}% · Merge{" "}
                          {Math.round(row.clean_merge_rate * 100)}% · Score{" "}
                          <span className="text-emerald-400">{row.routing_score.toFixed(2)}</span> (
                          {row.samples})
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ) : (
            <p className="text-xs font-mono text-zinc-500">
              {loading ? "Loading flywheel telemetry..." : "Flywheel metrics unavailable."}
            </p>
          )}
        </div>
      </div>

      {/* Dead-Letter Queue Inspection & Replay */}
      <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-5 space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div>
            <h3 className="text-sm font-bold text-white flex items-center gap-2">
              <RotateCcw className="w-4 h-4 text-amber-400" />
              Dead-Letter Queue (DLQ) &amp; Job Replay
            </h3>
            <p className="text-xs text-zinc-400">
              Inspect failed async scans or webhook deliveries and replay them idempotently.
            </p>
          </div>
          <div className="flex items-center gap-2">
            {(["", "pending", "replayed"] as const).map((statusOption) => (
              <button
                key={statusOption || "all"}
                type="button"
                onClick={() => setDlqFilter(statusOption)}
                className={`px-2.5 py-1 rounded text-xs font-mono border transition-colors ${
                  dlqFilter === statusOption
                    ? "bg-emerald-950/60 border-emerald-700 text-emerald-300"
                    : "bg-black/40 border-zinc-800 text-zinc-400 hover:text-white"
                }`}
              >
                {statusOption ? statusOption.toUpperCase() : "ALL"}
              </button>
            ))}
          </div>
        </div>

        {opsMessage && (
          <div
            role={opsMessage.isError ? "alert" : "status"}
            className={`text-xs font-mono rounded-lg px-3 py-2 flex items-center justify-between gap-2 border ${
              opsMessage.isError
                ? "text-red-300 bg-red-950/40 border-red-700/40"
                : "text-emerald-300 bg-emerald-950/30 border-emerald-800/40"
            }`}
          >
            <div className="flex items-center gap-2">
              {opsMessage.isError ? (
                <XCircle className="w-4 h-4 text-red-400 shrink-0" />
              ) : (
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
              )}
              <span>{opsMessage.text}</span>
            </div>
            <button
              type="button"
              onClick={() => setOpsMessage(null)}
              className="text-[11px] opacity-80 hover:opacity-100 shrink-0"
            >
              Dismiss
            </button>
          </div>
        )}

        {dlqError && (
          <div
            role="alert"
            className="text-xs font-mono text-red-300 bg-red-950/40 border border-red-700/40 rounded-lg px-3 py-2 flex items-center justify-between gap-2"
          >
            <div className="flex items-center gap-2">
              <XCircle className="w-4 h-4 text-red-400 shrink-0" />
              <span>{dlqError}</span>
            </div>
            <button
              type="button"
              onClick={() => setDlqError(null)}
              className="text-[11px] opacity-80 hover:opacity-100 shrink-0"
            >
              Dismiss
            </button>
          </div>
        )}

        {dlqForbidden ? (
          <div className="text-xs font-mono text-zinc-400 bg-black/40 border border-zinc-800 rounded-lg p-3 flex items-center gap-2">
            <ShieldAlert className="w-4 h-4 text-amber-400 shrink-0" />
            <span>Organization admin privileges required to inspect or replay DLQ jobs.</span>
          </div>
        ) : dlqJobs.length === 0 ? (
          <div className="text-xs font-mono text-zinc-500 bg-black/40 border border-zinc-800 rounded-lg p-4 text-center">
            No dead-letter jobs match the current filter.
          </div>
        ) : (
          <div className="space-y-2 max-h-64 overflow-y-auto">
            {dlqJobs.map((job) => (
              <div
                key={job.id}
                className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-black/40 border border-zinc-800 rounded-lg p-3"
              >
                <div className="space-y-1 min-w-0">
                  <div className="flex items-center gap-2 flex-wrap">
                    <span className="px-2 py-0.5 rounded bg-zinc-800 text-zinc-200 text-[10px] font-mono font-bold uppercase">
                      {job.queue_name}
                    </span>
                    <span className="text-xs font-mono text-white">{job.job_type}</span>
                    <span
                      className={`px-2 py-0.5 rounded text-[10px] font-mono uppercase ${
                        job.status === "replayed"
                          ? "bg-emerald-950/60 text-emerald-300 border border-emerald-800"
                          : "bg-amber-950/60 text-amber-300 border border-amber-800"
                      }`}
                    >
                      {job.status} · attempts: {job.attempts}
                    </span>
                  </div>
                  <p className="text-[11px] font-mono text-red-300/90 truncate">
                    {job.error_message}
                  </p>
                </div>
                {job.status !== "replayed" && (
                  <button
                    type="button"
                    onClick={() => handleReplayDlq(job.id)}
                    disabled={replayingId === job.id}
                    className="shrink-0 px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center gap-1.5 disabled:opacity-50"
                  >
                    {replayingId === job.id ? (
                      <Loader2 className="w-3.5 h-3.5 animate-spin" />
                    ) : (
                      <RotateCcw className="w-3.5 h-3.5" />
                    )}
                    Replay Job
                  </button>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
