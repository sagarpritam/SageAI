"use client";

import React, { useEffect, useState } from "react";

interface HeliopauseNode {
  node_id: string;
  boundary_zone: string;
  ena_flux_kev: number;
  pickup_gw: number;
  active: boolean;
}

export default function HeliopausePickupStudio() {
  const [nodes, setNodes] = useState<HeliopauseNode[]>([]);
  const [nodeId, setNodeId] = useState("heliopause-nose-01");
  const [enaFlux, setEnaFlux] = useState("4.2");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-heliopause/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-heliopause/harvest-pickup-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        ena_flux_kev: parseFloat(enaFlux) || 4.2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.pickup_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Heliopause Pickup-Ion Supergrid (13.500 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Termination-shock &amp; heliosheath ENA / pickup-ion energy harvesting.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={enaFlux}
          onChange={(e) => setEnaFlux(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="keV"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Pickup
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>ENA={n.ena_flux_kev} keV | {n.pickup_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
