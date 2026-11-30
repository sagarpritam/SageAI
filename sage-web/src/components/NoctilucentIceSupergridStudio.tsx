'use client';

import React, { useState } from 'react';
import { Zap, CloudSnow, Activity, CheckCircle2 } from 'lucide-react';

export function NoctilucentIceSupergridStudio() {
  const [gain, setGain] = useState('1.04');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleDispatch = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/planetary-noctilucent-ice/harvest-noctilucent-power', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ dielectric_gain: parseFloat(gain) || 1.04 }),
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
          <div className="p-2.5 rounded-xl bg-sky-500/10 border border-sky-500/30 text-sky-300">
            <CloudSnow className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">
              Wave 87 — Planetary Mesospheric Noctilucent Ice Capacitor Supergrid
            </h3>
            <p className="text-xs text-slate-400">
              Arctic &amp; Antarctic Mesopause Charged Ice-Crystal Capacitors (12.760 GW Baseload)
            </p>
          </div>
        </div>
        <span className="px-2.5 py-1 text-xs font-mono rounded-full bg-sky-500/15 text-sky-300 border border-sky-500/30">
          12.760 GW · v12.7.0
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Zap className="w-3.5 h-3.5 text-sky-400" /> Dielectric Gain
          </div>
          <input
            type="number"
            step="0.01"
            value={gain}
            onChange={(e) => setGain(e.target.value)}
            className="mt-1.5 w-full bg-slate-950 border border-slate-700 rounded-lg px-2.5 py-1.5 text-xs text-slate-200 font-mono"
          />
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800">
          <div className="text-xs text-slate-400 flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" /> Nominal Baseload
          </div>
          <div className="mt-1.5 text-base font-mono font-semibold text-emerald-300">
            12.760 GW
          </div>
        </div>
        <div className="p-3.5 rounded-xl bg-slate-900/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400">Grid Stability</div>
            <div className="mt-1 text-sm font-mono text-sky-300">99.999%</div>
          </div>
          <button
            onClick={handleDispatch}
            disabled={loading}
            className="px-3.5 py-2 rounded-lg bg-sky-600 hover:bg-sky-500 text-xs font-semibold text-white transition disabled:opacity-50"
          >
            {loading ? 'Dispatching...' : 'Dispatch Grid'}
          </button>
        </div>
      </div>

      {result && (
        <div className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/30 text-xs font-mono text-emerald-200 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>
            Status: {String(result.status)} | Dispatched: {String(result.dispatched_gw)} GW |
            Stability: {String(result.grid_stability_pct)}%
          </span>
        </div>
      )}
    </div>
  );
}
