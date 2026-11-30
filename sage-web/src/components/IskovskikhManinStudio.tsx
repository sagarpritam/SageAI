"use client";

import React, { useEffect, useState } from "react";

interface QuarticRecord {
  quartic_id: string;
  degree: number;
  birational_aut_finite: boolean;
  non_rational: boolean;
}

function IskovskikhManinStudio() {
  const [quartics, setQuartics] = useState<QuarticRecord[]>([]);
  const [quarticId, setQuarticId] = useState("quartic-3fold-new");
  const [degree, setDegree] = useState("4");
  const [result, setResult] = useState<string>("");

  const loadQuartics = async () => {
    const res = await fetch("/api/iskovskikh-manin/quartics");
    if (res.ok) {
      const data = await res.json();
      setQuartics(data.quartics || []);
    }
  };

  useEffect(() => {
    loadQuartics();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/iskovskikh-manin/evaluate-quartic", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        quartic_id: quarticId,
        degree: parseInt(degree, 10) || 4,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (deg=${data.degree})`);
    await loadQuartics();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Iskovskikh-Manin Quartic Barrier (Cap 303)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Birational automorphism finiteness &amp; smooth quartic 3-fold non-rationality.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={quarticId}
          onChange={(e) => setQuarticId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Quartic ID"
        />
        <input
          value={degree}
          onChange={(e) => setDegree(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Degree"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify Non-Rational
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {quartics.map((q) => (
          <div key={q.quartic_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{q.quartic_id}</span>
            <span>deg={q.degree} | non_rat={String(q.non_rational)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

export { IskovskikhManinStudio };
export default IskovskikhManinStudio;
