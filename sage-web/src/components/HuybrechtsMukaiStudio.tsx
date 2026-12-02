"use client";

import React, { useEffect, useState } from "react";

interface MukaiSurface {
  surface_id: string;
  rank: number;
  hodge_isometry: boolean;
}

export default function HuybrechtsMukaiStudio() {
  const [surfaces, setSurfaces] = useState<MukaiSurface[]>([]);
  const [surfaceId, setSurfaceId] = useState("mukai-k3-elliptic");
  const [rank, setRank] = useState("24");
  const [result, setResult] = useState<string>("");

  const loadSurfaces = async () => {
    const res = await fetch("/api/huybrechts-mukai/surfaces");
    if (res.ok) {
      const data = await res.json();
      setSurfaces(data.surfaces || []);
    }
  };

  useEffect(() => {
    loadSurfaces();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/huybrechts-mukai/evaluate-mukai", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        surface_id: surfaceId,
        rank: parseInt(rank, 10) || 24,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (rank=${data.rank})`);
    await loadSurfaces();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Huybrechts Mukai Lattice Barrier (Cap 321)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Mukai lattice rank-24 &amp; derived equivalence of K3 surfaces.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={surfaceId}
          onChange={(e) => setSurfaceId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Surface ID"
        />
        <input
          value={rank}
          onChange={(e) => setRank(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Rank"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify Mukai
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {surfaces.map((s) => (
          <div key={s.surface_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{s.surface_id}</span>
            <span>rank={s.rank} | iso={String(s.hodge_isometry)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
