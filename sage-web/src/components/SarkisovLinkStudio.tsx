"use client";

import React, { useEffect, useState } from "react";

interface SarkisovLink {
  link_id: string;
  link_type: string;
  degree_drop: number;
  factorized: boolean;
}

export default function SarkisovLinkStudio() {
  const [links, setLinks] = useState<SarkisovLink[]>([]);
  const [linkId, setLinkId] = useState("sarkisov-type-iv");
  const [linkType, setLinkType] = useState("Type_IV");
  const [result, setResult] = useState<string>("");

  const loadLinks = async () => {
    const res = await fetch("/api/sarkisov-link/links");
    if (res.ok) {
      const data = await res.json();
      setLinks(data.links || []);
    }
  };

  useEffect(() => {
    loadLinks();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/sarkisov-link/evaluate-link", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        link_id: linkId,
        link_type: linkType,
        degree_drop: 2,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (${data.link_type})`);
    await loadLinks();
  };

  return (
    <div className="rounded-xl border border-emerald-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-emerald-300">
        Sarkisov Link Factorization Shield (Cap 302)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        Elementary Sarkisov links (Types I–IV) for Mori fiber spaces.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={linkId}
          onChange={(e) => setLinkId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Link ID"
        />
        <input
          value={linkType}
          onChange={(e) => setLinkType(e.target.value)}
          className="w-28 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Type"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-emerald-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-emerald-500"
        >
          Factorize Link
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-emerald-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {links.map((l) => (
          <div key={l.link_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{l.link_id}</span>
            <span>{l.link_type} | drop={l.degree_drop}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
