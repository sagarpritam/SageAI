"use client";

import React, { useEffect, useState } from "react";

interface BrauerBundle {
  bundle_id: string;
  torsion_order: number;
  h3_z_torsion: number;
  non_rational_unirational: boolean;
}

export default function ArtinMumfordStudio() {
  const [bundles, setBundles] = useState<BrauerBundle[]>([]);
  const [bundleId, setBundleId] = useState("artin-mumford-2torsion");
  const [torsionOrder, setTorsionOrder] = useState("2");
  const [result, setResult] = useState<string>("");

  const loadBundles = async () => {
    const res = await fetch("/api/artin-mumford/bundles");
    if (res.ok) {
      const data = await res.json();
      setBundles(data.bundles || []);
    }
  };

  useEffect(() => {
    loadBundles();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/artin-mumford/evaluate-torsion", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        bundle_id: bundleId,
        torsion_order: parseInt(torsionOrder, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (order=${data.torsion_order})`);
    await loadBundles();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Artin-Mumford Brauer Torsion Shield (Cap 305)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Brauer group 2-torsion invariant &amp; conic bundle non-rationality.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={bundleId}
          onChange={(e) => setBundleId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Bundle ID"
        />
        <input
          value={torsionOrder}
          onChange={(e) => setTorsionOrder(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Order"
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
            <span>order={b.torsion_order} | H3={b.h3_z_torsion}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
