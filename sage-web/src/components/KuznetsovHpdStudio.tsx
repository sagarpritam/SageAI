"use client";

import React, { useEffect, useState } from "react";

interface HpdCategory {
  category_id: string;
  lefschetz_length: number;
  hpd_dual_exists: boolean;
}

export default function KuznetsovHpdStudio() {
  const [categories, setCategories] = useState<HpdCategory[]>([]);
  const [categoryId, setCategoryId] = useState("hpd-cubic-4fold-new");
  const [lefLength, setLefLength] = useState("4");
  const [result, setResult] = useState<string>("");

  const loadCategories = async () => {
    const res = await fetch("/api/kuznetsov-hpd/categories");
    if (res.ok) {
      const data = await res.json();
      setCategories(data.categories || []);
    }
  };

  useEffect(() => {
    loadCategories();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/kuznetsov-hpd/evaluate-hpd", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        category_id: categoryId,
        lefschetz_length: parseInt(lefLength, 10) || 3,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (len=${data.lefschetz_length})`);
    await loadCategories();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Kuznetsov HPD Shield (Cap 311)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Homological Projective Duality &amp; semiorthogonal decomposition.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={categoryId}
          onChange={(e) => setCategoryId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Category ID"
        />
        <input
          value={lefLength}
          onChange={(e) => setLefLength(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Length"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Verify HPD
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {categories.map((c) => (
          <div key={c.category_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{c.category_id}</span>
            <span>len={c.lefschetz_length} | dual={String(c.hpd_dual_exists)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
