"use client";

import React, { useEffect, useState } from "react";

interface MotivicDegeneration {
  degeneration_id: string;
  tropical_dim: number;
  motivic_obstruction: boolean;
}

export default function NicaiseShinderStudio() {
  const [degenerations, setDegenerations] = useState<MotivicDegeneration[]>([]);
  const [degenId, setDegenId] = useState("ns-quartic-trop-2");
  const [tropDim, setTropDim] = useState("4");
  const [result, setResult] = useState<string>("");

  const loadDegenerations = async () => {
    const res = await fetch("/api/nicaise-shinder/degenerations");
    if (res.ok) {
      const data = await res.json();
      setDegenerations(data.degenerations || []);
    }
  };

  useEffect(() => {
    loadDegenerations();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/nicaise-shinder/evaluate-volume", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        degeneration_id: degenId,
        tropical_dim: parseInt(tropDim, 10) || 3,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (dim=${data.tropical_dim})`);
    await loadDegenerations();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Nicaise-Shinder Motivic Volume Firewall (Cap 310)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Motivic volume &amp; tropicalization rationality obstruction.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={degenId}
          onChange={(e) => setDegenId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Degeneration ID"
        />
        <input
          value={tropDim}
          onChange={(e) => setTropDim(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Dim"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Seal Volume
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {degenerations.map((d) => (
          <div key={d.degeneration_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{d.degeneration_id}</span>
            <span>dim={d.tropical_dim} | sealed={String(d.motivic_obstruction)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
