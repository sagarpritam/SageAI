"use client";

import React, { useEffect, useState } from "react";

interface RcFibration {
  fibration_id: string;
  dimension: number;
  pl_flip_depth: number;
  rationally_connected: boolean;
}

export default function ShokurovRcStudio() {
  const [fibrations, setFibrations] = useState<RcFibration[]>([]);
  const [fibrationId, setFibrationId] = useState("shokurov-rc-5fold");
  const [plDepth, setPlDepth] = useState("3");
  const [result, setResult] = useState<string>("");

  const loadFibrations = async () => {
    const res = await fetch("/api/shokurov-rc/fibrations");
    if (res.ok) {
      const data = await res.json();
      setFibrations(data.fibrations || []);
    }
  };

  useEffect(() => {
    loadFibrations();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/shokurov-rc/evaluate-rc", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        fibration_id: fibrationId,
        dimension: 3,
        pl_flip_depth: parseInt(plDepth, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (depth=${data.pl_flip_depth})`);
    await loadFibrations();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Shokurov Rational Connectedness Shield (Cap 296)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Fano fibrations, pl-flip termination &amp; rational curve lifting.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={fibrationId}
          onChange={(e) => setFibrationId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Fibration ID"
        />
        <input
          value={plDepth}
          onChange={(e) => setPlDepth(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Depth"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Verify RC
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {fibrations.map((f) => (
          <div key={f.fibration_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.fibration_id}</span>
            <span>dim={f.dimension} | depth={f.pl_flip_depth}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
