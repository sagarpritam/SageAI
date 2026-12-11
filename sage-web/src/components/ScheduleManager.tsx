"use client";

import { useState, useEffect } from "react";
import {
  Clock,
  Plus,
  Trash2,
  RefreshCw,
  AlertCircle,
  Play,
  Pause,
  CheckCircle2,
  ShieldCheck,
} from "lucide-react";
import Link from "next/link";
import axios from "axios";

interface Schedule {
  id: string;
  target: string;
  frequency: string;
  is_active: boolean;
  scan_mode?: string;
  run_count?: number;
  last_run_at?: string;
  next_run_at?: string;
}

export function ScheduleManager() {
  const [schedules, setSchedules] = useState<Schedule[]>([]);
  const [loading, setLoading] = useState(true);
  const [newTarget, setNewTarget] = useState("");
  const [newFreq, setNewFreq] = useState("weekly");
  const [creating, setCreating] = useState(false);
  const [runningId, setRunningId] = useState<string | null>(null);
  const [togglingId, setTogglingId] = useState<string | null>(null);
  const [triggeredScan, setTriggeredScan] = useState<{ id: string; target: string } | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const fetchSchedules = () => {
    setLoading(true);
    setErrorMsg(null);
    axios
      .get("/api/schedules")
      .then((r) => setSchedules(Array.isArray(r.data) ? r.data : []))
      .catch((e: unknown) => {
        setSchedules([]);
        const msg = axios.isAxiosError(e)
          ? e.response?.data?.detail || e.response?.data?.error || e.message
          : e instanceof Error
          ? e.message
          : "Failed to load schedules";
        setErrorMsg(msg || "Failed to load schedules");
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => { fetchSchedules(); }, []);

  const handleCreate = async () => {
    if (!newTarget.trim()) return;
    setCreating(true);
    setErrorMsg(null);
    try {
      await axios.post("/api/schedules", { target: newTarget, frequency: newFreq });
      setNewTarget("");
      fetchSchedules();
    } catch (e: unknown) {
      const msg = axios.isAxiosError(e)
        ? e.response?.data?.detail || e.response?.data?.error || e.message
        : e instanceof Error
        ? e.message
        : "Failed to create schedule";
      setErrorMsg(msg);
    } finally {
      setCreating(false);
    }
  };

  const handleRunNow = async (schedule: Schedule) => {
    setRunningId(schedule.id);
    setErrorMsg(null);
    setTriggeredScan(null);
    try {
      const res = await axios.patch<{ id?: string; scan_id?: string }>("/api/schedules", {
        id: schedule.id,
        action: "trigger",
      });
      const scanId = res.data?.scan_id || res.data?.id;
      if (scanId) {
        setTriggeredScan({ id: scanId, target: schedule.target });
      }
      fetchSchedules();
    } catch (e: unknown) {
      const msg = axios.isAxiosError(e)
        ? e.response?.data?.detail || e.response?.data?.error || "Failed to trigger scan"
        : "Failed to trigger scan";
      setErrorMsg(String(msg));
    } finally {
      setRunningId(null);
    }
  };

  const handleToggleActive = async (schedule: Schedule) => {
    setTogglingId(schedule.id);
    setErrorMsg(null);
    try {
      await axios.patch("/api/schedules", {
        id: schedule.id,
        is_active: !schedule.is_active,
      });
      fetchSchedules();
    } catch (e: unknown) {
      const msg = axios.isAxiosError(e)
        ? e.response?.data?.detail || e.response?.data?.error || "Failed to update schedule"
        : "Failed to update schedule";
      setErrorMsg(String(msg));
    } finally {
      setTogglingId(null);
    }
  };

  const handleDelete = async (id: string) => {
    setErrorMsg(null);
    try {
      await axios.delete(`/api/schedules?id=${id}`);
      fetchSchedules();
    } catch (e: unknown) {
      const msg = axios.isAxiosError(e)
        ? e.response?.data?.detail || e.response?.data?.error || "Failed to delete schedule"
        : "Failed to delete schedule";
      setErrorMsg(msg);
    }
  };

  const freqColors: Record<string, string> = {
    daily: "bg-red-900/40 text-red-400",
    weekly: "bg-amber-900/40 text-amber-400",
    monthly: "bg-blue-900/40 text-blue-400",
  };

  return (
    <div className="space-y-6">
      {/* Create Form */}
      <div className="bg-zinc-900/60 border border-emerald-900/30 rounded-xl p-5">
        <div className="flex items-center justify-between gap-2 mb-3">
          <h3 className="text-sm font-bold text-emerald-400 flex items-center gap-2">
            <Plus className="w-4 h-4" /> Schedule Recurring Scan
          </h3>
          <span className="inline-flex items-center gap-1 rounded border border-emerald-500/30 bg-emerald-950/30 px-2 py-0.5 text-[10px] font-mono text-emerald-300">
            <ShieldCheck className="w-3 h-3" /> Passive Only
          </span>
        </div>
        <div className="flex flex-col sm:flex-row gap-3">
          <input
            value={newTarget}
            onChange={(e) => setNewTarget(e.target.value)}
            placeholder="example.com"
            className="flex-1 bg-black/50 border border-zinc-700 rounded-lg px-4 py-2 text-white font-mono text-sm placeholder:text-zinc-600 focus:outline-none focus:border-emerald-500 transition-colors"
          />
          <select aria-label="Filter schedules"
            value={newFreq}
            onChange={(e) => setNewFreq(e.target.value)}
            className="bg-black/50 border border-zinc-700 rounded-lg px-3 py-2 text-white font-mono text-sm focus:outline-none focus:border-emerald-500"
          >
            <option value="daily">Daily</option>
            <option value="weekly">Weekly</option>
            <option value="monthly">Monthly</option>
          </select>
          <button
            onClick={handleCreate}
            disabled={creating || !newTarget.trim()}
            className="bg-emerald-600 hover:bg-emerald-500 disabled:bg-zinc-700 text-white font-bold px-5 py-2 rounded-lg transition-colors text-sm"
          >
            {creating ? "Creating..." : "Add"}
          </button>
        </div>
        {errorMsg && (
          <div
            role="alert"
            className="mt-3 flex items-center justify-between gap-3 rounded-lg border border-red-500/40 bg-red-950/50 px-3 py-2 text-xs text-red-300"
          >
            <div className="flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0 text-red-400" />
              <span>{errorMsg}</span>
            </div>
            <button
              type="button"
              onClick={() => setErrorMsg(null)}
              className="text-red-300/80 hover:text-red-200 font-semibold shrink-0"
            >
              Dismiss
            </button>
          </div>
        )}
      </div>

      {/* Schedule List */}
      <div>
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-sm font-bold text-zinc-400 flex items-center gap-2">
            <Clock className="w-4 h-4" /> Active Schedules
          </h3>
          <button
            type="button"
            onClick={fetchSchedules}
            disabled={loading}
            className="text-zinc-500 hover:text-emerald-400 transition-colors disabled:opacity-50"
            aria-label="Refresh schedules"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
          </button>
        </div>
        {triggeredScan && (
          <div className="mb-3 flex items-center justify-between gap-3 rounded-lg border border-emerald-500/40 bg-emerald-950/40 px-3 py-2 text-xs text-emerald-300 font-mono">
            <span className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 shrink-0 text-emerald-400" />
              Scan started for {triggeredScan.target}
            </span>
            <Link href={`/history/${triggeredScan.id}`} className="underline text-emerald-200 hover:text-white">
              View Scan →
            </Link>
          </div>
        )}
        {loading ? (
          <p className="text-zinc-500 font-mono text-sm animate-pulse">Loading schedules...</p>
        ) : schedules.length === 0 ? (
          <p className="text-zinc-600 font-mono text-sm">No scheduled scans yet. Add one above.</p>
        ) : (
          <div className="space-y-2">
            {schedules.map((s) => (
              <div key={s.id} className="flex items-center justify-between bg-zinc-900/40 border border-zinc-800 rounded-lg px-4 py-3">
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <p className="text-white font-mono text-sm truncate">{s.target}</p>
                    <span
                      className={`text-[10px] font-mono px-1.5 py-0.5 rounded border ${
                        s.is_active
                          ? "border-emerald-500/30 bg-emerald-950/30 text-emerald-300"
                          : "border-zinc-700 bg-zinc-800/60 text-zinc-400"
                      }`}
                    >
                      {s.is_active ? "Active" : "Paused"}
                    </span>
                  </div>
                  <p className="text-xs text-zinc-500">
                    Runs: {s.run_count || 0} · Last:{" "}
                    {s.last_run_at ? new Date(s.last_run_at).toLocaleDateString() : "never"}
                    {" · "}Next:{" "}
                    {s.is_active && s.next_run_at
                      ? new Date(s.next_run_at).toLocaleDateString()
                      : "paused"}
                  </p>
                </div>
                <div className="flex items-center gap-3 ml-4">
                  <span className={`text-xs font-bold px-2 py-1 rounded ${freqColors[s.frequency] || "bg-zinc-800 text-zinc-400"}`}>
                    {s.frequency}
                  </span>
                  <button
                    type="button"
                    onClick={() => handleToggleActive(s)}
                    disabled={togglingId === s.id}
                    className="inline-flex items-center gap-1 rounded border border-zinc-700 bg-zinc-900 px-2 py-1 text-[11px] font-mono text-zinc-300 hover:bg-zinc-800 disabled:opacity-50"
                    aria-label={s.is_active ? `Pause schedule for ${s.target}` : `Resume schedule for ${s.target}`}
                  >
                    {s.is_active ? <Pause className="w-3 h-3" /> : <Play className="w-3 h-3" />}
                    {s.is_active ? "Pause" : "Resume"}
                  </button>
                  <button
                    type="button"
                    onClick={() => handleRunNow(s)}
                    disabled={runningId === s.id}
                    className="inline-flex items-center gap-1 rounded border border-emerald-500/40 bg-emerald-950/30 px-2 py-1 text-[11px] font-mono text-emerald-300 hover:bg-emerald-900/40 disabled:opacity-50"
                    aria-label={`Run scan now for ${s.target}`}
                  >
                    <Play className="w-3 h-3" />
                    {runningId === s.id ? "Starting..." : "Run Now"}
                  </button>
                  <button onClick={() => handleDelete(s.id)} className="text-zinc-600 hover:text-red-400 transition-colors" aria-label="Delete schedule">
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
