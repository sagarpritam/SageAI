"use client";

import { useState, useEffect, useCallback } from "react";
import {
  BellRing,
  Plus,
  Trash2,
  Loader2,
  AlertTriangle,
  Send,
  CheckCircle2,
  Power,
} from "lucide-react";
import axios from "axios";

type ChannelType = "slack" | "discord" | "msteams" | "webhook" | "email";
type MinSeverity = "info" | "low" | "medium" | "high" | "critical";

interface AlertChannel {
  id: string;
  name: string;
  channel_type: ChannelType;
  webhook_url: string;
  min_severity: MinSeverity;
  is_active: boolean;
  created_at?: string;
}

const CHANNEL_LABELS: Record<ChannelType, string> = {
  slack: "Slack",
  discord: "Discord",
  msteams: "MS Teams",
  webhook: "Webhook",
  email: "Email",
};

function extractApiError(err: unknown, fallback: string): string {
  if (axios.isAxiosError(err)) {
    const data = err.response?.data as { detail?: string; error?: string } | undefined;
    return data?.detail || data?.error || err.message || fallback;
  }
  return err instanceof Error ? err.message : fallback;
}

export function AlertChannelManager() {
  const [channels, setChannels] = useState<AlertChannel[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  const [name, setName] = useState("");
  const [channelType, setChannelType] = useState<ChannelType>("slack");
  const [minSeverity, setMinSeverity] = useState<MinSeverity>("high");
  const [webhookUrl, setWebhookUrl] = useState("");

  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [statusBanner, setStatusBanner] = useState<{
    text: string;
    isError: boolean;
  } | null>(null);
  const [testingId, setTestingId] = useState<string | null>(null);
  const [togglingId, setTogglingId] = useState<string | null>(null);
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);
  const [deletingId, setDeletingId] = useState<string | null>(null);

  const fetchChannels = useCallback(async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const res = await axios.get("/api/notifications/channels");
      setChannels(Array.isArray(res.data) ? res.data : []);
    } catch (err: unknown) {
      setChannels([]);
      setErrorMsg(extractApiError(err, "Failed to load alerting channels."));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchChannels();
  }, [fetchChannels]);

  const handleCreate = async () => {
    if (!name.trim() || !webhookUrl.trim()) return;
    setSaving(true);
    setErrorMsg(null);
    setStatusBanner(null);
    try {
      await axios.post("/api/notifications/channels", {
        name: name.trim(),
        channel_type: channelType,
        webhook_url: webhookUrl.trim(),
        min_severity: minSeverity,
      });
      setName("");
      setWebhookUrl("");
      setStatusBanner({
        text: `Alerting channel "${name.trim()}" (${CHANNEL_LABELS[channelType]}) added.`,
        isError: false,
      });
      await fetchChannels();
    } catch (err: unknown) {
      setErrorMsg(extractApiError(err, "Failed to create alerting channel."));
    } finally {
      setSaving(false);
    }
  };

  const handleTest = async (ch: AlertChannel) => {
    setTestingId(ch.id);
    setStatusBanner(null);
    setErrorMsg(null);
    try {
      const res = await axios.post(
        `/api/notifications/channels/${encodeURIComponent(ch.id)}/test`,
      );
      const ok = Boolean(res.data?.success);
      setStatusBanner({
        text:
          res.data?.message ||
          (ok ? `Test alert dispatched to ${ch.name}.` : "Test alert failed."),
        isError: !ok,
      });
    } catch (err: unknown) {
      setStatusBanner({
        text: extractApiError(err, "Failed to dispatch test alert."),
        isError: true,
      });
    } finally {
      setTestingId(null);
    }
  };

  const handleToggleActive = async (ch: AlertChannel) => {
    setTogglingId(ch.id);
    setErrorMsg(null);
    try {
      await axios.patch(`/api/notifications/channels/${encodeURIComponent(ch.id)}`, {
        is_active: !ch.is_active,
      });
      await fetchChannels();
    } catch (err: unknown) {
      setErrorMsg(extractApiError(err, "Failed to update alerting channel."));
    } finally {
      setTogglingId(null);
    }
  };

  const handleDelete = async (id: string) => {
    setDeletingId(id);
    setErrorMsg(null);
    try {
      await axios.delete(`/api/notifications/channels/${encodeURIComponent(id)}`);
      setConfirmDeleteId(null);
      await fetchChannels();
    } catch (err: unknown) {
      setErrorMsg(extractApiError(err, "Failed to delete alerting channel."));
    } finally {
      setDeletingId(null);
    }
  };

  if (loading) {
    return <div className="animate-pulse h-32 bg-zinc-900/50 rounded-xl" />;
  }

  return (
    <div className="bg-zinc-900/60 border border-emerald-900/30 rounded-xl p-6 space-y-6">
      <div>
        <h3 className="text-sm font-bold text-white flex items-center gap-2">
          <BellRing className="w-5 h-5 text-emerald-400" />
          Security Alerting Channels (Slack, Discord, MS Teams &amp; Webhooks)
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Route high-severity findings, CI security gate failures, and autonomous containment alerts to your SecOps channels.
        </p>
      </div>

      {errorMsg && (
        <div
          role="alert"
          className="bg-red-950/40 border border-red-700/50 rounded-lg px-4 py-3 text-xs font-mono text-red-300 flex items-center justify-between gap-2"
        >
          <div className="flex items-center gap-2">
            <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{errorMsg}</span>
          </div>
          <button
            type="button"
            onClick={() => setErrorMsg(null)}
            className="text-[11px] opacity-80 hover:opacity-100 shrink-0"
          >
            Dismiss
          </button>
        </div>
      )}

      {statusBanner && (
        <div
          role={statusBanner.isError ? "alert" : "status"}
          className={`rounded-lg px-4 py-3 text-xs font-mono flex items-center justify-between gap-2 border ${
            statusBanner.isError
              ? "bg-red-950/40 border-red-700/50 text-red-300"
              : "bg-emerald-950/30 border-emerald-700/50 text-emerald-300"
          }`}
        >
          <div className="flex items-center gap-2">
            {statusBanner.isError ? (
              <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            ) : (
              <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
            )}
            <span>{statusBanner.text}</span>
          </div>
          <button
            type="button"
            onClick={() => setStatusBanner(null)}
            className="text-[11px] opacity-80 hover:opacity-100 shrink-0"
          >
            Dismiss
          </button>
        </div>
      )}

      {/* Existing Channels */}
      <div className="space-y-3">
        {channels.length === 0 ? (
          <div className="text-sm text-zinc-500 italic p-4 border border-dashed border-zinc-700 rounded-xl text-center">
            No alerting channels configured.
          </div>
        ) : (
          channels.map((ch) => (
            <div
              key={ch.id}
              className="bg-black/40 border border-zinc-800 rounded-lg p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
            >
              <div className="space-y-1 min-w-0">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="text-sm font-bold text-white">{ch.name}</span>
                  <span className="px-2 py-0.5 rounded bg-zinc-800 text-emerald-300 text-[10px] font-mono uppercase">
                    {CHANNEL_LABELS[ch.channel_type] || ch.channel_type}
                  </span>
                  <span className="px-2 py-0.5 rounded bg-amber-950/50 border border-amber-800/50 text-amber-300 text-[10px] font-mono uppercase">
                    &ge; {ch.min_severity}
                  </span>
                  {!ch.is_active && (
                    <span className="px-2 py-0.5 rounded bg-zinc-800 text-zinc-400 text-[10px] font-mono uppercase">
                      Paused
                    </span>
                  )}
                </div>
                <p className="text-xs font-mono text-zinc-400 truncate">
                  {ch.webhook_url}
                </p>
              </div>

              {confirmDeleteId === ch.id ? (
                <div className="flex items-center gap-2 shrink-0">
                  <button
                    type="button"
                    onClick={() => handleDelete(ch.id)}
                    disabled={deletingId === ch.id}
                    className="px-2.5 py-1 rounded bg-red-600 hover:bg-red-500 text-white text-xs font-bold disabled:opacity-50"
                  >
                    {deletingId === ch.id ? "Deleting..." : "Confirm Delete"}
                  </button>
                  <button
                    type="button"
                    onClick={() => setConfirmDeleteId(null)}
                    disabled={deletingId === ch.id}
                    className="px-2.5 py-1 rounded bg-zinc-800 hover:bg-zinc-700 text-zinc-300 text-xs"
                  >
                    Cancel
                  </button>
                </div>
              ) : (
                <div className="flex items-center gap-2 shrink-0">
                  <button
                    type="button"
                    onClick={() => handleToggleActive(ch)}
                    disabled={togglingId === ch.id}
                    className={`px-2.5 py-1 rounded border text-xs font-medium flex items-center gap-1 disabled:opacity-50 ${
                      ch.is_active
                        ? "bg-emerald-950/40 border-emerald-800/60 text-emerald-300 hover:bg-emerald-950/70"
                        : "bg-zinc-900 border-zinc-700 text-zinc-400 hover:text-white"
                    }`}
                    aria-label={`${ch.is_active ? "Pause" : "Resume"} alerting channel ${ch.name}`}
                  >
                    <Power className="w-3 h-3" />
                    {ch.is_active ? "Active" : "Paused"}
                  </button>
                  <button
                    type="button"
                    onClick={() => handleTest(ch)}
                    disabled={testingId === ch.id}
                    className="px-2.5 py-1 rounded bg-zinc-800 hover:bg-emerald-950/60 border border-zinc-700 hover:border-emerald-700 text-zinc-200 hover:text-emerald-300 text-xs font-medium flex items-center gap-1.5 disabled:opacity-50"
                    aria-label={`Test alert ${ch.name}`}
                  >
                    {testingId === ch.id ? (
                      <Loader2 className="w-3.5 h-3.5 animate-spin" />
                    ) : (
                      <Send className="w-3.5 h-3.5" />
                    )}
                    {testingId === ch.id ? "Testing..." : "Test Alert"}
                  </button>
                  <button
                    type="button"
                    onClick={() => setConfirmDeleteId(ch.id)}
                    className="text-zinc-500 hover:text-red-400 transition-colors p-2"
                    aria-label={`Delete alerting channel ${ch.name}`}
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              )}
            </div>
          ))
        )}
      </div>

      <hr className="border-zinc-800" />

      {/* Add New Alerting Channel */}
      <div className="space-y-4">
        <h4 className="text-sm font-semibold text-white">Add Alerting Channel</h4>
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
          <div>
            <label className="block text-xs font-medium text-zinc-400 mb-1">
              Channel Name
            </label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="SecOps Slack #alerts"
              className="w-full bg-black/50 border border-zinc-700 rounded-lg px-3 py-2 text-white font-mono text-sm placeholder:text-zinc-600 focus:outline-none focus:border-emerald-500"
            />
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-400 mb-1">
              Destination Type
            </label>
            <select
              aria-label="Alert channel type"
              value={channelType}
              onChange={(e) => setChannelType(e.target.value as ChannelType)}
              className="w-full bg-black/50 border border-zinc-700 rounded-lg px-3 py-2 text-white font-mono text-sm focus:outline-none focus:border-emerald-500"
            >
              <option value="slack">Slack</option>
              <option value="discord">Discord</option>
              <option value="msteams">Microsoft Teams</option>
              <option value="webhook">Generic Webhook</option>
              <option value="email">Email Gateway</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium text-zinc-400 mb-1">
              Minimum Severity
            </label>
            <select
              aria-label="Minimum alert severity"
              value={minSeverity}
              onChange={(e) => setMinSeverity(e.target.value as MinSeverity)}
              className="w-full bg-black/50 border border-zinc-700 rounded-lg px-3 py-2 text-white font-mono text-sm focus:outline-none focus:border-emerald-500"
            >
              <option value="critical">Critical only</option>
              <option value="high">High &amp; Critical</option>
              <option value="medium">Medium+</option>
              <option value="low">Low+</option>
              <option value="info">All (Info+)</option>
            </select>
          </div>
        </div>

        <div>
          <label className="block text-xs font-medium text-zinc-400 mb-1">
            Webhook / Endpoint URL
          </label>
          <input
            type="url"
            value={webhookUrl}
            onChange={(e) => setWebhookUrl(e.target.value)}
            placeholder="https://hooks.slack.com/services/..."
            className="w-full bg-black/50 border border-zinc-700 rounded-lg px-4 py-2 text-white font-mono text-sm placeholder:text-zinc-600 focus:outline-none focus:border-emerald-500"
          />
        </div>

        <button
          type="button"
          onClick={handleCreate}
          disabled={saving || name.trim().length < 2 || !webhookUrl.trim()}
          className="bg-emerald-600 hover:bg-emerald-500 disabled:bg-zinc-700 text-white font-bold px-5 py-2 rounded-lg transition-colors text-sm flex items-center gap-2"
        >
          {saving ? (
            <Loader2 className="w-4 h-4 animate-spin" />
          ) : (
            <Plus className="w-4 h-4" />
          )}
          Add Channel
        </button>
      </div>
    </div>
  );
}
