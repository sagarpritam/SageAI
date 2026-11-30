"use client";

import React, { useEffect, useState } from "react";

interface MmpRun {
  run_id: string;
  pair_type: string;
  flips_count: number;
  canonical_ring_fg: boolean;
  terminated: boolean;
}

export default function BchmMmpStudio() {
  const [runs, setRuns] = useState<MmpRun[]>([]);
  const [runId, setRunId] = useState("bchm-klt-5fold");
  const [flipsCount, setFlipsCount] = useState("7");
  const [result, setResult] = useState<string>("");

  const loadRuns = async () => {
    const res = await fetch("/api/bchm-mmp/runs");
    if (res.ok) {
      const data = await res.json();
      setRuns(data.runs || []);
    }
  };

  useEffect(() => {
    loadRuns();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/bchm-mmp/evaluate-mmp", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        run_id: runId,
        pair_type: "klt_general_type",
        flips_count: parseInt(flipsCount, 10) || 7,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (fg=${data.canonical_ring_fg})`);
    await loadRuns();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        BCHM Minimal Model Firewall (Cap 295)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Birkar-Cascini-Hacon-McKernan finite generation &amp; flip termination.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={runId}
          onChange={(e) => setRunId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Run ID"
        />
        <input
          value={flipsCount}
          onChange={(e) => setFlipsCount(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Flips"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Run MMP
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {runs.map((r) => (
          <div key={r.run_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{r.run_id}</span>
            <span>flips={r.flips_count} | fg={String(r.canonical_ring_fg)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
