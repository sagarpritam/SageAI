import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXIV (Directives 70, 71, 72)
interfaces_to_add = """
// Directive 70: Gravitational Gradient Radar
interface GravitationalRadarPosture {
  system_id: string;
  status: string;
  interferometer_arm_length_km: number;
  strain_sensitivity_h_per_sqrt_hz: number;
  laser_wavelength_nm: number;
  mass_gradient_resolution_eotvos: number;
  tracked_stealth_mass_vectors: number;
  active_interferometer_constellations: number;
  inertial_navigation_drift_arcsec_yr: number;
  last_gradient_sweep_timestamp: string;
}

interface GravAperture {
  aperture_id: string;
  name: string;
  position: string;
  baseline_km: number;
  laser_power_w: number;
  strain_floor: number;
  status: string;
}

interface GravRadarReceipt {
  success: boolean;
  receipt_id: string;
  aperture_id: string;
  aperture_name: string;
  sector: string;
  mass_signatures_resolved: number;
  gradient_resolution_eotvos: number;
  status: string;
  timestamp: string;
}

// Directive 71: Micro-Pumped Hydro Energy Storage
interface MicroHydroTelemetry {
  grid_system_id: string;
  status: string;
  total_installed_capacity_mw: number;
  stored_energy_gwh: number;
  hydraulic_head_meters: number;
  round_trip_efficiency_pct: number;
  response_time_milliseconds: number;
  active_subterranean_caverns: number;
  datacenter_transient_buffer_pct: number;
  datacenter_pue: number;
  last_pumping_cycle_timestamp: string;
}

interface PhesCavern {
  facility_id: string;
  name: string;
  location: string;
  head_m: number;
  capacity_mw: number;
  storage_mwh: number;
  roundtrip_eff_pct: number;
  status: string;
}

interface MicroHydroReceipt {
  success: boolean;
  receipt_id: string;
  facility_id: string;
  facility_name: string;
  dispatch_mw: number;
  response_time_ms: number;
  status: string;
  timestamp: string;
}

// Directive 72: Sovereign Helium-3 Depository
interface Helium3DepositorySummary {
  depository_id: string;
  status: string;
  total_allocated_he3_kg: number;
  fusion_energy_equivalent_petajoules: number;
  depository_valuation_usd: number;
  cleared_fusion_futures_volume_usd: number;
  isotopic_purity_pct: number;
  lunar_mining_surface_concessions: number;
  participating_sovereign_fusion_grids: number;
  last_depository_audit_timestamp: string;
}

interface Helium3Vault {
  vault_id: string;
  name: string;
  location: string;
  allocated_kg: number;
  cryo_temp_k: number;
  canister_serial_count: number;
  audit_status: string;
  status: string;
}

interface Helium3ClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  he3_kg_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = "interface SovereignLithiumReceipt {\n  success: boolean;\n  receipt_id: string;\n  facility_id: string;\n  facility_name: string;\n  swap_amount_usd: number;\n  lithium_tons_allocated: number;\n  timestamp: string;\n  status: string;\n}"

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXIV interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_lithium_reserve"'
active_tab_replacement = """| "sovereign_lithium_reserve"
    | "gravitational_gradient_radar"
    | "micro_hydro_pumped_storage"
    | "sovereign_helium3_depository\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXIV
