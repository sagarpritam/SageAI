import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXV (Directives 73, 74, 75)
interfaces_to_add = """
// Directive 73: Quantum-Entangled Clock Network
interface QuantumClockPosture {
  network_id: string;
  status: string;
  clock_technology: string;
  systematic_frequency_uncertainty: number;
  femtosecond_timing_jitter_fs: number;
  relativistic_geodesy_height_res_mm: number;
  active_optical_lattice_nodes: number;
  satellite_free_space_optical_links: number;
  tamper_proof_timestamps_per_sec: number;
  last_frequency_comb_sync_timestamp: string;
}

interface OpticalClockNode {
  node_id: string;
  name: string;
  location: string;
  altitude_m: number;
  optical_freq_thz: number;
  allen_deviation_1s: number;
  status: string;
}

interface QuantumClockReceipt {
  success: boolean;
  receipt_id: string;
  node_id: string;
  node_name: string;
  target_geoid_height_mm: number;
  femtosecond_jitter_fs: number;
  status: string;
  timestamp: string;
}

// Directive 74: Subsea Basaltic CO2 Mineralization Grid
interface SubseaCo2Telemetry {
  system_id: string;
  status: string;
  total_annual_capacity_mt: number;
  cumulative_mineralized_co2_mt: number;
  reaction_kinetics_dissolution_months: number;
  injection_pressure_bar: number;
  seismic_integrity_index: number;
  active_offshore_wellheads: number;
  subterranean_basalt_formation_km2: number;
  permanence_guarantee_years: number;
  last_injection_pulse_timestamp: string;
}

interface BasaltWell {
  well_id: string;
  name: string;
  location: string;
  depth_m: number;
  flow_rate_t_per_h: number;
  mineralization_pct: number;
  seismic_risk: string;
  status: string;
}

interface SubseaCo2Receipt {
  success: boolean;
  receipt_id: string;
  well_id: string;
  well_name: string;
  injected_co2_metric_tons: number;
  mineralization_ratio_pct: number;
  status: string;
  timestamp: string;
}

// Directive 75: Sovereign Rare-Earth Neodymium Depository
interface NeodymiumDepositorySummary {
  depository_id: string;
  status: string;
  total_stock_ndfeb_metric_tons: number;
  depository_valuation_usd: number;
  allocated_forward_offtake_usd: number;
  dysprosium_terbium_heavy_fraction_pct: number;
  licensed_strategic_vaults: number;
  participating_turbine_defense_oems: number;
  remanence_br_tesla: number;
  coercivity_hcj_ka_per_m: number;
  last_depository_audit_timestamp: string;
}

interface NeodymiumVault {
  vault_id: string;
  name: string;
  location: string;
  stock_metric_tons: number;
  grade: string;
  offtake_coverage_pct: number;
  audit_standard: string;
  status: string;
}

interface NeodymiumOfftakeReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  ndfeb_metric_tons_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = "interface Helium3ClearingReceipt {\n  success: boolean;\n  receipt_id: string;\n  vault_id: string;\n  vault_name: string;\n  settlement_usd: number;\n  he3_kg_allocated: number;\n  status: string;\n  timestamp: string;\n}"

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXV interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_helium3_depository"'
active_tab_replacement = """| "sovereign_helium3_depository"
    | "quantum_entangled_clock_network"
    | "subsea_co2_mineralization_grid"
    | "sovereign_neodymium_depository\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXV
