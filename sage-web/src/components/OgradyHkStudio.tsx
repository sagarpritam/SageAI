"use client";

import React, { useEffect, useState } from "react";

interface HyperkahlerManifold {
  manifold_id: string;
  dimension: number;
  b2_betti: number;
  exceptional_hk: boolean;
}

export default function OgradyHkStudio() {
  const [manifolds, setManifolds] = useState<HyperkahlerManifold[]>([]);
  const [manifoldId, setManifoldId] = useState("og10-new");
  const [dimension, setDimension] = useState("10");
  const [result, setResult] = useState<string>("");

  const loadManifolds = async () => {
    const res = await fetch("/api/ogrady-hk/manifolds");
    if (res.ok) {
      const data = await res.json();
      setManifolds(data.manifolds || []);
    }
  };

  useEffect(() => {
    loadManifolds();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/ogrady-hk/evaluate-hk", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        manifold_id: manifoldId,
        dimension: parseInt(dimension, 10) || 10,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (b2=${data.b2_betti})`);
    await loadManifolds();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        O&apos;Grady Hyperkähler Tenfold Shield (Cap 317)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Exceptional 10-fold (OG10) &amp; 6-fold (OG6) hyperkähler manifolds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={manifoldId}
          onChange={(e) => setManifoldId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Manifold ID"
        />
        <input
          value={dimension}
          onChange={(e) => setDimension(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Dim"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Seal HK
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {manifolds.map((m) => (
          <div key={m.manifold_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{m.manifold_id}</span>
            <span>dim={m.dimension} | b2={m.b2_betti}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
