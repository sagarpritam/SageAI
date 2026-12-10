"use client";

import { Share2, Check, AlertTriangle, Trash2 } from "lucide-react";
import { useState } from "react";
import posthog from "posthog-js";

interface ShareButtonProps {
  scanId: string;
}

export function ShareButton({ scanId }: ShareButtonProps) {
  const [loading, setLoading] = useState(false);
  const [revoking, setRevoking] = useState(false);
  const [copied, setCopied] = useState(false);
  const [revokedNotice, setRevokedNotice] = useState(false);
  const [statusUrl, setStatusUrl] = useState<string | null>(null);
  const [expiresAt, setExpiresAt] = useState<string | null>(null);
  const [badgeMarkdown, setBadgeMarkdown] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleShare = async () => {
    setLoading(true);
    setErrorMsg(null);
    setRevokedNotice(false);
    setStatusUrl(null);
    setExpiresAt(null);
    setBadgeMarkdown(null);
    posthog.capture("viral_share_clicked", { scanId });
    try {
      const res = await fetch(`/api/scan/${scanId}/share`, { method: "POST" });
      if (!res.ok) {
        const errData = (await res.json().catch(() => ({}))) as { error?: string; detail?: string };
        throw new Error(errData.error || errData.detail || "Share link generation failed");
      }

      const { share_token, expires_at } = (await res.json()) as {
        share_token: string;
        expires_at?: string;
      };
      const shareUrl = `${window.location.origin}/report/${share_token}`;
      const badgeMd = `[![SageAI Security Badge](${window.location.origin}/api/badge/scan/${share_token})](${shareUrl})`;
      setBadgeMarkdown(badgeMd);
      if (expires_at) {
        setExpiresAt(expires_at);
      }

      if (navigator?.clipboard?.writeText) {
        try {
          await navigator.clipboard.writeText(shareUrl);
          setCopied(true);
          setTimeout(() => setCopied(false), 3000);
          setStatusUrl(shareUrl);
          return;
        } catch {
          setStatusUrl(shareUrl);
          return;
        }
      }
      setStatusUrl(shareUrl);
    } catch (e: unknown) {
      setErrorMsg(
        e instanceof Error ? e.message : "Failed to generate share link. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleRevoke = async () => {
    setRevoking(true);
    setErrorMsg(null);
    try {
      const res = await fetch(`/api/scan/${scanId}/share`, { method: "DELETE" });
      if (!res.ok) {
        const errData = (await res.json().catch(() => ({}))) as { error?: string; detail?: string };
        throw new Error(errData.error || errData.detail || "Share revocation failed");
      }
      setStatusUrl(null);
      setExpiresAt(null);
      setBadgeMarkdown(null);
      setCopied(false);
      setRevokedNotice(true);
    } catch (e: unknown) {
      setErrorMsg(
        e instanceof Error ? e.message : "Failed to revoke share link."
      );
    } finally {
      setRevoking(false);
    }
  };

  return (
    <div className="inline-flex flex-col items-start gap-2">
      <button
        type="button"
        onClick={handleShare}
        disabled={loading}
        className={`group flex items-center gap-2 px-6 py-3 rounded-lg font-mono font-bold text-sm border transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed
          ${
            copied
              ? "bg-emerald-500 text-black border-emerald-500 shadow-[0_0_20px_rgba(16,185,129,0.4)]"
              : "bg-emerald-900/30 border-emerald-500/40 text-emerald-400 hover:bg-emerald-800/40 hover:border-emerald-400/60 hover:shadow-[0_0_20px_rgba(16,185,129,0.2)]"
          }`}
      >
        {copied ? (
          <>
            <Check className="w-4 h-4" />
            Link Copied!
          </>
        ) : (
          <>
            <Share2
              className={`w-4 h-4 ${
                loading ? "animate-spin" : "group-hover:-translate-y-0.5"
              } transition-transform`}
            />
            {loading ? "Generating..." : "Share Report"}
          </>
        )}
      </button>
      {statusUrl && (
        <div
          role="status"
          className="text-xs font-mono text-emerald-300 bg-emerald-950/40 border border-emerald-700/50 rounded-lg px-3 py-2 break-all space-y-1.5"
        >
          <div>Share URL: {statusUrl}</div>
          <div className="flex flex-wrap items-center justify-between gap-2 text-[11px] text-zinc-400">
            {expiresAt && (
              <span>Expires: {new Date(expiresAt).toLocaleString()}</span>
            )}
            <button
              type="button"
              onClick={handleRevoke}
              disabled={revoking}
              className="inline-flex items-center gap-1 rounded border border-rose-500/40 bg-rose-950/40 px-2 py-0.5 text-rose-300 hover:bg-rose-900/50 disabled:opacity-50"
            >
              <Trash2 className="w-3 h-3" />
              {revoking ? "Revoking..." : "Revoke Link"}
            </button>
          </div>
        </div>
      )}
      {revokedNotice && (
        <div
          role="status"
          className="text-xs font-mono text-amber-300 bg-amber-950/30 border border-amber-500/30 rounded-lg px-3 py-1.5"
        >
          Public share link revoked.
        </div>
      )}
      {badgeMarkdown && (
        <div className="text-[11px] font-mono text-zinc-300 bg-zinc-950 border border-emerald-500/30 rounded-lg px-3 py-2 break-all text-left max-w-md">
          <div className="text-emerald-400 font-bold mb-1">README Shield Badge Markdown:</div>
          <code>{badgeMarkdown}</code>
        </div>
      )}
      {errorMsg && (
        <div
          role="alert"
          className="text-xs font-mono text-red-300 bg-red-950/40 border border-red-700/50 rounded-lg px-3 py-1.5 flex items-center gap-1.5"
        >
          <AlertTriangle className="w-3.5 h-3.5 text-red-400 shrink-0" />
          <span>{errorMsg}</span>
        </div>
      )}
    </div>
  );
}
