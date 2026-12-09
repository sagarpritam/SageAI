"use client";

import { useState, useEffect, useCallback } from "react";
import {
  ScrollText,
  Loader2,
  ShieldCheck,
  LogIn,
  Scan,
  Key,
  UserCog,
  Bell,
  UserPlus,
  RefreshCw,
  Download,
} from "lucide-react";
import axios from "axios";

interface AuditEntry {
  id: string | number;
  action: string;
  actor_email?: string | null;
  user_id?: string | null;
  resource_type?: string | null;
  resource_id?: string | null;
  ip_address?: string | null;
  details: string | Record<string, unknown> | null;
  created_at: string | null;
}

const PAGE_SIZE = 50;

const ACTION_FILTER_OPTIONS = [
  { value: "", label: "All Actions" },
  { value: "ORG_INVITE_CREATED", label: "Invite Created" },
  { value: "ORG_INVITE_ACCEPTED", label: "Invite Accepted" },
  { value: "ORG_INVITE_REVOKED", label: "Invite Revoked" },
  { value: "ORG_POLICY_UPDATED", label: "Policy Updated" },
  { value: "NOTIFICATION_CHANNEL_CREATED", label: "Alert Channel Created" },
  { value: "NOTIFICATION_CHANNEL_DELETED", label: "Alert Channel Deleted" },
  { value: "PATCH_PROPOSED", label: "Patch Proposed" },
  { value: "PATCH_APPROVED", label: "Patch Approved" },
  { value: "PATCH_REJECTED", label: "Patch Rejected" },
  { value: "API_KEY_CREATED", label: "API Key Created" },
  { value: "API_KEY_REVOKED", label: "API Key Revoked" },
  { value: "SCAN_STARTED", label: "Scan Started" },
  { value: "SCAN_COMPLETED", label: "Scan Completed" },
  { value: "RETENTION_PURGE_DRY_RUN", label: "Retention Purge Preview" },
  { value: "RETENTION_PURGE_EXECUTED", label: "Retention Purge Executed" },
];

const actionIcons: Record<string, typeof LogIn> = {
  login: LogIn,
  scan_started: Scan,
  scan_completed: ShieldCheck,
  role_change: UserCog,
  org_policy_updated: ShieldCheck,
  org_invite_created: UserPlus,
  org_invite_accepted: UserPlus,
  org_invite_revoked: UserCog,
  notification_channel_created: Bell,
  notification_channel_deleted: Bell,
  patch_proposed: ShieldCheck,
  patch_approved: ShieldCheck,
  patch_rejected: UserCog,
  api_key_created: Key,
  api_key_revoked: Key,
  retention_purge_dry_run: ShieldCheck,
  retention_purge_executed: ShieldCheck,
  mfa_enabled: ShieldCheck,
  mfa_disabled: ShieldCheck,
};

const actionColors: Record<string, string> = {
  login: "text-blue-400 bg-blue-400/10",
  scan_started: "text-emerald-400 bg-emerald-400/10",
  scan_completed: "text-emerald-400 bg-emerald-400/10",
  role_change: "text-amber-400 bg-amber-400/10",
  org_policy_updated: "text-amber-400 bg-amber-400/10",
  org_invite_created: "text-emerald-400 bg-emerald-400/10",
  org_invite_accepted: "text-emerald-400 bg-emerald-400/10",
  org_invite_revoked: "text-red-400 bg-red-400/10",
  notification_channel_created: "text-cyan-400 bg-cyan-400/10",
  notification_channel_deleted: "text-red-400 bg-red-400/10",
  patch_proposed: "text-blue-400 bg-blue-400/10",
  patch_approved: "text-emerald-400 bg-emerald-400/10",
  patch_rejected: "text-red-400 bg-red-400/10",
  api_key_created: "text-purple-400 bg-purple-400/10",
  api_key_revoked: "text-red-400 bg-red-400/10",
  retention_purge_dry_run: "text-amber-400 bg-amber-400/10",
  retention_purge_executed: "text-red-400 bg-red-400/10",
  mfa_enabled: "text-emerald-400 bg-emerald-400/10",
  mfa_disabled: "text-red-400 bg-red-400/10",
};

function formatDetails(details: AuditEntry["details"]): string {
  if (typeof details === "string") return details;
  if (details && Object.keys(details).length > 0) {
    return JSON.stringify(details);
  }
  return "No additional details";
}

function escapeCsvCell(value: string): string {
  const safe = /^[=+\-@\t\r]/.test(value) ? `'${value}` : value;
  return `"${safe.replace(/"/g, '""')}"`;
}