states_anchor = "const [he3Receipt, setHe3Receipt] = useState<Helium3ClearingReceipt | null>(null);"
states_to_add = """
  // Tab 73: Quantum Entangled Clock States
  const [clockPosture, setClockPosture] = useState<QuantumClockPosture | null>(null);
  const [clockNodes, setClockNodes] = useState<OpticalClockNode[]>([]);
  const [syncingClockMesh, setSyncingClockMesh] = useState<boolean>(false);
  const [clockReceipt, setClockReceipt] = useState<QuantumClockReceipt | null>(null);

  // Tab 74: Subsea CO2 Mineralization States
  const [co2Telemetry, setCo2Telemetry] = useState<SubseaCo2Telemetry | null>(null);
  const [co2Wells, setCo2Wells] = useState<BasaltWell[]>([]);
  const [injectingCo2, setInjectingCo2] = useState<boolean>(false);
  const [co2Receipt, setCo2Receipt] = useState<SubseaCo2Receipt | null>(null);

  // Tab 75: Sovereign Neodymium Depository States
  const [neodymiumSummary, setNeodymiumSummary] = useState<NeodymiumDepositorySummary | null>(null);
  const [neodymiumVaults, setNeodymiumVaults] = useState<NeodymiumVault[]>([]);
  const [settlingNeodymiumOfftake, setSettlingNeodymiumOfftake] = useState<boolean>(false);
  const [neodymiumReceipt, setNeodymiumReceipt] = useState<NeodymiumOfftakeReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXV states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (he3VltRes && he3VltRes.ok) {
        const data: Helium3Vault[] = await he3VltRes.json();
        setHe3Vaults(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXV Directives 73, 74, 75
      const [
        clkPosRes, clkNodeRes,
        co2TelRes, co2WellRes,
        neoSumRes, neoVltRes,
      ] = await Promise.all([
        fetch("/api/security/quantum-entangled-clock/posture"),
        fetch("/api/security/quantum-entangled-clock/nodes"),
        fetch("/api/infrastructure/subsea-co2-mineralization/telemetry"),
        fetch("/api/infrastructure/subsea-co2-mineralization/injection-wells"),
        fetch("/api/finance/sovereign-neodymium-depository/summary"),
        fetch("/api/finance/sovereign-neodymium-depository/vaults"),
      ]);
      if (clkPosRes && clkPosRes.ok) {
        const data: QuantumClockPosture = await clkPosRes.json();
        setClockPosture(data);
      }
      if (clkNodeRes && clkNodeRes.ok) {
        const data: OpticalClockNode[] = await clkNodeRes.json();
        setClockNodes(data);
      }
      if (co2TelRes && co2TelRes.ok) {
        const data: SubseaCo2Telemetry = await co2TelRes.json();
        setCo2Telemetry(data);
      }
      if (co2WellRes && co2WellRes.ok) {
        const data: BasaltWell[] = await co2WellRes.json();
        setCo2Wells(data);
      }
      if (neoSumRes && neoSumRes.ok) {
        const data: NeodymiumDepositorySummary = await neoSumRes.json();
        setNeodymiumSummary(data);
      }
      if (neoVltRes && neoVltRes.ok) {
        const data: NeodymiumVault[] = await neoVltRes.json();
        setNeodymiumVaults(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXV data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXV
handlers_anchor = """  // Action: Settle Lunar Helium-3 Forward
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

