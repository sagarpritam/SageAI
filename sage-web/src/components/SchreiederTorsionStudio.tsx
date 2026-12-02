"use client";

import React, { useEffect, useState } from "react";

interface SchreiederBundle {
  bundle_id: string;
  dimension: number;
  degree: number;
  stably_non_rational: boolean;
}

export default function SchreiederTorsionStudio() {
  const [bundles, setBundles] = useState<SchreiederBundle[]>([]);
  const [bundleId, setBundleId] = useState("schreieder-quadric-6fold");
  const [degree, setDegree] = useState("10");
  const [result, setResult] = useState<string>("");

  const loadBundles = async () => {
    const res = await fetch("/api/schreieder-torsion/bundles");
    if (res.ok) {
      const data = await res.json();
      setBundles(data.bundles || []);
    }
  };

  useEffect(() => {
    loadBundles();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/schreieder-torsion/evaluate-torsion", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        bundle_id: bundleId,
        dimension: 4,
        degree: parseInt(degree, 10) || 8,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (deg=${data.degree})`);
    await loadBundles();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Schreieder Torsion Rationality Shield (Cap 308)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Unramified torsion &amp; stable non-rationality of quadric/hypersurface bundles.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={bundleId}
          onChange={(e) => setBundleId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Bundle ID"
        />
        <input
          value={degree}
          onChange={(e) => setDegree(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Deg"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Seal Torsion
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {bundles.map((b) => (
          <div key={b.bundle_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{b.bundle_id}</span>
            <span>dim={b.dimension} | deg={b.degree}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
