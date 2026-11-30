"use client";

import React, { useEffect, useState } from "react";

interface ExtremalRay {
  ray_id: string;
  dimension: number;
  length_bound: number;
  rational_curve_exists: boolean;
}

export default function MoriBendStudio() {
  const [rays, setRays] = useState<ExtremalRay[]>([]);
  const [rayId, setRayId] = useState("mori-ray-5fold");
  const [dimension, setDimension] = useState("5");
  const [result, setResult] = useState<string>("");

  const loadRays = async () => {
    const res = await fetch("/api/mori-bend/rays");
    if (res.ok) {
      const data = await res.json();
      setRays(data.rays || []);
    }
  };

  useEffect(() => {
    loadRays();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/mori-bend/evaluate-bend", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ray_id: rayId,
        dimension: parseInt(dimension, 10) || 3,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (bound=${data.length_bound})`);
    await loadRays();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Mori Bend-and-Break Shield (Cap 299)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Rational curve existence &amp; extremal ray contraction bounds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={rayId}
          onChange={(e) => setRayId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Ray ID"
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
          Contract Ray
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {rays.map((r) => (
          <div key={r.ray_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{r.ray_id}</span>
            <span>dim={r.dimension} | bound={r.length_bound}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
