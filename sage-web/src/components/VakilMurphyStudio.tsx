'use client';

import React, { useState } from 'react';
import { Flame, ShieldAlert, Activity, CheckCircle2 } from 'lucide-react';

export function VakilMurphyStudio() {
  const [sid, setSid] = useState('vakil-hilbert-scheme-p4');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleEvaluate = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/vakil-murphy/evaluate-murphy-law', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ singularity_id: sid }),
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
              Capability 268 — Vakil Murphy&apos;s Law Singularity Firewall
            </h3>
            <p className="text-xs text-slate-400">
              Hilbert Scheme Singularity Containment &amp; Mnëv Universality Lock
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-amber-500/15 text-amber-300 border border-amber-500/30">
          Wave 82 · v12.2.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <ShieldAlert className="w-3.5 h-3.5 text-amber-400" /> Singularity Sector
          </div>
          <select
            value={sid}
            onChange={(e) => setSid(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200"
          >
            <option value="vakil-hilbert-scheme-p4">Hilbert Scheme P^4</option>
            <option value="vakil-mnev-universality">Mnev Universality</option>
          </select>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Firewall
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            7.375 × 10¹² PeV
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Singularity</div>
            <div className="mt-1 text-sm font-mono text-amber-300">CONTAINED</div>
          </div>
          <button
            onClick={handleEvaluate}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-amber-600 hover:bg-amber-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Evaluating...' : 'Lock Singularity'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Codimension: {String(result.codimension)} |
            Firewall: {String(result.firewall_energy_pev)} PeV
          </span>
        </div>
      )}
    </div>
  );
}
