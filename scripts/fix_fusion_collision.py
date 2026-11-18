import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. State definition
target_state = "const [fusionReceipt, setFusionReceipt] = useState<FusionClearingReceipt | null>(null);"
replace_state = "const [fusionFuelReceipt, setFusionFuelReceipt] = useState<FusionClearingReceipt | null>(null);"

# 2. Handler
target_handler = """      if (res.ok) {
        const data: FusionClearingReceipt = await res.json();
        setFusionReceipt(data);
      }"""
replace_handler = """      if (res.ok) {
        const data: FusionClearingReceipt = await res.json();
        setFusionFuelReceipt(data);
      }"""

# 3. Receipt banner
target_banner = """          {/* Receipt Banner */}
          {fusionReceipt && (
            <div
              data-testid="fusion-fuel-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Fusion Fuel Settlement Receipt: {fusionReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Custodial Vault: <span className="font-mono text-amber-300 font-bold">{fusionReceipt.vault_name}</span> | Deuterium Allocated: <span className="font-mono text-cyan-300 font-bold">{fusionReceipt.deuterium_kg_allocated} kg</span> | Helium-3 Allocated: <span className="font-mono text-pink-300 font-bold">{fusionReceipt.helium3_kg_allocated} kg</span> | Cleared: <span className="font-mono text-emerald-300 font-bold">${(fusionReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical cryogenic magnetic suspension confirmed; physical molecular assay validated under Basel III Extra-Planetary Sovereign Fuel Accord.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {fusionReceipt.status}
              </span>
            </div>
          )}"""

replace_banner = """          {/* Receipt Banner */}
          {fusionFuelReceipt && (
            <div
              data-testid="fusion-fuel-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Fusion Fuel Settlement Receipt: {fusionFuelReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Custodial Vault: <span className="font-mono text-amber-300 font-bold">{fusionFuelReceipt.vault_name}</span> | Deuterium Allocated: <span className="font-mono text-cyan-300 font-bold">{fusionFuelReceipt.deuterium_kg_allocated} kg</span> | Helium-3 Allocated: <span className="font-mono text-pink-300 font-bold">{fusionFuelReceipt.helium3_kg_allocated} kg</span> | Cleared: <span className="font-mono text-emerald-300 font-bold">${(fusionFuelReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical cryogenic magnetic suspension confirmed; physical molecular assay validated under Basel III Extra-Planetary Sovereign Fuel Accord.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {fusionFuelReceipt.status}
              </span>
            </div>
          )}"""

assert target_state in content, "target_state not found"
assert target_handler in content, "target_handler not found"
assert target_banner in content, "target_banner not found"

content = content.replace(target_state, replace_state, 1)
content = content.replace(target_handler, replace_handler, 1)
content = content.replace(target_banner, replace_banner, 1)

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed fusionReceipt collision in GlobalScaleSyndicateStudio.tsx successfully!")
