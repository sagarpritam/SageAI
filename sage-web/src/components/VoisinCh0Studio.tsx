"use client";

import React, { useEffect, useState } from "react";

interface Ch0Variety {
  variety_id: string;
  dimension: number;
  ch0_trivial: boolean;
  stably_non_rational: boolean;
}

export default function VoisinCh0Studio() {
  const [varieties, setVarieties] = useState<Ch0Variety[]>([]);
  const [varietyId, setVarietyId] = useState("voisin-quartic-4fold");
  const [dimension, setDimension] = useState("4");
  const [result, setResult] = useState<string>("");

  const loadVarieties = async () => {
    const res = await fetch("/api/voisin-ch0/varieties");
    if (res.ok) {
      const data = await res.json();
      setVarieties(data.varieties || []);
    }
  };

  useEffect(() => {
    loadVarieties();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/voisin-ch0/evaluate-ch0", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        variety_id: varietyId,
        dimension: parseInt(dimension, 10) || 3,
        ch0_trivial: false,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (dim=${data.dimension})`);
    await loadVarieties();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Voisin Universal CH0-Triviality Barrier (Cap 306)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Specialization method &amp; stable non-rationality obstruction.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={varietyId}
          onChange={(e) => setVarietyId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Variety ID"
        />
        <input
          value={dimension}
          onChange={(e) => setDimension(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Dim"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify CH0
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {varieties.map((v) => (
          <div key={v.variety_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{v.variety_id}</span>
            <span>dim={v.dimension} | non_rat={String(v.stably_non_rational)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
