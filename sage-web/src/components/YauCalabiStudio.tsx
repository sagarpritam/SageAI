"use client";

import React, { useEffect, useState } from "react";

interface CalabiYauManifold {
  manifold_id: string;
  c1_vanishes: boolean;
  ricci_flat_metric: boolean;
}

export default function YauCalabiStudio() {
  const [manifolds, setManifolds] = useState<CalabiYauManifold[]>([]);
  const [manifoldId, setManifoldId] = useState("cy-quintic-mirror");
  const [result, setResult] = useState<string>("");

  const loadManifolds = async () => {
    const res = await fetch("/api/yau-calabi/manifolds");
    if (res.ok) {
      const data = await res.json();
      setManifolds(data.manifolds || []);
    }
  };

  useEffect(() => {
    loadManifolds();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/yau-calabi/evaluate-metric", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        manifold_id: manifoldId,
        c1_vanishes: true,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (c1=0)`);
    await loadManifolds();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Yau Calabi-Yau Ricci-Flat Firewall (Cap 322)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Calabi-Yau Ricci-flat Kähler-Einstein metric existence verification.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={manifoldId}
          onChange={(e) => setManifoldId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Manifold ID"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Seal Ricci-Flat
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {manifolds.map((m) => (
          <div key={m.manifold_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{m.manifold_id}</span>
            <span>c1=0 | ricci_flat={String(m.ricci_flat_metric)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
