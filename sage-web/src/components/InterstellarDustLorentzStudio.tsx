"use client";

import React, { useEffect, useState } from "react";

interface DustLorentzNode {
  node_id: string;
  grain_regime: string;
  charge_to_mass: number;
  lorentz_gw: number;
  active: boolean;
}

export default function InterstellarDustLorentzStudio() {
  const [nodes, setNodes] = useState<DustLorentzNode[]>([]);
  const [nodeId, setNodeId] = useState("dust-lorentz-01");
  const [qOverM, setQOverM] = useState("1.85");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-dust-lorentz/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-dust-lorentz/harvest-lorentz-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        charge_to_mass: parseFloat(qOverM) || 1.85,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.lorentz_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Interstellar Dust Lorentz Supergrid (13.800 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Charged interstellar dust grain Lorentz-force momentum harvesting.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={qOverM}
          onChange={(e) => setQOverM(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="q/m"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Lorentz
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>q/m={n.charge_to_mass} | {n.lorentz_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
