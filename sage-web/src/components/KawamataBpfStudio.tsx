"use client";

import React, { useEffect, useState } from "react";

interface BpfDivisor {
  divisor_id: string;
  multiple_m: number;
  nef_and_big: boolean;
  semi_ample: boolean;
}

export default function KawamataBpfStudio() {
  const [divisors, setDivisors] = useState<BpfDivisor[]>([]);
  const [divisorId, setDivisorId] = useState("bpf-nef-6fold");
  const [multipleM, setMultipleM] = useState("12");
  const [result, setResult] = useState<string>("");

  const loadDivisors = async () => {
    const res = await fetch("/api/kawamata-bpf/divisors");
    if (res.ok) {
      const data = await res.json();
      setDivisors(data.divisors || []);
    }
  };

  useEffect(() => {
    loadDivisors();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/kawamata-bpf/evaluate-bpf", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        divisor_id: divisorId,
        multiple_m: parseInt(multipleM, 10) || 6,
        nef_and_big: true,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (m=${data.multiple_m})`);
    await loadDivisors();
  };

  return (
    <div className="rounded-xl border border-violet-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-violet-300">
        Kawamata Basepoint-Free Firewall (Cap 298)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Nef &amp; big divisor semi-ampleness and Shokurov non-vanishing.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={divisorId}
          onChange={(e) => setDivisorId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Divisor ID"
        />
        <input
          value={multipleM}
          onChange={(e) => setMultipleM(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="m"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-violet-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-violet-500"
        >
          Verify BPF
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-violet-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {divisors.map((d) => (
          <div key={d.divisor_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{d.divisor_id}</span>
            <span>m={d.multiple_m} | semi_ample={String(d.semi_ample)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
