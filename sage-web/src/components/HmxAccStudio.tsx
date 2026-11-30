"use client";

import React, { useEffect, useState } from "react";

interface LctChain {
  chain_id: string;
  dimension: number;
  lct_value: number;
  acc_satisfied: boolean;
  stabilized_step: number;
}

export default function HmxAccStudio() {
  const [chains, setChains] = useState<LctChain[]>([]);
  const [chainId, setChainId] = useState("lct-chain-3d-new");
  const [lctValue, setLctValue] = useState("0.75");
  const [result, setResult] = useState<string>("");

  const loadChains = async () => {
    const res = await fetch("/api/hmx-acc/chains");
    if (res.ok) {
      const data = await res.json();
      setChains(data.chains || []);
    }
  };

  useEffect(() => {
    loadChains();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/hmx-acc/evaluate-acc", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        chain_id: chainId,
        dimension: 3,
        lct_value: parseFloat(lctValue) || 0.75,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (step=${data.stabilized_step})`);
    await loadChains();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        HMX ACC for LCT Barrier (Cap 294)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Hacon-McKernan-Xu ascending chain condition for log canonical thresholds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={chainId}
          onChange={(e) => setChainId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Chain ID"
        />
        <input
          value={lctValue}
          onChange={(e) => setLctValue(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="LCT"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify ACC
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {chains.map((c) => (
          <div key={c.chain_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{c.chain_id}</span>
            <span>lct={c.lct_value} | step={c.stabilized_step}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
