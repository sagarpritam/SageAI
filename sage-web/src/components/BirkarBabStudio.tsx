"use client";

import React, { useEffect, useState } from "react";

interface FanoFamily {
  family_id: string;
  dimension: number;
  epsilon_lc: number;
  complement_degree: number;
  bounded: boolean;
}

export default function BirkarBabStudio() {
  const [families, setFamilies] = useState<FanoFamily[]>([]);
  const [familyId, setFamilyId] = useState("fano-3fold-bab");
  const [epsilonLc, setEpsilonLc] = useState("0.25");
  const [result, setResult] = useState<string>("");

  const loadFamilies = async () => {
    const res = await fetch("/api/birkar-bab/families");
    if (res.ok) {
      const data = await res.json();
      setFamilies(data.families || []);
    }
  };

  useEffect(() => {
    loadFamilies();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/birkar-bab/evaluate-bab", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        family_id: familyId,
        epsilon_lc: parseFloat(epsilonLc) || 0.25,
        dimension: 3,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (deg=${data.complement_degree})`);
    await loadFamilies();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Birkar BAB Boundedness Shield (Cap 293)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Boundedness of Fano varieties &amp; effective complement degree verification.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={familyId}
          onChange={(e) => setFamilyId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Family ID"
        />
        <input
          value={epsilonLc}
          onChange={(e) => setEpsilonLc(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="eps_lc"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Evaluate BAB
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {families.map((f) => (
          <div key={f.family_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.family_id}</span>
            <span>eps={f.epsilon_lc} | deg={f.complement_degree}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
