"use client";

import React, { useEffect, useState } from "react";

interface NoncommutativeK3 {
  category_id: string;
  serre_dim: number;
  stability_exists: boolean;
}

export default function PpzK3Studio() {
  const [categories, setCategories] = useState<NoncommutativeK3[]>([]);
  const [categoryId, setCategoryId] = useState("ppz-gm-5fold");
  const [serreDim, setSerreDim] = useState("2");
  const [result, setResult] = useState<string>("");

  const loadCategories = async () => {
    const res = await fetch("/api/ppz-k3/categories");
    if (res.ok) {
      const data = await res.json();
      setCategories(data.categories || []);
    }
  };

  useEffect(() => {
    loadCategories();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/ppz-k3/evaluate-category", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        category_id: categoryId,
        serre_dim: parseInt(serreDim, 10) || 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (serre=${data.serre_dim})`);
    await loadCategories();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Perry-Pertusi-Zhao K3 Category Barrier (Cap 315)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Stability conditions on noncommutative K3 surfaces &amp; GM fourfolds.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={categoryId}
          onChange={(e) => setCategoryId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Category ID"
        />
        <input
          value={serreDim}
          onChange={(e) => setSerreDim(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Serre"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify K3 Cat
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {categories.map((c) => (
          <div key={c.category_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{c.category_id}</span>
            <span>serre={c.serre_dim} | exists={String(c.stability_exists)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