handlers_to_add = """
  // Action: Synchronize Quantum Entangled Optical Clock Mesh
  const handleSyncQuantumClock = async (nodeId: string = "clock-node-boulder-nist", targetHeightMm: number = 1.5) => {
    setSyncingClockMesh(true);
    try {
      const res = await fetch("/api/security/quantum-entangled-clock/synchronize-mesh", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_geoid_height_mm: targetHeightMm }),
      });
      if (res.ok) {
        const data: QuantumClockReceipt = await res.json();
        setClockReceipt(data);
      }
    } catch (err) {
      console.error("Optical clock sync failed", err);
    } finally {
      setSyncingClockMesh(false);
    }
  };

  // Action: Inject Subsea CO2 into Basalt Formation
  const handleInjectCo2Basalt = async (wellId: string = "wellhead-reykjanes-ridge-01", injectedTons: number = 5000.0) => {
    setInjectingCo2(true);
    try {
      const res = await fetch("/api/infrastructure/subsea-co2-mineralization/inject-co2", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ well_id: wellId, injected_tons: injectedTons }),
      });
      if (res.ok) {
        const data: SubseaCo2Receipt = await res.json();
        setCo2Receipt(data);
      }
    } catch (err) {
      console.error("Subsea CO2 injection failed", err);
    } finally {
      setInjectingCo2(false);
    }
  };

  // Action: Settle Permanent Magnet Offtake
  const handleSettleNeodymiumOfftake = async (vaultId: string = "ndfeb-depot-rotterdam-01", amountUsd: number = 85000000.0, tons: number = 212.5) => {
    setSettlingNeodymiumOfftake(true);
    try {
      const res = await fetch("/api/finance/sovereign-neodymium-depository/settle-offtake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, ndfeb_metric_tons: tons }),
      });
      if (res.ok) {
        const data: NeodymiumOfftakeReceipt = await res.json();
        setNeodymiumReceipt(data);
      }
    } catch (err) {
      console.error("Neodymium offtake settlement failed", err);
    } finally {
      setSettlingNeodymiumOfftake(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXV handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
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

nav_to_add = """
        <button
          type="button"
          data-testid="quantum-entangled-clock-tab"
          onClick={() => setActiveTab("quantum_entangled_clock_network")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_entangled_clock_network"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-emerald-400" />
          Quantum-Entangled Optical Lattice Clock Mesh
        </button>

        <button
          type="button"
          data-testid="subsea-co2-mineralization-tab"
          onClick={() => setActiveTab("subsea_co2_mineralization_grid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "subsea_co2_mineralization_grid"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-teal-400" />
          Subsea Basaltic CO2 Mineralization HyperLoop
        </button>

        <button
          type="button"
          data-testid="sovereign-neodymium-depository-tab"
          onClick={() => setActiveTab("sovereign_neodymium_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_neodymium_depository"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-amber-400" />
          Sovereign Neodymium Strategic Magnet Depository
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXV navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 73, 74, 75
jsx_panels = """
      {/* TAB 73: Global Quantum-Entangled Atomic Clock Optical Comb Mesh */}
      {activeTab === "quantum_entangled_clock_network" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 73: QUANTUM ENTANGLED CLOCK MESH
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {clockPosture?.status ?? "OPTICAL_COMB_ENTANGLEMENT_LOCKED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-emerald-400" />
                Global Quantum-Entangled Atomic Clock Optical Comb Mesh &amp; Relativistic Geodesy Reference
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Femtosecond-synchronized strontium optical lattice clock grid distributed over satellite free-space optical links, measuring Earth geopotential height variations at millimeter precision with 1.5e-18 frequency uncertainty.
              </p>
            </div>

            <button
              type="button"
              data-testid="sync-optical-clock-btn"
              onClick={() => handleSyncQuantumClock()}
              disabled={syncingClockMesh}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${syncingClockMesh ? "animate-spin" : ""}`} />
              {syncingClockMesh ? "Locking Optical Comb..." : "Synchronize Optical Clock Mesh"}
            </button>
          </div>

          {/* Receipt Banner */}
          {clockReceipt && (
            <div
              data-testid="optical-clock-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Optical Comb Synchronization Receipt: {clockReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Anchor Node: <span className="font-mono text-emerald-300 font-bold">{clockReceipt.node_name}</span> | Geoid Resolution: <span className="font-mono text-cyan-300 font-bold">{clockReceipt.target_geoid_height_mm} mm</span> | Timing Jitter: <span className="font-mono text-amber-300 font-bold">{clockReceipt.femtosecond_jitter_fs} fs</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Relativistic gravitational redshift calibrated; financial transaction timestamps sealed with sub-nanosecond non-repudiation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {clockReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-emerald-400" /> Frequency Uncertainty
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                1.5e-18 Δν/ν
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Strontium-87 3D Optical Lattice
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-cyan-400" /> Timing Jitter Floor
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {clockPosture?.femtosecond_timing_jitter_fs ?? 12.0} fs
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Geoid Resolution: {clockPosture?.relativistic_geodesy_height_res_mm ?? 1.5} mm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-teal-400" /> Satellite Optical Links
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {clockPosture?.satellite_free_space_optical_links ?? 12} Space Links
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {clockPosture?.active_optical_lattice_nodes ?? 8} Primary Metrology Nodes
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Sealed Timestamp Rate
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                1,000,000 /sec
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Relativistic Proof-of-Time
              </span>
            </div>
          </div>

          {/* Nodes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Network className="w-4 h-4 text-emerald-400" />
                Primary Strontium Optical Lattice Clock Anchor Nodes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {clockNodes.length} Phase-Coherent National Metrology Observatories
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Observatory Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Altitude (m)</th>
                    <th className="pb-3 px-3">Optical Freq</th>
                    <th className="pb-3 px-3">Allan Dev (1s)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {clockNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{n.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{n.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{n.altitude_m ?? 50.0} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{n.optical_freq_thz ?? 429.228} THz</td>
                      <td className="py-3 px-3 text-slate-300">{n.allen_deviation_1s ?? "2.1e-17"}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {n.status}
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

      {/* TAB 74: Basaltic Subsea Carbon Mineralization & Geothermal Basalt Injection HyperLoop */}
      {activeTab === "subsea_co2_mineralization_grid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-teal-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-teal-500/20 text-teal-300 border border-teal-500/30">
                  DIRECTIVE 74: SUBSEA BASALT MINERALIZATION
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {co2Telemetry?.status ?? "OFFSHORE_BASALT_MINERALIZATION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-teal-400" />
                Basaltic Subsea Carbon Mineralization &amp; Geothermal Basalt Injection HyperLoop
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-pressure offshore reactive basalt mineralization loop permanently dissolving and mineralizing 50 Mt/yr of captured CO2 into solid subterranean carbonate rock with 100,000-year permanence guarantee.
              </p>
            </div>

            <button
              type="button"
              data-testid="inject-co2-btn"
              onClick={() => handleInjectCo2Basalt()}
              disabled={injectingCo2}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-cyan-700 hover:from-teal-500 hover:to-cyan-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${injectingCo2 ? "animate-spin" : ""}`} />
              {injectingCo2 ? "Injecting Dense CO2..." : "Inject Offshore CO2 Basalt Pulse"}
            </button>
          </div>

          {/* Receipt Banner */}
          {co2Receipt && (
            <div
              data-testid="co2-injection-receipt"
              className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Offshore Basaltic Injection Receipt: {co2Receipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Wellhead: <span className="font-mono text-teal-300 font-bold">{co2Receipt.well_name}</span> | CO2 Injected: <span className="font-mono text-emerald-300 font-bold">{(co2Receipt.injected_co2_metric_tons ?? 5000).toLocaleString()} Tons</span> | Mineralization Ratio: <span className="font-mono text-cyan-300 font-bold">{co2Receipt.mineralization_ratio_pct ?? 98.4}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical aqueous CO2 dissolved in porous oceanic basalt; rapid precipitation into solid calcite verified via downhole sonic logging.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                {co2Receipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-teal-400" /> Annual Mineralization Capacity
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {co2Telemetry?.total_annual_capacity_mt ?? 50.0} Mt/yr
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cumulative Stored: {co2Telemetry?.cumulative_mineralized_co2_mt ?? 12.4} Mt CO2
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-cyan-400" /> Dissolution Kinetics
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {co2Telemetry?.reaction_kinetics_dissolution_months ?? 2.0} Months
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Injection Pressure: {co2Telemetry?.injection_pressure_bar ?? 280.0} bar
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Seismic Integrity Index
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {co2Telemetry?.seismic_integrity_index ?? 0.9998}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {co2Telemetry?.active_offshore_wellheads ?? 16} Active Offshore Wellheads
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Geological Permanence
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                100,000+ Years
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Zero Outgassing Risk
              </span>
            </div>
          </div>

          {/* Wells Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Waves className="w-4 h-4 text-teal-400" />
                Subsea Basaltic Injection Wellheads
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {co2Wells.length} Offshore Subterranean Carbon Sinks
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Well ID</th>
                    <th className="pb-3 px-3">Wellhead Name</th>
                    <th className="pb-3 px-3">Ocean Basin</th>
                    <th className="pb-3 px-3">Depth (m)</th>
                    <th className="pb-3 px-3">Flow Rate (t/h)</th>
                    <th className="pb-3 px-3">Mineralization</th>
                    <th className="pb-3 px-3">Seismic Risk</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {co2Wells.map((w) => (
                    <tr key={w.well_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{w.well_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{w.name}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{w.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{w.depth_m ?? 2400} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{w.flow_rate_t_per_h ?? 600.0} t/h</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{w.mineralization_pct ?? 98.0}%</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{w.seismic_risk}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                          {w.status}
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

      {/* TAB 75: Sovereign Rare-Earth Neodymium Permanent Magnet Depository */}
      {activeTab === "sovereign_neodymium_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 75: STRATEGIC NEODYMIUM DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {neodymiumSummary?.status ?? "RARE_EARTH_PERMANENT_MAGNET_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-amber-400" />
                Sovereign Rare-Earth Neodymium-Dysprosium Permanent Magnet Physical Strategic Depository &amp; Offtake Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody warehouse network holding 12,000 metric tons of sintered NdFeB permanent magnet alloys backing $4.8B USD in sovereign clean-energy and defense turbine forward offtake commitments.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-neodymium-btn"
              onClick={() => handleSettleNeodymiumOfftake()}
              disabled={settlingNeodymiumOfftake}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingNeodymiumOfftake ? "animate-spin" : ""}`} />
              {settlingNeodymiumOfftake ? "Clearing Neodymium Offtake..." : "Settle Permanent Magnet Offtake"}
            </button>
          </div>

          {/* Receipt Banner */}
          {neodymiumReceipt && (
            <div
              data-testid="neodymium-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Permanent Magnet Offtake Settlement Receipt: {neodymiumReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Depository Vault: <span className="font-mono text-amber-300 font-bold">{neodymiumReceipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(neodymiumReceipt.settlement_usd ?? 85000000).toLocaleString()} USD</span> | NdFeB Allocated: <span className="font-mono text-cyan-300 font-bold">{neodymiumReceipt.ndfeb_metric_tons_allocated ?? 212.5} Tons</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    High-temperature sintered NdFeB magnet alloys sealed under inert gas; defense and wind turbine offtake warrant cross-attested.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {neodymiumReceipt.status}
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
                ${((neodymiumSummary?.depository_valuation_usd || 4.8e9) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Forward Offtake: ${((neodymiumSummary?.allocated_forward_offtake_usd || 1.92e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-orange-400" /> Total Physical Stock
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {(neodymiumSummary?.total_stock_ndfeb_metric_tons ?? 12000).toLocaleString()} Tons
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Dy/Tb Heavy Fraction: {neodymiumSummary?.dysprosium_terbium_heavy_fraction_pct ?? 14.5}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-yellow-400" /> Participating OEMs
              </span>
              <p className="text-2xl font-black text-yellow-300 font-mono">
                {neodymiumSummary?.participating_turbine_defense_oems ?? 28} Defense &amp; Wind OEMs
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {neodymiumSummary?.licensed_strategic_vaults ?? 4} Sovereign Freeports
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Magnetic Coercivity
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {neodymiumSummary?.coercivity_hcj_ka_per_m ?? 2400.0} kA/m
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Remanence Br: {neodymiumSummary?.remanence_br_tesla ?? 1.48} Tesla
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Scale className="w-4 h-4 text-amber-400" />
                Physical Permanent Magnet Depository Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {neodymiumVaults.length} Sintered NdFeB Custody Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Stock (Tons)</th>
                    <th className="pb-3 px-3">Magnet Grade</th>
                    <th className="pb-3 px-3">Offtake Coverage</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {neodymiumVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{(v.stock_metric_tons ?? 3000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.grade}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{v.offtake_coverage_pct ?? 80.0}%</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_standard}</td>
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

target_end_div = """    </div>
  );
}"""

idx = content.rfind(target_end_div)
if idx != -1:
    content = content[:idx] + jsx_panels + "\n    </div>\n  );\n}\n"
    print("Added Phase XXV JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXV successfully!")
