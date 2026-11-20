import os

# 1. Fix GlobalScaleSyndicateStudio.tsx
studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    studio_content = f.read()

# Replace states
old_states = """  // Phase LV States: BEC Superfluid Bus (Tab 161)
  const [becTelemetry] = useState<BecSuperfluidTelemetry | null>(null);
  const [becChannels] = useState<BecSuperfluidChannel[]>([]);
  const [modulatingBecFlow, setModulatingBecFlow] = useState<boolean>(false);
  const [becReceipt, setBecReceipt] = useState<BecSuperfluidModulationReceipt | null>(null);"""

new_states = """  // Phase LV States: BEC Superfluid Bus (Tab 161)
  const [becSuperfluidTelemetry] = useState<BecSuperfluidTelemetry | null>(null);
  const [becSuperfluidChannels] = useState<BecSuperfluidChannel[]>([]);
  const [modulatingBecFlow, setModulatingBecFlow] = useState<boolean>(false);
  const [becSuperfluidReceipt, setBecSuperfluidReceipt] = useState<BecSuperfluidModulationReceipt | null>(null);"""

if old_states in studio_content:
    studio_content = studio_content.replace(old_states, new_states, 1)
else:
    print("Warning: old_states not found in studio_content")

# Replace handler setBecReceipt
old_handler_code = """      if (res.ok) {
        const data: BecSuperfluidModulationReceipt = await res.json();
        setBecReceipt(data);
      }"""

new_handler_code = """      if (res.ok) {
        const data: BecSuperfluidModulationReceipt = await res.json();
        setBecSuperfluidReceipt(data);
      }"""

if old_handler_code in studio_content:
    studio_content = studio_content.replace(old_handler_code, new_handler_code, 1)
else:
    print("Warning: old_handler_code not found in studio_content")

# Replace tab panel references
old_tab_panel = """          {/* Receipt Banner */}
          {becReceipt && (
            <div data-testid="bec-superfluid-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Superfluid Flow Modulated: <strong className="text-white">{becReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{becReceipt.channel_id}</strong> | Velocity: <strong className="text-white">{becReceipt.superfluid_velocity_mm_s} mm/s</strong> | Condensate: <strong className="text-emerald-300">{becReceipt.condensate_fraction_pct}%</strong> | Throughput: <strong className="text-cyan-300">{becReceipt.optical_throughput_pbps} Pbps</strong> | Status: <strong className="text-cyan-300">{becReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{becReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{becTelemetry?.bus_id || "BEC-SUPERFLUID-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Condensate Density</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{becTelemetry?.condensate_density_cm3 || "1.85e14 atoms/cm³"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bogoliubov Sound Velocity</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{becTelemetry?.bogoliubov_sound_velocity_mm_s || 4.85} mm/s</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{becTelemetry?.optical_bus_throughput_pbps || 4600.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              BEC Superfluid Channels &amp; Sound Dispersion Dynamics
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Superfluid Mode</th>
                    <th className="py-2.5 px-3">Potential (nK)</th>
                    <th className="py-2.5 px-3">Sound Speed (mm/s)</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(becChannels.length > 0 ? becChannels : ["""

new_tab_panel = """          {/* Receipt Banner */}
          {becSuperfluidReceipt && (
            <div data-testid="bec-superfluid-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Superfluid Flow Modulated: <strong className="text-white">{becSuperfluidReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{becSuperfluidReceipt.channel_id}</strong> | Velocity: <strong className="text-white">{becSuperfluidReceipt.superfluid_velocity_mm_s} mm/s</strong> | Condensate: <strong className="text-emerald-300">{becSuperfluidReceipt.condensate_fraction_pct}%</strong> | Throughput: <strong className="text-cyan-300">{becSuperfluidReceipt.optical_throughput_pbps} Pbps</strong> | Status: <strong className="text-cyan-300">{becSuperfluidReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{becSuperfluidReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{becSuperfluidTelemetry?.bus_id || "BEC-SUPERFLUID-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Condensate Density</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{becSuperfluidTelemetry?.condensate_density_cm3 || "1.85e14 atoms/cm³"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bogoliubov Sound Velocity</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{becSuperfluidTelemetry?.bogoliubov_sound_velocity_mm_s || 4.85} mm/s</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{becSuperfluidTelemetry?.optical_bus_throughput_pbps || 4600.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              BEC Superfluid Channels &amp; Sound Dispersion Dynamics
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Superfluid Mode</th>
                    <th className="py-2.5 px-3">Potential (nK)</th>
                    <th className="py-2.5 px-3">Sound Speed (mm/s)</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(becSuperfluidChannels.length > 0 ? becSuperfluidChannels : ["""

if old_tab_panel in studio_content:
    studio_content = studio_content.replace(old_tab_panel, new_tab_panel, 1)
else:
    print("Warning: old_tab_panel not found in studio_content")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(studio_content)

print("Studio component collision resolved!")

# 2. Fix global-scale-syndicate.spec.ts
spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")
with open(spec_path, "r", encoding="utf-8") as f:
    spec_content = f.read()

old_spec_tab = """    // Switch to Tab 161: Bose-Einstein Condensate Phonon Superfluid Quantum Bus
    const becTab = page.locator('[data-testid="bec-superfluid-tab"]');
    await expect(becTab).toBeVisible();
    await becTab.click();"""

new_spec_tab = """    // Switch to Tab 161: Bose-Einstein Condensate Phonon Superfluid Quantum Bus
    const becSuperfluidTab = page.locator('[data-testid="bec-superfluid-tab"]');
    await expect(becSuperfluidTab).toBeVisible();
    await becSuperfluidTab.click();"""

if old_spec_tab in spec_content:
    spec_content = spec_content.replace(old_spec_tab, new_spec_tab, 1)
    with open(spec_path, "w", encoding="utf-8") as f:
        f.write(spec_content)
    print("Playwright spec collision resolved!")
else:
    print("Warning: old_spec_tab not found in spec_content")
