"use client";

import React, { useEffect, useState } from "react";

interface TorelliManifold {
  manifold_id: string;
  teichmuller_component: string;
  global_torelli_holds: boolean;
}

export default function VerbitskyTorelliStudio() {
  const [manifolds, setManifolds] = useState<TorelliManifold[]>([]);
  const [manifoldId, setManifoldId] = useState("verbitsky-og6");
  const [component, setComponent] = useState("Teich_bir_0");
  const [result, setResult] = useState<string>("");

  const loadManifolds = async () => {
    const res = await fetch("/api/verbitsky-torelli/manifolds");
    if (res.ok) {
      const data = await res.json();
      setManifolds(data.manifolds || []);
    }
  };

  useEffect(() => {
    loadManifolds();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/verbitsky-torelli/evaluate-torelli", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        manifold_id: manifoldId,
        teichmuller_component: component,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.teichmuller_component})`);
    await loadManifolds();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Verbitsky Global Torelli Shield (Cap 320)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Global Torelli Theorem &amp; Teichmüller space of hyperkähler manifolds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={manifoldId}
          onChange={(e) => setManifoldId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Manifold ID"
        />
        <input
          value={component}
          onChange={(e) => setComponent(e.target.value)}
          className="w-32 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Teichmuller"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Seal Torelli
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {manifolds.map((m) => (
          <div key={m.manifold_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{m.manifold_id}</span>
            <span>{m.teichmuller_component}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