states_anchor = "const [lithiumReceipt, setLithiumReceipt] = useState<SovereignLithiumReceipt | null>(null);"
states_to_add = """
  // Tab 70: Gravitational Gradient Radar States
  const [gravRadarPosture, setGravRadarPosture] = useState<GravitationalRadarPosture | null>(null);
  const [gravApertures, setGravApertures] = useState<GravAperture[]>([]);
  const [sweepingGravAirspace, setSweepingGravAirspace] = useState<boolean>(false);
  const [gravRadarReceipt, setGravRadarReceipt] = useState<GravRadarReceipt | null>(null);

  // Tab 71: Micro Hydro Pumped Storage States
  const [hydroTelemetry, setHydroTelemetry] = useState<MicroHydroTelemetry | null>(null);
  const [hydroFacilities, setHydroFacilities] = useState<PhesCavern[]>([]);
  const [dispatchingHydroPower, setDispatchingHydroPower] = useState<boolean>(false);
  const [hydroReceipt, setHydroReceipt] = useState<MicroHydroReceipt | null>(null);

  // Tab 72: Sovereign Helium-3 Depository States
  const [he3Summary, setHe3Summary] = useState<Helium3DepositorySummary | null>(null);
  const [he3Vaults, setHe3Vaults] = useState<Helium3Vault[]>([]);
  const [settlingHe3Forward, setSettlingHe3Forward] = useState<boolean>(false);
  const [he3Receipt, setHe3Receipt] = useState<Helium3ClearingReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXIV states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (liDepRes.ok) {
        const data: LithiumDepot[] = await liDepRes.json();
        setLithiumDepots(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXIV Directives 70, 71, 72
      const [
        gravPosRes, gravApRes,
        hydTelRes, hydFacRes,
        he3SumRes, he3VltRes,
      ] = await Promise.all([
        fetch("/api/security/gravitational-gradient-radar/posture"),
        fetch("/api/security/gravitational-gradient-radar/apertures"),
        fetch("/api/infrastructure/micro-hydro-pumped-storage/telemetry"),
        fetch("/api/infrastructure/micro-hydro-pumped-storage/facilities"),
        fetch("/api/finance/sovereign-helium3-depository/summary"),
        fetch("/api/finance/sovereign-helium3-depository/vaults"),
      ]);
      if (gravPosRes && gravPosRes.ok) {
        const data: GravitationalRadarPosture = await gravPosRes.json();
        setGravRadarPosture(data);
      }
      if (gravApRes && gravApRes.ok) {
        const data: GravAperture[] = await gravApRes.json();
        setGravApertures(data);
      }
      if (hydTelRes && hydTelRes.ok) {
        const data: MicroHydroTelemetry = await hydTelRes.json();
        setHydroTelemetry(data);
      }
      if (hydFacRes && hydFacRes.ok) {
        const data: PhesCavern[] = await hydFacRes.json();
        setHydroFacilities(data);
      }
      if (he3SumRes && he3SumRes.ok) {
        const data: Helium3DepositorySummary = await he3SumRes.json();
        setHe3Summary(data);
      }
      if (he3VltRes && he3VltRes.ok) {
        const data: Helium3Vault[] = await he3VltRes.json();
        setHe3Vaults(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXIV data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXIV
handlers_anchor = """  // Action: Execute Sovereign Lithium Reserve Swap
  const handleExecuteLithiumSwap = async (facilityId: string = "lithium-depot-nevada-01", amountUsd: number = 150000000.0) => {
    setExecutingLithiumSwap(true);
    try {
      const res = await fetch("/api/finance/sovereign-lithium-reserve/execute-swap", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, swap_amount_usd: amountUsd }),
      });
      if (res.ok) {
        const data: SovereignLithiumReceipt = await res.json();
        setLithiumReceipt(data);
      }
    } catch (err) {
      console.error("Lithium reserve swap failed", err);
    } finally {
      setExecutingLithiumSwap(false);
    }
  };"""

handlers_to_add = """
  // Action: Sweep Gravitational Airspace
  const handleSweepGravitationalAirspace = async (apertureId: string = "grav-sat-lagrange-l1", sector: string = "Cislunar High-Mass Transit Vector") => {
    setSweepingGravAirspace(true);
    try {
      const res = await fetch("/api/security/gravitational-gradient-radar/sweep-airspace", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ aperture_id: apertureId, sector }),
      });
      if (res.ok) {
        const data: GravRadarReceipt = await res.json();
        setGravRadarReceipt(data);
      }
    } catch (err) {
      console.error("Gravitational sweep failed", err);
    } finally {
      setSweepingGravAirspace(false);
    }
  };

  // Action: Dispatch PHES Transient Power
  const handleDispatchPhesPower = async (facilityId: string = "phes-cavern-norway-01", dispatchMw: number = 300.0) => {
    setDispatchingHydroPower(true);
    try {
      const res = await fetch("/api/infrastructure/micro-hydro-pumped-storage/dispatch-power", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, dispatch_mw: dispatchMw }),
      });
      if (res.ok) {
        const data: MicroHydroReceipt = await res.json();
        setHydroReceipt(data);
      }
    } catch (err) {
      console.error("PHES dispatch failed", err);
    } finally {
      setDispatchingHydroPower(false);
    }
  };

  // Action: Settle Lunar Helium-3 Forward
  const handleSettleHe3Forward = async (vaultId: string = "he3-vault-shackleton-01", amountUsd: number = 100000000.0, he3Kg: number = 10.0) => {
    setSettlingHe3Forward(true);
    try {
      const res = await fetch("/api/finance/sovereign-helium3-depository/settle-forward", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, he3_kg_allocated: he3Kg }),
      });
      if (res.ok) {
        const data: Helium3ClearingReceipt = await res.json();
        setHe3Receipt(data);
      }
    } catch (err) {
      console.error("Helium-3 clearing failed", err);
    } finally {
      setSettlingHe3Forward(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXIV handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
          type="button"
          data-testid="sovereign-lithium-reserve-tab"
          onClick={() => setActiveTab("sovereign_lithium_reserve")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_lithium_reserve"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-emerald-400" />
          Sovereign Strategic Lithium Reserve Swap
        </button>"""

nav_to_add = """
        <button
          type="button"
          data-testid="gravitational-gradient-radar-tab"
          onClick={() => setActiveTab("gravitational_gradient_radar")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "gravitational_gradient_radar"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-violet-400" />
          Gravitational Gradient Active Radar Aperture
        </button>

        <button
          type="button"
          data-testid="micro-hydro-pumped-storage-tab"
          onClick={() => setActiveTab("micro_hydro_pumped_storage")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "micro_hydro_pumped_storage"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Activity className="w-4 h-4 text-cyan-400" />
          Micro-Pumped Hydro Energy Storage HyperGrid
        </button>

        <button
          type="button"
          data-testid="sovereign-helium3-depository-tab"
          onClick={() => setActiveTab("sovereign_helium3_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_helium3_depository"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-amber-400" />
          Sovereign Lunar Helium-3 Depository &amp; Clearing
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXIV navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 70, 71, 72
jsx_panels = """
      {/* TAB 70: Deep-Space Laser Interferometric Gravitational Gradient Radar */}
      {activeTab === "gravitational_gradient_radar" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-violet-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  DIRECTIVE 70: GRAVITATIONAL GRADIENT RADAR
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {gravRadarPosture?.status ?? "GRAVITATIONAL_INTERFEROMETRIC_SURVEILLANCE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-violet-400" />
                Deep-Space Laser Interferometric Gravitational Gradient Active Radar &amp; Inertial Navigation Aperture
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                100,000 km baseline space laser interferometer constellation sensing micro-arcsecond gravitational mass gradients and detecting stealth orbital micro-debris with 1.2e-21 strain sensitivity.
              </p>
            </div>

            <button
              type="button"
              data-testid="sweep-grav-btn"
              onClick={() => handleSweepGravitationalAirspace()}
              disabled={sweepingGravAirspace}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${sweepingGravAirspace ? "animate-spin" : ""}`} />
              {sweepingGravAirspace ? "Scanning Grav-Gradients..." : "Sweep Gravitational Airspace"}
            </button>
          </div>

          {/* Receipt Banner */}
          {gravRadarReceipt && (
            <div
              data-testid="grav-sweep-receipt"
              className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Gravitational Gradient Sweep Receipt: {gravRadarReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Aperture: <span className="font-mono text-violet-300 font-bold">{gravRadarReceipt.aperture_name}</span> | Sector: <span className="font-mono text-slate-200">{gravRadarReceipt.sector}</span> | Resolved Signatures: <span className="font-mono text-cyan-300 font-bold">{gravRadarReceipt.mass_signatures_resolved} Vectors</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Mass gradient resolution confirmed at {gravRadarReceipt.gradient_resolution_eotvos} Eötvös; zero inertial navigation drift detected.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                {gravRadarReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-violet-400" /> Interferometer Arm Baseline
              </span>
              <p className="text-2xl font-black text-violet-300 font-mono">
                {(gravRadarPosture?.interferometer_arm_length_km ?? 100000).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Laser Wavelength: {gravRadarPosture?.laser_wavelength_nm ?? 1064.0} nm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-cyan-400" /> Strain Sensitivity Floor
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                1.2e-21 h/√Hz
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Micro-Arcsec Inertial Precision
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-indigo-400" /> Mass Gradient Resolution
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {gravRadarPosture?.mass_gradient_resolution_eotvos ?? 0.0014} Eötvös
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {gravRadarPosture?.active_interferometer_constellations ?? 3} Active Constellations
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Tracked Stealth Vectors
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {gravRadarPosture?.tracked_stealth_mass_vectors ?? 64} Targets
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Drift: {gravRadarPosture?.inertial_navigation_drift_arcsec_yr ?? 0.0004} arcsec/yr
              </span>
            </div>
          </div>

          {/* Apertures Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-violet-400" />
                Deep-Space Laser Interferometric Apertures
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {gravApertures.length} Phase-Locked Spacecraft Apertures
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Aperture ID</th>
                    <th className="pb-3 px-3">Aperture Name</th>
                    <th className="pb-3 px-3">Orbital Position</th>
                    <th className="pb-3 px-3">Baseline</th>
                    <th className="pb-3 px-3">Laser Power</th>
                    <th className="pb-3 px-3">Strain Floor</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {gravApertures.map((a) => (
                    <tr key={a.aperture_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{a.aperture_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{a.name}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{a.position}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(a.baseline_km ?? 100000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{a.laser_power_w ?? 12.0} W</td>
                      <td className="py-3 px-3 text-slate-300">{a.strain_floor ?? "1.2e-21"}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                          {a.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 71: Distributed Closed-Loop Micro-Pumped Hydro Energy Storage */}
      {activeTab === "micro_hydro_pumped_storage" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  DIRECTIVE 71: MICRO-HYDRO PUMPED STORAGE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {hydroTelemetry?.status ?? "CLOSED_LOOP_PHES_DISPATCH_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Activity className="w-5 h-5 text-cyan-400" />
                Distributed Closed-Loop Micro-Pumped Hydro Energy Storage (PHES) HyperGrid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Modular subterranean ultra-high head (1,200 m) pumped hydro energy storage balancing 1.2 GW of transient data center AI training spikes at 84.5% round-trip efficiency in 45 milliseconds.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-phes-btn"
              onClick={() => handleDispatchPhesPower()}
              disabled={dispatchingHydroPower}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-blue-700 hover:from-cyan-500 hover:to-blue-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingHydroPower ? "animate-spin" : ""}`} />
              {dispatchingHydroPower ? "Ramping PHES Turbines..." : "Dispatch Transient Hydro Power"}
            </button>
          </div>

          {/* Receipt Banner */}
          {hydroReceipt && (
            <div
              data-testid="phes-dispatch-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Subterranean PHES Power Dispatch Receipt: {hydroReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Facility: <span className="font-mono text-cyan-300 font-bold">{hydroReceipt.facility_name}</span> | Transient Power Dispatched: <span className="font-mono text-emerald-300 font-bold">{hydroReceipt.dispatch_mw} MW</span> | Response Time: <span className="font-mono text-amber-300 font-bold">{hydroReceipt.response_time_ms} ms</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Closed-loop Pelton impulse hydro generator synchronized; AI data center transient grid frequency deviation suppressed.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {hydroReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-cyan-400" /> Total Installed Capacity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(hydroTelemetry?.total_installed_capacity_mw ?? 1200).toLocaleString()} MW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Stored Energy: {(hydroTelemetry?.stored_energy_gwh ?? 9.6).toFixed(1)} GWh
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-blue-400" /> Hydraulic Head
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {(hydroTelemetry?.hydraulic_head_meters ?? 1200).toLocaleString()} m
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Ultra-High Pressure Caverns
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Round-Trip Efficiency
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {(hydroTelemetry?.round_trip_efficiency_pct ?? 84.5).toFixed(1)}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Response: {hydroTelemetry?.response_time_milliseconds ?? 45.0} ms
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Datacenter Buffer PUE
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {hydroTelemetry?.datacenter_pue ?? 1.005} PUE
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Transient Protection: {hydroTelemetry?.datacenter_transient_buffer_pct ?? 99.99}%
              </span>
            </div>
          </div>

          {/* Caverns Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Activity className="w-4 h-4 text-cyan-400" />
                Subterranean Closed-Loop PHES Pressure Caverns
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {hydroFacilities.length} Ultra-High Head Storage Loops
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cavern ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Geological Basin</th>
                    <th className="pb-3 px-3">Head (m)</th>
                    <th className="pb-3 px-3">Capacity (MW)</th>
                    <th className="pb-3 px-3">Storage (MWh)</th>
                    <th className="pb-3 px-3">Efficiency</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {hydroFacilities.map((f) => (
                    <tr key={f.facility_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{f.facility_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{f.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{f.location}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{f.head_m ?? 1200} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(f.capacity_mw ?? 300).toLocaleString()} MW</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{(f.storage_mwh ?? 2400).toLocaleString()} MWh</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{f.roundtrip_eff_pct ?? 84.5}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {f.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 72: Sovereign Lunar Helium-3 Extraterrestrial Depository */}
      {activeTab === "sovereign_helium3_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 72: LUNAR HELIUM-3 DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {he3Summary?.status ?? "LUNAR_REGOLITH_HE3_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-amber-400" />
                Sovereign Lunar Helium-3 Extraterrestrial Energy Commodity Depository &amp; Futures Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody ledger and forward physical contracts for certified lunar-regolith-extracted Helium-3 fuel backing $25.0B in next-generation fusion energy collateral.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-he3-btn"
              onClick={() => handleSettleHe3Forward()}
              disabled={settlingHe3Forward}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingHe3Forward ? "animate-spin" : ""}`} />
              {settlingHe3Forward ? "Clearing Helium-3 Forward..." : "Settle Helium-3 Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {he3Receipt && (
            <div
              data-testid="he3-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Lunar Helium-3 Forward Settlement Receipt: {he3Receipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Vault: <span className="font-mono text-amber-300 font-bold">{he3Receipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(he3Receipt.settlement_usd ?? 100000000).toLocaleString()} USD</span> | 3He Allocated: <span className="font-mono text-cyan-300 font-bold">{he3Receipt.he3_kg_allocated ?? 10.0} kg</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Cryogenic vacuum canister sealed at 2.1 K; IAEA safeguards and mass spectrometry isotopic purity confirmed.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {he3Receipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((he3Summary?.depository_valuation_usd || 2.5e10) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Futures: ${((he3Summary?.cleared_fusion_futures_volume_usd || 6.25e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-orange-400" /> Allocated Helium-3 Mass
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {(he3Summary?.total_allocated_he3_kg ?? 2500).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Fusion Equiv: {(he3Summary?.fusion_energy_equivalent_petajoules ?? 2150).toLocaleString()} PJ
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-yellow-400" /> Participating Fusion Grids
              </span>
              <p className="text-2xl font-black text-yellow-300 font-mono">
                {he3Summary?.participating_sovereign_fusion_grids ?? 16} Grids
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {he3Summary?.lunar_mining_surface_concessions ?? 6} Surface Concessions
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Isotopic Purity
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {he3Summary?.isotopic_purity_pct ?? 99.9995}%
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Cryogenic Depository Storage (2.1 K)
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Flame className="w-4 h-4 text-amber-400" />
                Physical Lunar Helium-3 Depository Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {he3Vaults.length} Cryogenic Custody Vault Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Depository Name</th>
                    <th className="pb-3 px-3">Facility Location</th>
                    <th className="pb-3 px-3">Allocated Mass</th>
                    <th className="pb-3 px-3">Cryo Temp</th>
                    <th className="pb-3 px-3">Canisters</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {he3Vaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{(v.allocated_kg ?? 500).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.cryo_temp_k ?? 2.1} K</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.canister_serial_count ?? 50}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_status}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                          {v.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
"""

target_end_div = """            </div>
          </div>
        )}


    </div>
  );
}"""

if target_end_div in content:
    content = content.replace(target_end_div, target_end_div.replace("        )}\n\n\n    </div>", "        )}\n" + jsx_panels + "\n    </div>"))
    print("Added Phase XXIV JSX panels.")
else:
    # Try finding the end
    idx = content.rfind("        )}\n")
    if idx != -1:
        print("Found partial end:", content[idx:idx+200])
        content = content[:idx] + "        )}\n" + jsx_panels + "\n    </div>\n  );\n}\n"
        print("Replaced via partial end match.")
    else:
        raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx successfully!")
