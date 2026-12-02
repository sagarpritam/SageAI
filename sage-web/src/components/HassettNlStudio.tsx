"use client";

import React, { useEffect, useState } from "react";

interface NlDivisor {
  divisor_id: string;
  discriminant_d: number;
  admissible: boolean;
}

export default function HassettNlStudio() {
  const [divisors, setDivisors] = useState<NlDivisor[]>([]);
  const [divisorId, setDivisorId] = useState("hassett-C38");
  const [discriminantD, setDiscriminantD] = useState("38");
  const [result, setResult] = useState<string>("");

  const loadDivisors = async () => {
    const res = await fetch("/api/hassett-nl/divisors");
    if (res.ok) {
      const data = await res.json();
      setDivisors(data.divisors || []);
    }
  };

  useEffect(() => {
    loadDivisors();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/hassett-nl/evaluate-divisor", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        divisor_id: divisorId,
        discriminant_d: parseInt(discriminantD, 10) || 14,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (d=${data.discriminant_d})`);
    await loadDivisors();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Hassett Noether-Lefschetz Divisor Firewall (Cap 313)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Noether-Lefschetz divisor C_d &amp; special cubic fourfold admissibility.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={divisorId}
          onChange={(e) => setDivisorId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Divisor ID"
        />
        <input
          value={discriminantD}
          onChange={(e) => setDiscriminantD(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="d"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Verify C_d
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {divisors.map((d) => (
          <div key={d.divisor_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{d.divisor_id}</span>
            <span>d={d.discriminant_d} | adm={String(d.admissible)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
