"use client";

import React, { useEffect, useState } from "react";

interface RigidityVariety {
  variety_id: string;
  dimension: number;
  noether_fano_satisfied: boolean;
  birationally_rigid: boolean;
}

export default function CortiRigidityStudio() {
  const [varieties, setVarieties] = useState<RigidityVariety[]>([]);
  const [varietyId, setVarietyId] = useState("sextic-5fold");
  const [dimension, setDimension] = useState("5");
  const [result, setResult] = useState<string>("");

  const loadVarieties = async () => {
    const res = await fetch("/api/corti-rigidity/varieties");
    if (res.ok) {
      const data = await res.json();
      setVarieties(data.varieties || []);
    }
  };

  useEffect(() => {
    loadVarieties();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/corti-rigidity/evaluate-rigidity", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        variety_id: varietyId,
        dimension: parseInt(dimension, 10) || 3,
        noether_fano_satisfied: true,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (dim=${data.dimension})`);
    await loadVarieties();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Corti-Pukhlikov Birational Rigidity Firewall (Cap 301)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Noether-Fano inequality &amp; Sarkisov link exclusion.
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
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Verify Rigidity
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {varieties.map((v) => (
          <div key={v.variety_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{v.variety_id}</span>
            <span>dim={v.dimension} | rigid={String(v.birationally_rigid)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
