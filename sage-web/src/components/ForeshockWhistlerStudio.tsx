"use client";

import React, { useEffect, useState } from "react";

interface ForeshockNode {
  node_id: string;
  wave_mode: string;
  frequency_hz: number;
  whistler_gw: number;
  active: boolean;
}

export default function ForeshockWhistlerStudio() {
  const [nodes, setNodes] = useState<ForeshockNode[]>([]);
  const [nodeId, setNodeId] = useState("foreshock-whistler-02");
  const [freq, setFreq] = useState("1.0");
  const [result, setResult] = useState<string>("");

  const loadNodes = async () => {
    const res = await fetch("/api/planetary-foreshock/nodes");
    if (res.ok) {
      const data = await res.json();
      setNodes(data.nodes || []);
    }
  };

  useEffect(() => {
    loadNodes();
  }, []);

  const handleHarvest = async () => {
    const res = await fetch("/api/planetary-foreshock/harvest-whistler-power", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        node_id: nodeId,
        frequency_hz: parseFloat(freq) || 1.0,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.whistler_gw} GW)`);
    await loadNodes();
  };

  return (
    <div className="rounded-xl border border-amber-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-amber-300">
        Planetary Foreshock Whistler Supergrid (13.300 GW)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        ULF &amp; whistler-mode wave-particle energy harvesting upstream of bow shock.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={nodeId}
          onChange={(e) => setNodeId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Node ID"
        />
        <input
          value={freq}
          onChange={(e) => setFreq(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Hz"
        />
        <button
          onClick={handleHarvest}
          className="rounded bg-amber-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-amber-500"
        >
          Harvest Whistler
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-amber-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {nodes.map((n) => (
          <div key={n.node_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{n.node_id}</span>
            <span>f={n.frequency_hz} Hz | {n.whistler_gw} GW</span>
          </div>
        ))}
      </div>
    </div>
  );
}