export function AuditLog() {
  const [entries, setEntries] = useState<AuditEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [loadingMore, setLoadingMore] = useState(false);
  const [error, setError] = useState("");
  const [actionFilter, setActionFilter] = useState("");
  const [hasMore, setHasMore] = useState(false);

  const loadLogs = useCallback(
    async (offset = 0, append = false) => {
      if (append) setLoadingMore(true);
      else setLoading(true);
      setError("");

      try {
        const params = new URLSearchParams({
          limit: String(PAGE_SIZE),
          offset: String(offset),
        });
        if (actionFilter) params.set("action", actionFilter);

        const { data } = await axios.get(`/api/audit?${params.toString()}`);
        const rows = Array.isArray(data) ? (data as AuditEntry[]) : [];
        setEntries((prev) => (append ? [...prev, ...rows] : rows));
        setHasMore(rows.length === PAGE_SIZE);
      } catch {
        setError("Unable to load audit log. This feature requires admin privileges.");
        if (!append) setEntries([]);
      } finally {
        setLoading(false);
        setLoadingMore(false);
      }
    },
    [actionFilter]
  );

  useEffect(() => {
    void loadLogs(0, false);
  }, [loadLogs]);

  const exportCsv = () => {
    const header = ["id", "created_at", "action", "actor", "ip_address", "details"];
    const lines = [
      header.join(","),
      ...entries.map((e) =>
        [
          String(e.id),
          e.created_at || "",
          e.action,
          e.actor_email || e.user_id || "system",
          e.ip_address || "",
          formatDetails(e.details),
        ]
          .map(escapeCsvCell)
          .join(",")
      ),
    ];
    const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `sageai-audit-log-${new Date().toISOString().slice(0, 10)}.csv`;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (loading) {
    return (
      <div className="flex justify-center py-16">
        <Loader2 className="w-6 h-6 text-emerald-400 animate-spin" />
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3 mb-2">
        <div className="flex items-center gap-2">
          <ScrollText className="w-5 h-5 text-emerald-400" />
          <h3 className="text-sm font-bold text-white">Organization Activity</h3>
        </div>

        <div className="flex items-center gap-2">
          <select
            aria-label="Filter audit logs by action"
            value={actionFilter}
            onChange={(e) => setActionFilter(e.target.value)}
            className="bg-black/60 border border-zinc-700 rounded-lg px-2.5 py-1.5 text-xs text-white font-mono focus:outline-none focus:border-emerald-500"
          >
            {ACTION_FILTER_OPTIONS.map((opt) => (
              <option key={opt.value || "all"} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </select>

          <button
            type="button"
            onClick={exportCsv}
            disabled={entries.length === 0}
            className="px-2.5 py-1.5 bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 rounded-lg text-xs font-mono text-zinc-200 flex items-center gap-1.5 disabled:opacity-40"
          >
            <Download className="w-3.5 h-3.5" /> CSV
          </button>

          <button
            type="button"
            onClick={() => void loadLogs(0, false)}
            aria-label="Refresh audit logs"
            className="p-1.5 bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 rounded-lg text-zinc-400 hover:text-emerald-400 transition-colors"
          >
            <RefreshCw className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {error && (
        <div
          role="alert"
          className="bg-amber-950/30 border border-amber-900/40 rounded-xl p-6 text-center text-amber-400 text-sm"
        >
          {error}
        </div>
      )}

      {!error && entries.length === 0 && (
        <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-8 text-center">
          <ScrollText className="w-8 h-8 text-zinc-600 mx-auto mb-3" />
          <p className="text-zinc-500 text-sm">
            {actionFilter ? "No activity matching this action filter." : "No activity recorded yet."}
          </p>
        </div>
      )}

      {entries.length > 0 && (
        <div className="bg-zinc-900/60 border border-emerald-900/30 rounded-xl overflow-hidden">
          <div className="max-h-[500px] overflow-y-auto">
            {entries.map((entry) => {
              const key = entry.action.toLowerCase();
              const Icon = actionIcons[key] || ScrollText;
              const color = actionColors[key] || "text-zinc-400 bg-zinc-400/10";
              const actorLabel = entry.actor_email || entry.user_id || "system";
              const detailsText = formatDetails(entry.details);
              const timestampLabel = entry.created_at
                ? new Date(entry.created_at).toLocaleString()
                : "—";
              return (
                <div
                  key={entry.id}
                  className="flex items-start gap-4 px-5 py-4 border-b border-zinc-800/50 last:border-0 hover:bg-zinc-800/20 transition-colors"
                >
                  <div className={`p-2 rounded-lg ${color} shrink-0 mt-0.5`}>
                    <Icon className="w-4 h-4" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2 mb-0.5">
                      <span className="text-sm font-bold text-white capitalize">
                        {entry.action.replace(/_/g, " ")}
                      </span>
                      <span className="text-xs text-zinc-600">•</span>
                      <span className="text-xs text-zinc-500 font-mono truncate">
                        {actorLabel}
                      </span>
                    </div>
                    <p className="text-xs text-zinc-400 break-words">{detailsText}</p>
                  </div>
                  <span className="text-xs text-zinc-600 font-mono shrink-0 whitespace-nowrap">
                    {timestampLabel}
                  </span>
                </div>
              );
            })}
          </div>
          {hasMore && (
            <div className="p-3 border-t border-zinc-800/60 flex justify-center">
              <button
                type="button"
                onClick={() => void loadLogs(entries.length, true)}
                disabled={loadingMore}
                className="px-4 py-1.5 bg-zinc-800 hover:bg-zinc-700 rounded-lg text-xs font-mono text-zinc-200 disabled:opacity-50"
              >
                {loadingMore ? "Loading..." : "Load More"}
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
