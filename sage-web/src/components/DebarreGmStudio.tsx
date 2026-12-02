"use client";

import React, { useEffect, useState } from "react";

interface GmVariety {
  variety_id: string;
  dimension: number;
  epw_sextic_dual: boolean;
}

export default function DebarreGmStudio() {
  const [varieties, setVarieties] = useState<GmVariety[]>([]);
  const [varietyId, setVarietyId] = useState("gm-6fold-epw");
  const [dimension, setDimension] = useState("6");
  const [result, setResult] = useState<string>("");

  const loadVarieties = async () => {
    const res = await fetch("/api/debarre-gm/varieties");
    if (res.ok) {
      const data = await res.json();
      setVarieties(data.varieties || []);
    }
  };

  useEffect(() => {
    loadVarieties();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/debarre-gm/evaluate-gm", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        variety_id: varietyId,
        dimension: parseInt(dimension, 10) || 4,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (dim=${data.dimension})`);
    await loadVarieties();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Debarre-Kuznetsov Gushel-Mukai Firewall (Cap 316)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Gushel-Mukai varieties &amp; EPW sextic duality verification.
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
          Verify EPW
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {varieties.map((v) => (
          <div key={v.variety_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{v.variety_id}</span>
            <span>dim={v.dimension} | epw={String(v.epw_sextic_dual)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
