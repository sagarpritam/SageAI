'use client';

import React, { useState } from 'react';
import { GitBranch, Cpu, Activity, CheckCircle2 } from 'lucide-react';

export function TianMabuchiStudio() {
  const [fid, setFid] = useState('tm-mabuchi-k-energy');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleEvaluate = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/tian-mabuchi/evaluate-k-energy', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ functional_id: fid }),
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
              Capability 282 — Tian-Mabuchi K-Energy Properness Barrier
            </h3>
            <p className="text-xs text-slate-400">
              Mabuchi K-Energy Properness &amp; Ding Functional Geodesic Convexity
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-violet-500/15 text-violet-300 border border-violet-500/30">
          Wave 87 · v12.7.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Cpu className="w-3.5 h-3.5 text-violet-400" /> Functional
          </div>
          <select
            value={fid}
            onChange={(e) => setFid(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200"
          >
            <option value="tm-mabuchi-k-energy">Mabuchi K-Energy</option>
            <option value="tm-ding-functional">Ding Functional</option>
          </select>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Barrier
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            8.425 × 10¹² PeV
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Properness</div>
            <div className="mt-1 text-sm font-mono text-violet-300">COERCIVE</div>
          </div>
          <button
            onClick={handleEvaluate}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-violet-600 hover:bg-violet-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Evaluating...' : 'Seal K-Energy'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Coercive Slope: {String(result.coercive_slope)} |
            Barrier: {String(result.barrier_energy_pev)} PeV
          </span>
        </div>
      )}
    </div>
  );
}
