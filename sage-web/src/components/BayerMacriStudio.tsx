"use client";

import React, { useEffect, useState } from "react";

interface StabilityModuli {
  moduli_id: string;
  mukai_vector_sq: number;
  bridgeland_stable: boolean;
}

export default function BayerMacriStudio() {
  const [moduli, setModuli] = useState<StabilityModuli[]>([]);
  const [moduliId, setModuliId] = useState("bm-k3-hilb4");
  const [mukaiSq, setMukaiSq] = useState("6");
  const [result, setResult] = useState<string>("");

  const loadModuli = async () => {
    const res = await fetch("/api/bayer-macri/moduli");
    if (res.ok) {
      const data = await res.json();
      setModuli(data.moduli || []);
    }
  };

  useEffect(() => {
    loadModuli();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/bayer-macri/evaluate-stability", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        moduli_id: moduliId,
        mukai_vector_sq: parseInt(mukaiSq, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (v^2=${data.mukai_vector_sq})`);
    await loadModuli();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Bayer-Macrì Bridgeland Stability Shield (Cap 314)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Bridgeland stability conditions on Kuznetsov components &amp; K3 moduli spaces.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={moduliId}
          onChange={(e) => setModuliId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Moduli ID"
        />
        <input
          value={mukaiSq}
          onChange={(e) => setMukaiSq(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="v^2"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Verify Stability
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {moduli.map((m) => (
          <div key={m.moduli_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{m.moduli_id}</span>
            <span>v^2={m.mukai_vector_sq} | stable={String(m.bridgeland_stable)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
