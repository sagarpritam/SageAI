"use client";

import React, { useEffect, useState } from "react";

interface BowWaveNode {
  node_id: string;
  lism_sector: string;
  draping_nt: number;
  bowwave_gw: number;
  active: boolean;
}

export default function InterstellarBowWaveStudio() {
  const [nodes, setNodes] = useState<BowWaveNode[]>([]);
  const [nodeId, setNodeId] = useState("bowwave-lism-apex-01");
  const [drapingNt, setDrapingNt] = useState("0.45");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-bowwave/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-bowwave/harvest-bowwave-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        draping_nt: parseFloat(drapingNt) || 0.45,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.bowwave_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Interstellar Bow Wave Supergrid (13.600 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        LISM bow-wave compression &amp; interstellar magnetic draping harvesting.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={drapingNt}
          onChange={(e) => setDrapingNt(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="nT"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Bow Wave
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>B={n.draping_nt} nT | {n.bowwave_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
