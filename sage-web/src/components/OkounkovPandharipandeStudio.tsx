'use client';

import React, { useState } from 'react';
import { GitBranch, Cpu, Activity, CheckCircle2 } from 'lucide-react';

export function OkounkovPandharipandeStudio() {
  const [cid, setCid] = useState('op-gw-hurwitz-p1');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleEvaluate = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/okounkov-pandharipande/evaluate-gw-hurwitz', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ correspondence_id: cid }),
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
          <div className="p-2.5 rounded-xl bg-violet-500/10 border border-violet-500/30 text-violet-300">
            <GitBranch className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">
              Capability 261 — Okounkov-Pandharipande GW/Hurwitz Barrier
            </h3>
            <p className="text-xs text-slate-400">
              Virasoro Constraints &amp; Equivariant Gromov-Witten Correspondence
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-violet-500/15 text-violet-300 border border-violet-500/30">
          Wave 80 · v12.0.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Cpu className="w-3.5 h-3.5 text-violet-400" /> Correspondence
          </div>
          <select
            value={cid}
            onChange={(e) => setCid(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200"
          >
            <option value="op-gw-hurwitz-p1">GW/Hurwitz on P^1</option>
            <option value="op-equivariant-gw-toric">Equivariant GW Virasoro</option>
          </select>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Barrier
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            6.850 × 10¹² PeV
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Virasoro Level</div>
            <div className="mt-1 text-sm font-mono text-violet-300">CONSTRAINED</div>
          </div>
          <button
            onClick={handleEvaluate}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-violet-600 hover:bg-violet-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Evaluating...' : 'Seal GW/Hurwitz'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Virasoro Level: {String(result.virasoro_level)} |
            Barrier: {String(result.barrier_energy_pev)} PeV
          </span>
        </div>
      )}
    </div>
  );
}
