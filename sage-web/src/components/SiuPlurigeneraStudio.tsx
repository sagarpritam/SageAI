"use client";

import React, { useEffect, useState } from "react";

interface PlurigeneraFamily {
  family_id: string;
  genus_order: number;
  plurigenus_value: number;
  deformation_invariant: boolean;
}

export default function SiuPlurigeneraStudio() {
  const [families, setFamilies] = useState<PlurigeneraFamily[]>([]);
  const [familyId, setFamilyId] = useState("siu-gen-type-m5");
  const [genusOrder, setGenusOrder] = useState("5");
  const [result, setResult] = useState<string>("");

  const loadFamilies = async () => {
    const res = await fetch("/api/siu-plurigenera/families");
    if (res.ok) {
      const data = await res.json();
      setFamilies(data.families || []);
    }
  };

  useEffect(() => {
    loadFamilies();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/siu-plurigenera/evaluate-plurigenera", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        family_id: familyId,
        genus_order: parseInt(genusOrder, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (P_m=${data.plurigenus_value})`);
    await loadFamilies();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Siu Invariance of Plurigenera Barrier (Cap 297)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Deformation invariance of plurigenera &amp; multiplier ideal extension.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={familyId}
          onChange={(e) => setFamilyId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Family ID"
        />
        <input
          value={genusOrder}
          onChange={(e) => setGenusOrder(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Order m"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify Invariance
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {families.map((f) => (
          <div key={f.family_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.family_id}</span>
            <span>m={f.genus_order} | P_m={f.plurigenus_value}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
