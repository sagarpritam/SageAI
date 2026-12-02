"use client";

import React, { useEffect, useState } from "react";

interface BurnsideVariety {
  variety_id: string;
  burnside_invariant: string;
  specialization_closed: boolean;
}

export default function KtSpecializationStudio() {
  const [varieties, setVarieties] = useState<BurnsideVariety[]>([]);
  const [varietyId, setVarietyId] = useState("kt-burnside-5fold");
  const [invariant, setInvariant] = useState("Burn_5(k)");
  const [result, setResult] = useState<string>("");

  const loadVarieties = async () => {
    const res = await fetch("/api/kt-specialization/varieties");
    if (res.ok) {
      const data = await res.json();
      setVarieties(data.varieties || []);
    }
  };

  useEffect(() => {
    loadVarieties();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/kt-specialization/evaluate-specialization", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        variety_id: varietyId,
        burnside_invariant: invariant,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.burnside_invariant})`);
    await loadVarieties();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Kontsevich-Tschinkel Specialization Barrier (Cap 309)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Birational specialization &amp; Burnside group invariant barrier.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={varietyId}
          onChange={(e) => setVarietyId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Variety ID"
        />
        <input
          value={invariant}
          onChange={(e) => setInvariant(e.target.value)}
          className="w-28 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Burnside"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Seal Burnside
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {varieties.map((v) => (
          <div key={v.variety_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{v.variety_id}</span>
            <span>{v.burnside_invariant} | closed={String(v.specialization_closed)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
