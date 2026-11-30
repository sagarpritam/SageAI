"use client";

import React, { useEffect, useState } from "react";

interface PagodaFlop {
  flop_id: string;
  width_k: number;
  terminal_index: number;
  flop_resolved: boolean;
}

export default function ReidPagodaStudio() {
  const [flops, setFlops] = useState<PagodaFlop[]>([]);
  const [flopId, setFlopId] = useState("pagoda-k4");
  const [widthK, setWidthK] = useState("4");
  const [result, setResult] = useState<string>("");

  const loadFlops = async () => {
    const res = await fetch("/api/reid-pagoda/flops");
    if (res.ok) {
      const data = await res.json();
      setFlops(data.flops || []);
    }
  };

  useEffect(() => {
    loadFlops();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/reid-pagoda/evaluate-flop", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        flop_id: flopId,
        width_k: parseInt(widthK, 10) || 1,
        terminal_index: 1,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (k=${data.width_k})`);
    await loadFlops();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Reid Pagoda Flop Barrier (Cap 300)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        3-fold terminal singularity classification &amp; pagoda flop resolution.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={flopId}
          onChange={(e) => setFlopId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Flop ID"
        />
        <input
          value={widthK}
          onChange={(e) => setWidthK(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Width k"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Resolve Flop
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {flops.map((f) => (
          <div key={f.flop_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.flop_id}</span>
            <span>k={f.width_k} | idx={f.terminal_index}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
