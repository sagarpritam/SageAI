"use client";

import React, { useEffect, useState } from "react";

interface JacobianRecord {
  jacobian_id: string;
  h21_dimension: number;
  theta_singularity_dim: number;
  non_rational_cubic: boolean;
}

export default function ClemensGriffithsStudio() {
  const [jacobians, setJacobians] = useState<JacobianRecord[]>([]);
  const [jacobianId, setJacobianId] = useState("cubic-3fold-j5");
  const [h21Dim, setH21Dim] = useState("5");
  const [result, setResult] = useState<string>("");

  const loadJacobians = async () => {
    const res = await fetch("/api/clemens-griffiths/jacobians");
    if (res.ok) {
      const data = await res.json();
      setJacobians(data.jacobians || []);
    }
  };

  useEffect(() => {
    loadJacobians();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/clemens-griffiths/evaluate-jacobian", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        jacobian_id: jacobianId,
        h21_dimension: parseInt(h21Dim, 10) || 5,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (h21=${data.h21_dimension})`);
    await loadJacobians();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Clemens-Griffiths Jacobian Firewall (Cap 304)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Intermediate Jacobian &amp; cubic 3-fold theta-divisor singularity invariant.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={jacobianId}
          onChange={(e) => setJacobianId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Jacobian ID"
        />
        <input
          value={h21Dim}
          onChange={(e) => setH21Dim(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="h21"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Seal Jacobian
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {jacobians.map((j) => (
          <div key={j.jacobian_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{j.jacobian_id}</span>
            <span>h21={j.h21_dimension} | sealed={String(j.non_rational_cubic)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
