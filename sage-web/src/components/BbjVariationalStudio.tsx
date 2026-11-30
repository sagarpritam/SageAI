'use client';

import React, { useState } from 'react';
import { Flame, ShieldAlert, Activity, CheckCircle2 } from 'lucide-react';

export function BbjVariationalStudio() {
  const [pid, setPid] = useState('bbj-berkovich-na-mabuchi');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleEvaluate = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/bbj-variational/evaluate-bbj', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ potential_id: pid }),
      });
      setResult(await res.json());
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-6 space-y-5">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="p-2.5 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-300">
            <Flame className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">
              Capability 283 — BBJ Non-Archimedean Variational Firewall
            </h3>
            <p className="text-xs text-slate-400">
              Berkovich Non-Archimedean Mabuchi &amp; Monge-Ampère Energy Lock
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-amber-500/15 text-amber-300 border border-amber-500/30">
          Wave 87 · v12.7.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <ShieldAlert className="w-3.5 h-3.5 text-amber-400" /> NA Potential
          </div>
          <select
            value={pid}
            onChange={(e) => setPid(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200"
          >
            <option value="bbj-berkovich-na-mabuchi">Berkovich NA Mabuchi</option>
            <option value="bbj-monge-ampere-energy">NA Monge-Ampere Energy</option>
          </select>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Firewall
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            8.500 × 10¹² PeV
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Variational</div>
            <div className="mt-1 text-sm font-mono text-amber-300">MINIMIZED</div>
          </div>
          <button
            onClick={handleEvaluate}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-amber-600 hover:bg-amber-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Evaluating...' : 'Lock BBJ'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Entropy Bound: {String(result.entropy_bound)} |
            Firewall: {String(result.firewall_energy_pev)} PeV
          </span>
        </div>
      )}
    </div>
  );
}
