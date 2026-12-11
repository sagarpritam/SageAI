"use client";

import { useState, useEffect, useCallback, useMemo } from "react";
import Link from "next/link";
import axios from "axios";
import {
  CheckCircle2,
  Clock,
  Download,
  Globe,
  Plus,
  RefreshCw,
  Search,
  ShieldCheck,
  Trash2,
} from "lucide-react";

interface AssetItem {
  id: string;
  asset_type: string;
  value: string;
  ip_address?: string | null;
  risk_level?: string;
  risk_score?: number;
  is_verified: boolean;
  verification_method?: string | null;
  verified_at?: string | null;
}

interface ChallengeDetails {
  asset_id: string;
  domain: string;
  token: string;
  is_verified: boolean;
  dns_challenge: {
    record_type: string;
    host: string;
    expected_value: string;
  };
  http_challenge: {
    url: string;
    expected_content: string;
  };
}

export function AssetVerificationPanel() {
  const [assets, setAssets] = useState<AssetItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [domainInput, setDomainInput] = useState("");
  const [discovering, setDiscovering] = useState(false);
  const [statusMsg, setStatusMsg] = useState<{
    type: "success" | "error";
    text: string;
  } | null>(null);
  const [activeChallenge, setActiveChallenge] =
    useState<ChallengeDetails | null>(null);
  const [verifyingMethod, setVerifyingMethod] = useState<"dns" | "http" | null>(
    null
  );
  const [searchQuery, setSearchQuery] = useState("");
  const [verifiedFilter, setVerifiedFilter] = useState<"all" | "verified" | "unverified">("all");
  const [riskFilter, setRiskFilter] = useState<string>("all");

  const filteredAssets = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return assets.filter((asset) => {
      if (verifiedFilter === "verified" && !asset.is_verified) return false;
      if (verifiedFilter === "unverified" && asset.is_verified) return false;
      if (riskFilter !== "all" && (asset.risk_level || "Low") !== riskFilter) {
        return false;
      }
      if (
        q &&
        !asset.value.toLowerCase().includes(q) &&
        !(asset.ip_address || "").toLowerCase().includes(q)
      ) {
        return false;
      }
      return true;
    });
  }, [assets, searchQuery, verifiedFilter, riskFilter]);

  const handleExportCsv = () => {
    const escapeCell = (val: unknown): string => {
      const raw = String(val ?? "");
      const safe = /^[=+\-@\t\r]/.test(raw) ? `'${raw}` : raw;
      return `"${safe.replace(/"/g, '""')}"`;
    };
    const header = ["Domain", "Type", "Risk Level", "Verified", "Method", "IP Address"].join(",");
    const rows = filteredAssets.map((a) =>
      [
        escapeCell(a.value),
        escapeCell(a.asset_type),
        escapeCell(a.risk_level || "Low"),
        escapeCell(a.is_verified ? "true" : "false"),
        escapeCell(a.verification_method || ""),
        escapeCell(a.ip_address || ""),
      ].join(",")
    );
    const blob = new Blob([[header, ...rows].join("\n")], {
      type: "text/csv;charset=utf-8;",
    });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "sageai-assets-inventory.csv";
    link.click();
    URL.revokeObjectURL(url);
  };

  const fetchAssets = useCallback(() => {
    setLoading(true);
    axios
      .get("/api/assets?limit=100")
      .then((res) => setAssets(Array.isArray(res.data) ? res.data : []))
      .catch(() => setAssets([]))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    fetchAssets();
  }, [fetchAssets]);

  const handleDiscover = async (e: React.FormEvent) => {
    e.preventDefault();
    const cleaned = domainInput.trim();
    if (!cleaned || discovering) return;
    setDiscovering(true);
    setStatusMsg(null);
    try {
      await axios.post("/api/assets/discover", { target: cleaned });
      setDomainInput("");
      setStatusMsg({
        type: "success",
        text: `Discovered assets for ${cleaned}. Select an asset below to verify ownership.`,
      });
      fetchAssets();
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? (err.response?.data as { error?: string; detail?: string })?.error ||
          (err.response?.data as { error?: string; detail?: string })?.detail ||
          "Asset discovery failed."
        : "Asset discovery failed.";
      setStatusMsg({ type: "error", text: msg });
    } finally {
      setDiscovering(false);
    }
  };

  const handleOpenChallenge = async (assetId: string) => {
    setStatusMsg(null);
    try {
      const res = await axios.get<ChallengeDetails>(
        `/api/assets/${encodeURIComponent(assetId)}/challenge`
      );
      setActiveChallenge(res.data);
    } catch {
      setStatusMsg({
        type: "error",
        text: "Failed to load verification challenge.",
      });
    }
  };

  const handleVerify = async (assetId: string, method: "dns" | "http") => {
    setVerifyingMethod(method);
    setStatusMsg(null);
    try {
      const res = await axios.post<{ message?: string }>(
        `/api/assets/${encodeURIComponent(assetId)}/verify`,
        { method }
      );
      setStatusMsg({
        type: "success",
        text: res.data?.message || "Asset ownership verified.",
      });
      setActiveChallenge(null);
      fetchAssets();
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? (err.response?.data as { detail?: string; error?: string })?.detail ||
          (err.response?.data as { detail?: string; error?: string })?.error ||
          "Verification failed."
        : "Verification failed.";
      setStatusMsg({ type: "error", text: msg });
    } finally {
      setVerifyingMethod(null);
    }
  };

  const handleDelete = async (assetId: string) => {
    setStatusMsg(null);
    try {
      await axios.delete(`/api/assets/${encodeURIComponent(assetId)}`);
      if (activeChallenge?.asset_id === assetId) {
        setActiveChallenge(null);
      }
      fetchAssets();
    } catch {
      setStatusMsg({ type: "error", text: "Failed to remove asset." });
    }
  };

  return (
    <div className="rounded-xl border border-zinc-800 bg-zinc-950/70 p-4 space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h3 className="text-sm font-bold text-zinc-200 flex items-center gap-2">
            <ShieldCheck className="w-4 h-4 text-emerald-400" />
            Asset Inventory &amp; Ownership Verification
          </h3>
          <p className="text-xs text-zinc-500 mt-0.5">
            Verify domain ownership via DNS TXT or HTTP well-known file to authorize active vulnerability probes.
          </p>
        </div>
        <button
          type="button"
          onClick={fetchAssets}
          className="inline-flex items-center gap-1.5 text-xs font-mono text-zinc-400 hover:text-white border border-zinc-800 rounded-md px-2.5 py-1"
        >
          <RefreshCw className="w-3 h-3" /> Refresh
        </button>
      </div>

      <form onSubmit={handleDiscover} className="flex flex-wrap gap-2">
        <input
          type="text"
          value={domainInput}
          onChange={(e) => setDomainInput(e.target.value)}
          placeholder="Add domain to discover & verify (e.g. example.com)"
          disabled={discovering}
          className="flex-1 min-w-[240px] rounded-md border border-zinc-800 bg-black/60 px-3 py-2 text-xs font-mono text-zinc-100 placeholder:text-zinc-600 focus:border-emerald-500/50 focus:outline-none"
        />
        <button
          type="submit"
          disabled={discovering || !domainInput.trim()}
          className="inline-flex items-center gap-1.5 rounded-md bg-emerald-600 hover:bg-emerald-500 px-3.5 py-2 text-xs font-bold text-white disabled:opacity-50"
        >
          <Plus className="w-3.5 h-3.5" />
          {discovering ? "Discovering..." : "Add & Discover"}
        </button>
      </form>

      {statusMsg && (
        <div
          role="alert"
          className={`rounded-md border px-3 py-2 text-xs font-mono ${
            statusMsg.type === "success"
              ? "border-emerald-500/40 bg-emerald-950/30 text-emerald-300"
              : "border-rose-500/40 bg-rose-950/30 text-rose-300"
          }`}
        >
          {statusMsg.text}
        </div>
      )}

      {activeChallenge && (
        <div className="rounded-lg border border-emerald-500/30 bg-emerald-950/20 p-4 space-y-3">
          <div className="flex items-center justify-between">
            <div className="text-xs font-bold text-emerald-300">
              Verify Ownership for {activeChallenge.domain}
            </div>
            <button
              type="button"
              onClick={() => setActiveChallenge(null)}
              className="text-xs text-zinc-400 hover:text-white"
            >
              Close
            </button>
          </div>
          <div className="grid gap-3 md:grid-cols-2 text-xs font-mono">
            <div className="rounded-md border border-zinc-800 bg-black/50 p-3 space-y-2">
              <div className="text-zinc-300 font-bold">Option 1: DNS TXT Record</div>
              <div className="text-zinc-400 break-all">
                Host: <span className="text-emerald-300">{activeChallenge.dns_challenge.host}</span>
              </div>
              <div className="text-zinc-400 break-all">
                Value: <span className="text-emerald-300">{activeChallenge.dns_challenge.expected_value}</span>
              </div>
              <button
                type="button"
                disabled={verifyingMethod !== null}
                onClick={() => handleVerify(activeChallenge.asset_id, "dns")}
                className="w-full rounded bg-emerald-600/80 hover:bg-emerald-500 py-1.5 font-sans font-bold text-white disabled:opacity-50"
              >
                {verifyingMethod === "dns" ? "Checking DNS..." : "Verify via DNS"}
              </button>
            </div>
            <div className="rounded-md border border-zinc-800 bg-black/50 p-3 space-y-2">
              <div className="text-zinc-300 font-bold">Option 2: HTTP Well-Known File</div>
              <div className="text-zinc-400 break-all">
                URL: <span className="text-emerald-300">{activeChallenge.http_challenge.url}</span>
              </div>
              <div className="text-zinc-400 break-all">
                Body: <span className="text-emerald-300">{activeChallenge.http_challenge.expected_content}</span>
              </div>
              <button
                type="button"
                disabled={verifyingMethod !== null}
                onClick={() => handleVerify(activeChallenge.asset_id, "http")}
                className="w-full rounded bg-sky-600/80 hover:bg-sky-500 py-1.5 font-sans font-bold text-white disabled:opacity-50"
              >
                {verifyingMethod === "http" ? "Checking HTTP..." : "Verify via HTTP"}
              </button>
            </div>
          </div>
        </div>
      )}

      {assets.length > 0 && (
        <div className="flex flex-wrap items-center gap-2">
          <div className="relative flex-1 min-w-[180px]">
            <Search className="w-3.5 h-3.5 text-zinc-500 absolute left-2.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              aria-label="Filter assets"
              placeholder="Filter assets by domain or IP..."
              className="w-full rounded-md border border-zinc-800 bg-black/50 pl-8 pr-3 py-1.5 text-xs font-mono text-zinc-200 placeholder:text-zinc-600 focus:border-emerald-500/50 focus:outline-none"
            />
          </div>
          <select
            aria-label="Filter by verification"
            value={verifiedFilter}
            onChange={(e) =>
              setVerifiedFilter(e.target.value as "all" | "verified" | "unverified")
            }
            className="rounded-md border border-zinc-800 bg-black/50 px-2.5 py-1.5 text-xs font-mono text-zinc-300"
          >
            <option value="all">All Statuses</option>
            <option value="verified">Verified Assets</option>
            <option value="unverified">Pending Assets</option>
          </select>
          <select
            aria-label="Filter by risk level"
            value={riskFilter}
            onChange={(e) => setRiskFilter(e.target.value)}
            className="rounded-md border border-zinc-800 bg-black/50 px-2.5 py-1.5 text-xs font-mono text-zinc-300"
          >
            <option value="all">All Risks</option>
            <option value="Critical">Critical</option>
            <option value="High">High</option>
            <option value="Medium">Medium</option>
            <option value="Low">Low</option>
          </select>
          <button
            type="button"
            onClick={handleExportCsv}
            disabled={filteredAssets.length === 0}
            className="inline-flex items-center gap-1.5 rounded-md border border-zinc-800 bg-zinc-900 hover:bg-zinc-800 px-2.5 py-1.5 text-xs font-mono text-zinc-300 disabled:opacity-50"
          >
            <Download className="w-3.5 h-3.5" /> Export CSV
          </button>
        </div>
      )}

      {loading ? (
        <div className="h-16 rounded-lg bg-zinc-900/40 animate-pulse" />
      ) : assets.length === 0 ? (
        <div className="text-xs font-mono text-zinc-500 py-4 text-center">
          No assets registered yet. Add a domain above to begin verification.
        </div>
      ) : filteredAssets.length === 0 ? (
        <div className="text-xs font-mono text-zinc-500 py-4 text-center">
          No assets match current filters.
        </div>
      ) : (
        <div className="divide-y divide-zinc-800/80 border border-zinc-800/80 rounded-lg overflow-hidden">
          {filteredAssets.map((asset) => (
            <div
              key={asset.id}
              className="flex flex-wrap items-center justify-between gap-3 px-3 py-2.5 bg-black/40 text-xs"
            >
              <div className="flex items-center gap-2.5 min-w-0">
                <Globe className="w-3.5 h-3.5 text-zinc-500 shrink-0" />
                <span className="font-mono text-zinc-100 truncate">
                  {asset.value}
                </span>
                <span className="rounded bg-zinc-800 px-1.5 py-0.5 text-[10px] font-mono text-zinc-400">
                  {asset.asset_type}
                </span>
                {asset.risk_level && (
                  <span className="rounded bg-zinc-900 border border-zinc-700 px-1.5 py-0.5 text-[10px] font-mono text-zinc-300">
                    {asset.risk_level}
                  </span>
                )}
                {asset.is_verified ? (
                  <span className="inline-flex items-center gap-1 rounded bg-emerald-950/60 border border-emerald-500/30 px-2 py-0.5 text-[10px] font-bold text-emerald-400">
                    <CheckCircle2 className="w-3 h-3" /> Verified
                  </span>
                ) : (
                  <span className="inline-flex items-center gap-1 rounded bg-amber-950/40 border border-amber-500/30 px-2 py-0.5 text-[10px] font-bold text-amber-400">
                    <Clock className="w-3 h-3" /> Unverified
                  </span>
                )}
              </div>
              <div className="flex items-center gap-2">
                {asset.is_verified ? (
                  <Link
                    href={`/scan?target=${encodeURIComponent(asset.value)}`}
                    className="rounded border border-sky-500/40 bg-sky-950/30 px-2.5 py-1 text-[11px] font-mono text-sky-300 hover:bg-sky-900/40"
                  >
                    Scan →
                  </Link>
                ) : (
                  <button
                    type="button"
                    onClick={() => handleOpenChallenge(asset.id)}
                    className="rounded border border-emerald-500/40 bg-emerald-950/30 px-2.5 py-1 text-[11px] font-mono text-emerald-300 hover:bg-emerald-900/40"
                  >
                    Verify Ownership
                  </button>
                )}
                <button
                  type="button"
                  onClick={() => handleDelete(asset.id)}
                  aria-label={`Delete ${asset.value}`}
                  className="rounded border border-zinc-800 p-1 text-zinc-500 hover:text-rose-400 hover:border-rose-500/40"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
