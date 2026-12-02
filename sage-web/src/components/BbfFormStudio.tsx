"use client";

import React, { useEffect, useState } from "react";

interface BbfForm {
  form_id: string;
  fujiki_constant: number;
  signature_pos: number;
  bbf_nondegenerate: boolean;
}

export default function BbfFormStudio() {
  const [forms, setForms] = useState<BbfForm[]>([]);
  const [formId, setFormId] = useState("bbf-og6");
  const [fujiki, setFujiki] = useState("60");
  const [result, setResult] = useState<string>("");

  const loadForms = async () => {
    const res = await fetch("/api/bbf-form/forms");
    if (res.ok) {
      const data = await res.json();
      setForms(data.forms || []);
    }
  };

  useEffect(() => {
    loadForms();
  }, []);

  const handleEvaluate = async () => {
    const res = await fetch("/api/bbf-form/evaluate-bbf", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        form_id: formId,
        fujiki_constant: parseInt(fujiki, 10) || 3,
      }),
    });
    const data = await res.json();
    setResult(`${data.status} (c=${data.fujiki_constant})`);
    await loadForms();
  };

  return (
    <div className="rounded-xl border border-cyan-500/30 bg-slate-900/80 p-5 text-slate-100">
      <h3 className="text-lg font-semibold text-cyan-300">
        Beauville-Bogomolov-Fujiki Form Barrier (Cap 318)
      </h3>
      <p className="mt-1 text-xs text-slate-400">
        BBF quadratic form &amp; Fujiki constant non-degeneracy verification.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <input
          value={formId}
          onChange={(e) => setFormId(e.target.value)}
          className="rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Form ID"
        />
        <input
          value={fujiki}
          onChange={(e) => setFujiki(e.target.value)}
          className="w-24 rounded bg-slate-800 px-3 py-1.5 text-sm text-slate-100 border border-slate-700"
          placeholder="Fujiki c"
        />
        <button
          onClick={handleEvaluate}
          className="rounded bg-cyan-600 px-4 py-1.5 text-sm font-medium text-white hover:bg-cyan-500"
        >
          Verify BBF
        </button>
      </div>
      {result && <div className="mt-3 text-xs text-cyan-300">{result}</div>}
      <div className="mt-4 space-y-1 text-xs text-slate-300">
        {forms.map((f) => (
          <div key={f.form_id} className="flex justify-between rounded bg-slate-800/60 px-3 py-1.5">
            <span>{f.form_id}</span>
            <span>c={f.fujiki_constant} | sig+=3</span>
          </div>
        ))}
      </div>
    </div>
  );
}
