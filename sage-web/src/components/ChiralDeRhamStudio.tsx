'use client';

import React, { useState } from 'react';
import { Shield, Layers, Activity, CheckCircle2 } from 'lucide-react';

export function ChiralDeRhamStudio() {
  const [sheafId, setSheafId] = useState('cdr-calabi-yau-cy3');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleEvaluate = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/chiral-de-rham/evaluate-chiral-de-rham', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sheaf_id: sheafId }),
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
          <div className="p-2.5 rounded-xl bg-cyan-500/10 border border-cyan-500/30 text-cyan-300">
            <Shield className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">
              Capability 254 — Chiral de Rham Complex Sheaf Shield
            </h3>
            <p className="text-xs text-slate-400">
              Malikov-Schechtman-Vaintrob N=2 Superconformal Sheaf &amp; Witten Elliptic Genus Lock
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-cyan-500/15 text-cyan-300 border border-cyan-500/30">
          Wave 78 · v11.8.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Layers className="w-3.5 h-3.5 text-cyan-400" /> Target Sheaf
          </div>
          <select
            value={sheafId}
            onChange={(e) => setSheafId(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200"
          >
            <option value="cdr-calabi-yau-cy3">Omega_ch(CY3) Quintic</option>
            <option value="cdr-flag-variety-g-b">Affine Flag Variety G/B</option>
            <option value="cdr-k3-surface-elliptic">K3 Kummer Elliptic Genus</option>
          </select>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Shield
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            6.325 × 10¹² PeV
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Elliptic Genus</div>
            <div className="mt-1 text-sm font-mono text-cyan-300">MODULAR_INVARIANT</div>
          </div>
          <button
            onClick={handleEvaluate}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Evaluating...' : 'Lock Sheaf'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Manifold: {String(result.manifold)} | Shield:{' '}
            {String(result.shield_energy_pev)} PeV
          </span>
        </div>
      )}
    </div>
  );
}
