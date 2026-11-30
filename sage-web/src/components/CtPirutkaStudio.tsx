"use client";

import React, { useEffect, useState } from "react";

interface UnramifiedFamily {
  family_id: string;
  cohomology_degree: number;
  unramified_obstruction: boolean;
  specialization_valid: boolean;
}

export default function CtPirutkaStudio() {
  const [families, setFamilies] = useState<UnramifiedFamily[]>([]);
  const [familyId, setFamilyId] = useState("ct-pirutka-deg3");
  const [degree, setDegree] = useState("3");
  const [result, setResult] = useState<string>("");

  const loadFamilies = async () => {
    const res = await fetch("/api/ct-pirutka/families");
    if (res.ok) {
      const data = await res.json();
      setFamilies(data.families || []);
    }
  };

  useEffect(() => {
    loadFamilies();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/ct-pirutka/evaluate-unramified", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        family_id: familyId,
        cohomology_degree: parseInt(degree, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (deg=${data.cohomology_degree})`);
    await loadFamilies();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Colliot-Thélène-Pirutka Unramified Firewall (Cap 307)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Unramified cohomology specialization &amp; Chow group obstruction.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={familyId}
          onChange={(e) => setFamilyId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Family ID"
        />
        <input
          value={degree}
          onChange={(e) => setDegree(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Deg"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Seal Unramified
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {families.map((f) => (
          <div key={f.family_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.family_id}</span>
            <span>deg={f.cohomology_degree} | sealed={String(f.unramified_obstruction)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
