"use client";

import React, { useEffect, useState } from "react";

interface CubicFourfold {
  fourfold_id: string;
  discriminant_d: number;
  k3_associated: boolean;
}

export default function AddingtonThomasStudio() {
  const [fourfolds, setFourfolds] = useState<CubicFourfold[]>([]);
  const [fourfoldId, setFourfoldId] = useState("cubic-d42");
  const [discriminantD, setDiscriminantD] = useState("42");
  const [result, setResult] = useState<string>("");

  const loadFourfolds = async () => {
    const res = await fetch("/api/addington-thomas/fourfolds");
    if (res.ok) {
      const data = await res.json();
      setFourfolds(data.fourfolds || []);
    }
  };

  useEffect(() => {
    loadFourfolds();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/addington-thomas/evaluate-k3", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        fourfold_id: fourfoldId,
        discriminant_d: parseInt(discriminantD, 10) || 14,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (d=${data.discriminant_d})`);
    await loadFourfolds();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Addington-Thomas Cubic Fourfold Barrier (Cap 312)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        K3-category &amp; Hodge-theoretic rationality barrier for cubic fourfolds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={fourfoldId}
          onChange={(e) => setFourfoldId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Fourfold ID"
        />
        <input
          value={discriminantD}
          onChange={(e) => setDiscriminantD(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="d"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify K3
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {fourfolds.map((f) => (
          <div key={f.fourfold_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.fourfold_id}</span>
            <span>d={f.discriminant_d} | k3={String(f.k3_associated)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
