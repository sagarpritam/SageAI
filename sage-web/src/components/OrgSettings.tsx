"use client";

import { useState, useEffect } from "react";
import {
  Building2,
  BarChart3,
  Crown,
  AlertTriangle,
  ShieldCheck,
  CheckCircle2,
} from "lucide-react";
import axios from "axios";

interface PlanDetails {
  display_name?: string;
  max_scans_per_month?: number;
  max_users?: number;
}

interface PlanInfo {
  organization: string;
  plan: string;
  require_verified_domains?: boolean;
  plan_details: PlanDetails;
  usage: { scans_used: number; users_count: number };
}

export function OrgSettings() {
  const [plan, setPlan] = useState<PlanInfo | null>(null);
  const [stats, setStats] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(true);
  const [openingPortal, setOpeningPortal] = useState(false);
  const [portalError, setPortalError] = useState<string | null>(null);
  const [savingPolicy, setSavingPolicy] = useState(false);
  const [policyError, setPolicyError] = useState<string | null>(null);
  const [policyStatus, setPolicyStatus] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      axios.get("/api/org?action=plan").catch(() => null),
      axios.get("/api/org?action=stats").catch(() => null),
    ])
      .then(([p, s]) => {
        if (p?.data) setPlan(p.data);
        if (s?.data) setStats(s.data);
      })
      .finally(() => setLoading(false));
  }, []);

  const handleToggleVerifiedDomains = async () => {
    if (!plan) return;
    const nextValue = !Boolean(plan.require_verified_domains);
    setSavingPolicy(true);
    setPolicyError(null);
    setPolicyStatus(null);
    try {
      const res = await axios.patch("/api/org/policy", {
        require_verified_domains: nextValue,
      });
      const updated = Boolean(res.data?.require_verified_domains ?? nextValue);
      setPlan((prev) => (prev ? { ...prev, require_verified_domains: updated } : prev));
      setPolicyStatus(
        updated
          ? "Domain verification is now required before scanning."
          : "Domain verification enforcement disabled."
      );
    } catch (err: unknown) {
      const msg = axios.isAxiosError(err)
        ? err.response?.data?.error ||
          err.response?.data?.detail ||
          "Failed to update organization policy."
        : "Failed to update organization policy.";
      setPolicyError(String(msg));
    } finally {
      setSavingPolicy(false);
    }
  };

  const handleOpenBillingPortal = async () => {
    setOpeningPortal(true);
    setPortalError(null);
    try {
      const res = await fetch("/api/billing/portal", { method: "POST" });
      const data = (await res.json().catch(() => ({}))) as {
        portal_url?: string;
        error?: string;
      };
      if (!res.ok) {
        throw new Error(data.error || "Failed to open billing portal. Contact support.");
      }
      if (data.portal_url) {
        window.location.href = data.portal_url;
      } else {
        throw new Error("Billing portal URL was not returned.");
      }
    } catch (err: unknown) {
      setPortalError(
        err instanceof Error ? err.message : "Failed to open billing portal. Contact support."
      );
    } finally {
      setOpeningPortal(false);
    }
  };

  if (loading) {
    return (
      <p className="text-zinc-500 font-mono text-sm animate-pulse">
        Loading organization info...
      </p>
    );
  }

  const maxScans = plan?.plan_details?.max_scans_per_month;
  const maxUsers = plan?.plan_details?.max_users;
  const isPaidPlan =
    Boolean(plan?.plan) && !["free", "community"].includes((plan?.plan || "free").toLowerCase());

  return (
    <div className="space-y-6">
      {/* Org Info */}
      <div className="bg-zinc-900/60 border border-emerald-900/30 rounded-xl p-6">
        <div className="flex items-center gap-3 mb-4">
          <Building2 className="w-5 h-5 text-emerald-400" />
          <h3 className="text-lg font-bold text-white">
            {plan?.organization || "Your Organization"}
          </h3>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div className="bg-black/30 rounded-lg p-4 text-center">
            <Crown
              className={`w-6 h-6 mx-auto mb-2 ${
                isPaidPlan ? "text-amber-400" : "text-zinc-500"
              }`}
            />
            <p className="text-sm font-bold text-white uppercase">
              {plan?.plan_details?.display_name || plan?.plan || "free"}
            </p>
            <p className="text-xs text-zinc-500">Current Plan</p>
          </div>
          <div className="bg-black/30 rounded-lg p-4 text-center">
            <p className="text-2xl font-black text-emerald-400">
              {plan?.usage?.scans_used ?? 0}
              {typeof maxScans === "number" && maxScans > 0 ? (
                <span className="text-xs font-mono text-zinc-500"> / {maxScans}</span>
              ) : null}
            </p>
            <p className="text-xs text-zinc-500">Scans Used</p>
          </div>
          <div className="bg-black/30 rounded-lg p-4 text-center">
            <p className="text-2xl font-black text-emerald-400">
              {plan?.usage?.users_count ?? 0}
              {typeof maxUsers === "number" && maxUsers > 0 ? (
                <span className="text-xs font-mono text-zinc-500"> / {maxUsers}</span>
              ) : null}
            </p>
            <p className="text-xs text-zinc-500">Team Seats</p>
          </div>
        </div>
      </div>

      {/* Organization Security Policy */}
      <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-6 space-y-3">
        <div className="flex items-center justify-between gap-4">
          <div className="space-y-1">
            <h3 className="text-sm font-bold text-white flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-emerald-400" />
              Require Verified Domains Before Scanning
            </h3>
            <p className="text-xs text-zinc-400">
              When enabled, members can only launch perimeter scans against DNS-verified organization domains.
            </p>
          </div>
          <button
            type="button"
            role="switch"
            aria-checked={Boolean(plan?.require_verified_domains)}
            aria-label="Require verified domains before scanning"
            onClick={handleToggleVerifiedDomains}
            disabled={savingPolicy || !plan}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-bold transition-colors disabled:opacity-50 shrink-0 ${
              plan?.require_verified_domains
                ? "bg-emerald-600 hover:bg-emerald-500 text-white"
                : "bg-zinc-800 hover:bg-zinc-700 text-zinc-300 border border-zinc-700"
            }`}
          >
            {savingPolicy
              ? "Saving..."
              : plan?.require_verified_domains
                ? "Enforced"
                : "Optional"}
          </button>
        </div>

        {policyStatus && (
          <div
            role="status"
            className="bg-emerald-950/30 border border-emerald-700/50 rounded-lg px-3 py-2 text-xs font-mono text-emerald-300 flex items-center gap-2"
          >
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
            <span>{policyStatus}</span>
          </div>
        )}
        {policyError && (
          <div
            role="alert"
            className="bg-red-950/40 border border-red-700/50 rounded-lg px-3 py-2 text-xs font-mono text-red-300 flex items-center gap-2"
          >
            <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{policyError}</span>
          </div>
        )}
      </div>

      {/* Stats */}
      {stats && (
        <div className="bg-zinc-900/60 border border-zinc-800 rounded-xl p-6">
          <h3 className="text-sm font-bold text-zinc-400 flex items-center gap-2 mb-3">
            <BarChart3 className="w-4 h-4 text-emerald-400" /> Risk Distribution
          </h3>
          <div className="flex gap-3 flex-wrap">
            {Object.entries((stats.risk_distribution as Record<string, number>) || {}).map(
              ([level, count]) => (
                <div
                  key={level}
                  className={`px-3 py-2 rounded-lg text-sm font-bold ${
                    level === "critical"
                      ? "bg-red-900/40 text-red-400"
                      : level === "high"
                        ? "bg-orange-900/40 text-orange-400"
                        : level === "medium"
                          ? "bg-amber-900/40 text-amber-400"
                          : "bg-emerald-900/40 text-emerald-400"
                  }`}
                >
                  {level}: {count}
                </div>
              )
            )}
            {(!stats.risk_distribution ||
              Object.keys(stats.risk_distribution as object).length === 0) && (
              <p className="text-zinc-600 text-xs font-mono">No completed scans yet.</p>
            )}
          </div>
        </div>
      )}

      {/* Upgrade CTA / Billing */}
      {!isPaidPlan ? (
        <a
          href="/pricing"
          className="block bg-gradient-to-r from-emerald-600 to-emerald-500 hover:from-emerald-500 hover:to-emerald-400 rounded-xl p-5 text-center transition-all"
        >
          <p className="text-lg font-black text-white">Upgrade to Pro</p>
          <p className="text-sm text-emerald-200/80">
            Unlock unlimited scans, PDF Reports, Intel Hub, and Auto-Fix.
          </p>
        </a>
      ) : (
        <div className="space-y-3">
          {portalError && (
            <div
              role="alert"
              className="bg-red-950/40 border border-red-700/50 rounded-lg px-4 py-3 text-xs font-mono text-red-300 flex items-center gap-2"
            >
              <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
              <span>{portalError}</span>
            </div>
          )}
          <button
            onClick={handleOpenBillingPortal}
            disabled={openingPortal}
            className="w-full block bg-zinc-800 hover:bg-zinc-700 disabled:opacity-50 border border-zinc-700 rounded-xl p-4 text-center transition-all font-bold text-white shadow-sm"
          >
            {openingPortal ? "Opening Stripe Portal..." : "Manage Billing (Stripe Portal)"}
          </button>
        </div>
      )}
    </div>
  );
}
