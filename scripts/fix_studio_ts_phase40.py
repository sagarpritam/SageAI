from pathlib import Path

p = Path("sage-web/src/components/GlobalScaleSyndicateStudio.tsx")
c = p.read_text(encoding="utf-8")

c = c.replace(
    "const [tachyonReceipt, setTachyonReceipt] = useState<TachyonEntropyQuenchReceipt | null>(null);",
    "const [antiEntropyReceipt, setAntiEntropyReceipt] = useState<TachyonEntropyQuenchReceipt | null>(null);"
)

c = c.replace(
    "        const data: TachyonEntropyQuenchReceipt = await res.json();\n        setTachyonReceipt(data);",
    "        const data: TachyonEntropyQuenchReceipt = await res.json();\n        setAntiEntropyReceipt(data);"
)

c = c.replace(
    "{tachyonReceipt && (\n            <div data-testid=\"tachyon-shield-receipt\" className=\"p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-center justify-between text-xs font-mono text-amber-300\">\n              <div className=\"flex items-center gap-2\">\n                <CheckCircle2 className=\"w-4 h-4 text-amber-400\" />\n                <span>\n                  Decoherence Quenched: {tachyonReceipt.event_id} — {tachyonReceipt.sector_id} (ΔS: {tachyonReceipt.delta_entropy_j_k.toExponential(1)} J/K @ {tachyonReceipt.decoherence_quenched_pct}% Suppression)\n                </span>\n              </div>\n              <span className=\"text-slate-400\">{tachyonReceipt.timestamp}</span>\n            </div>\n          )}",
    "{antiEntropyReceipt && (\n            <div data-testid=\"tachyon-shield-receipt\" className=\"p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-center justify-between text-xs font-mono text-amber-300\">\n              <div className=\"flex items-center gap-2\">\n                <CheckCircle2 className=\"w-4 h-4 text-amber-400\" />\n                <span>\n                  Decoherence Quenched: {antiEntropyReceipt.event_id} — {antiEntropyReceipt.sector_id} (ΔS: {antiEntropyReceipt.delta_entropy_j_k.toExponential(1)} J/K @ {antiEntropyReceipt.decoherence_quenched_pct}% Suppression)\n                </span>\n              </div>\n              <span className=\"text-slate-400\">{antiEntropyReceipt.timestamp}</span>\n            </div>\n          )}"
)

c = c.replace(
    "<Coins className=\"w-4 h-4\" />",
    "<DollarSign className=\"w-4 h-4\" />"
)

p.write_text(c, encoding="utf-8")
print("Fix applied successfully!")
