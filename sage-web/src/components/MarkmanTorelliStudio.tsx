"use client";

import React, { useEffect, useState } from "react";

interface MonodromyOrbit {
  orbit_id: string;
  monodromy_group: string;
  torelli_holds: boolean;
}

export default function MarkmanTorelliStudio() {
  const [orbits, setOrbits] = useState<MonodromyOrbit[]>([]);
  const [orbitId, setOrbitId] = useState("markman-og6");
  const [group, setGroup] = useState("O+(Lambda_OG6)");
  const [result, setResult] = useState<string>("");

  const loadOrbits = async () => {
    const res = await fetch("/api/markman-torelli/orbits");
    if (res.ok) {
      const data = await res.json();
      setOrbits(data.orbits || []);
    }
  };

  useEffect(() => {
    loadOrbits();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/markman-torelli/evaluate-torelli", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        orbit_id: orbitId,
        monodromy_group: group,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.monodromy_group})`);
    await loadOrbits();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Markman Monodromy Torelli Firewall (Cap 319)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Monodromy group &amp; Hodge-theoretic Torelli theorem verification.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={orbitId}
          onChange={(e) => setOrbitId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Orbit ID"
        />
        <input
          value={group}
          onChange={(e) => setGroup(e.target.value)}
          className="w-36 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Monodromy"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Seal Torelli
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {orbits.map((o) => (
          <div key={o.orbit_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{o.orbit_id}</span>
            <span>{o.monodromy_group}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
