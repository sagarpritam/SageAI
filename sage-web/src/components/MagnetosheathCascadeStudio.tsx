"use client";

import React, { useEffect, useState } from "react";

interface MagnetosheathNode {
  node_id: string;
  sector: string;
  alfvenic_mach: number;
  cascade_gw: number;
  active: boolean;
}

export default function MagnetosheathCascadeStudio() {
  const [nodes, setNodes] = useState<MagnetosheathNode[]>([]);
  const [nodeId, setNodeId] = useState("sheath-subsolar-01");
  const [mach, setMach] = useState("5.5");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-magnetosheath/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-magnetosheath/harvest-cascade-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        alfvenic_mach: parseFloat(mach) || 5.5,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.cascade_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Magnetosheath Cascade Supergrid (13.100 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Kinetic-scale Alfvénic &amp; mirror-mode turbulence harvesting.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={mach}
          onChange={(e) => setMach(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Mach"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Cascade
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>M_A={n.alfvenic_mach} | {n.cascade_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
