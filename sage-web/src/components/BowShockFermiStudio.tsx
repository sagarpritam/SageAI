"use client";

import React, { useEffect, useState } from "react";

interface BowShockNode {
  node_id: string;
  regime: string;
  compression_ratio: number;
  fermi_gw: number;
  active: boolean;
}

export default function BowShockFermiStudio() {
  const [nodes, setNodes] = useState<BowShockNode[]>([]);
  const [nodeId, setNodeId] = useState("bowshock-quasi-par-01");
  const [ratio, setRatio] = useState("3.8");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-bowshock/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-bowshock/harvest-fermi-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        compression_ratio: parseFloat(ratio) || 3.8,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.fermi_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Bow Shock Fermi Supergrid (13.200 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Quasi-parallel &amp; quasi-perpendicular shock-drift ion acceleration.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={ratio}
          onChange={(e) => setRatio(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Ratio"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Fermi
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>r={n.compression_ratio} | {n.fermi_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
