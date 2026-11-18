import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXVII (Directives 79, 80, 81)
interfaces_to_add = """
// Directive 79: Photonic Topological Insulator QKD Mesh
interface PhotonicTopologicalPosture {
  mesh_id: string;
  status: string;
  photonic_platform: string;
  aggregate_secret_key_rate_gbps: number;
  topological_invariants: string;
  optical_fiber_wavelength_nm: number;
  active_topological_waveguide_nodes: number;
  backscattering_suppression_db: number;
  quantum_bit_error_rate_pct: number;
  last_topological_handshake_timestamp: string;
}

interface TopoWaveguide {
  waveguide_id: string;
  name: string;
  metropolitan_route: string;
  length_km: number;
  chiral_edge_states: number;
  secret_key_rate_gbps: number;
  backscattering_immunity: string;
  status: string;
}

interface TopoQkdReceipt {
  success: boolean;
  receipt_id: string;
  waveguide_id: string;
  waveguide_name: string;
  allocated_key_volume_gb: number;
  qber_pct: number;
  status: string;
  timestamp: string;
}

// Directive 80: Stratospheric Aerosol Injection Albedo Hypergrid
interface StratosphericAlbedoTelemetry {
  grid_id: string;
  status: string;
  injection_material: string;
  injection_altitude_km: number;
  global_cooling_forcing_mw_per_m2: number;
  annual_calcite_injection_megatons: number;
  active_stratospheric_uas_drones: number;
  ozone_depletion_potential_odp: number;
  stratospheric_residence_time_months: number;
  last_albedo_telemetry_timestamp: string;
}

interface AerosolFleet {
  fleet_id: string;
  name: string;
  stratospheric_station: string;
  cruising_altitude_km: number;
  aerosol_payload_tons: number;
  dispersion_nozzle_type: string;
  status: string;
}

interface AerosolDispersalReceipt {
  success: boolean;
  receipt_id: string;
  fleet_id: string;
  fleet_name: string;
  dispersed_calcite_tons: number;
  forcing_reduction_mw_per_m2: number;
  status: string;
  timestamp: string;
}

// Directive 81: Sovereign Platinum-Group Green Hydrogen Catalyst Depository
interface PlatinumIridiumSummary {
  depository_id: string;
  status: string;
  total_iridium_troy_oz: number;
  total_platinum_troy_oz: number;
  depository_valuation_usd: number;
  cleared_pem_electrolyzer_hedging_usd: number;
  iridium_purity_pct: number;
  platinum_purity_pct: number;
  participating_electrolyzer_giga_grids: number;
  supported_green_h2_capacity_gw: number;
  last_depository_audit_timestamp: string;
}

interface PgmVault {
  vault_id: string;
  vault_name: string;
  jurisdiction: string;
  iridium_reserve_troy_oz: number;
  platinum_reserve_troy_oz: number;
  valuation_usd: number;
  hedged_electrolyzer_gw: number;
  allocated_status: string;
}

interface CatalystClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  iridium_oz_allocated: number;
  platinum_oz_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = """interface CobaltNickelHedgingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  cobalt_tons_allocated: number;
  nickel_tons_allocated: number;
  status: string;
  timestamp: string;
}"""

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXVII interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_cobalt_nickel_depository"'
active_tab_replacement = """| "sovereign_cobalt_nickel_depository"
    | "photonic_topological_insulator_qkd"
    | "stratospheric_aerosol_albedo_hypergrid"
    | "sovereign_platinum_iridium_depository\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXVII
states_anchor = "const [noduleReceipt, setNoduleReceipt] = useState<CobaltNickelHedgingReceipt | null>(null);"
states_to_add = """
  // Tab 79: Photonic Topological Insulator QKD Mesh States
  const [topoPosture, setTopoPosture] = useState<PhotonicTopologicalPosture | null>(null);
  const [topoWaveguides, setTopoWaveguides] = useState<TopoWaveguide[]>([]);
  const [routingTopoKey, setRoutingTopoKey] = useState<boolean>(false);
  const [topoReceipt, setTopoReceipt] = useState<TopoQkdReceipt | null>(null);

  // Tab 80: Stratospheric Aerosol Injection Albedo Hypergrid States
  const [albedoTelemetry, setAlbedoTelemetry] = useState<StratosphericAlbedoTelemetry | null>(null);
  const [albedoFleets, setAlbedoFleets] = useState<AerosolFleet[]>([]);
  const [dispersingCalcite, setDispersingCalcite] = useState<boolean>(false);
  const [albedoReceipt, setAlbedoReceipt] = useState<AerosolDispersalReceipt | null>(null);

  // Tab 81: Sovereign Platinum-Group Hydrogen Catalyst Depository States
  const [pgmSummary, setPgmSummary] = useState<PlatinumIridiumSummary | null>(null);
  const [pgmVaults, setPgmVaults] = useState<PgmVault[]>([]);
  const [settlingCatalyst, setSettlingCatalyst] = useState<boolean>(false);
  const [pgmReceipt, setPgmReceipt] = useState<CatalystClearingReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXVII states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (nodVltRes && nodVltRes.ok) {
        const data: CobaltNickelVault[] = await nodVltRes.json();
        setNoduleVaults(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXVII Directives 79, 80, 81
      const [
        topPosRes, topWvgRes,
        albTelRes, albFltRes,
        pgmSumRes, pgmVltRes,
      ] = await Promise.all([
        fetch("/api/security/photonic-topological-qkd/posture"),
        fetch("/api/security/photonic-topological-qkd/waveguides"),
        fetch("/api/infrastructure/stratospheric-aerosol-albedo/telemetry"),
        fetch("/api/infrastructure/stratospheric-aerosol-albedo/fleets"),
        fetch("/api/finance/sovereign-platinum-iridium-depository/summary"),
        fetch("/api/finance/sovereign-platinum-iridium-depository/vaults"),
      ]);
      if (topPosRes && topPosRes.ok) {
        const data: PhotonicTopologicalPosture = await topPosRes.json();
        setTopoPosture(data);
      }
      if (topWvgRes && topWvgRes.ok) {
        const data: TopoWaveguide[] = await topWvgRes.json();
        setTopoWaveguides(data);
      }
      if (albTelRes && albTelRes.ok) {
        const data: StratosphericAlbedoTelemetry = await albTelRes.json();
        setAlbedoTelemetry(data);
      }
      if (albFltRes && albFltRes.ok) {
        const data: AerosolFleet[] = await albFltRes.json();
        setAlbedoFleets(data);
      }
      if (pgmSumRes && pgmSumRes.ok) {
        const data: PlatinumIridiumSummary = await pgmSumRes.json();
        setPgmSummary(data);
      }
      if (pgmVltRes && pgmVltRes.ok) {
        const data: PgmVault[] = await pgmVltRes.json();
        setPgmVaults(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXVII data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXVII
handlers_anchor = """  // Action: Settle Deep-Sea Cobalt-Nickel Hedging
  const handleSettleCobaltNickelHedging = async (vaultId: string = "nodule-vault-manzanillo-01", amountUsd: number = 65000000.0, cobaltTons: number = 75.0, nickelTons: number = 325.0) => {
    setSettlingNoduleHedging(true);
    try {
      const res = await fetch("/api/finance/sovereign-cobalt-nickel-depository/settle-hedging", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, cobalt_tons: cobaltTons, nickel_tons: nickelTons }),
      });
      if (res.ok) {
        const data: CobaltNickelHedgingReceipt = await res.json();
        setNoduleReceipt(data);
      }
    } catch (err) {
      console.error("Cobalt-nickel hedging settlement failed", err);
    } finally {
      setSettlingNoduleHedging(false);
    }
  };"""

handlers_to_add = """
  // Action: Route Backscattering-Immune Topological QKD Key
  const handleRouteTopologicalKey = async (waveguideId: string = "topo-wvg-nyc-wallst-01", keyVolumeGb: number = 250.0) => {
    setRoutingTopoKey(true);
    try {
      const res = await fetch("/api/security/photonic-topological-qkd/route-key", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ waveguide_id: waveguideId, key_volume_gb: keyVolumeGb }),
      });
      if (res.ok) {
        const data: TopoQkdReceipt = await res.json();
        setTopoReceipt(data);
      }
    } catch (err) {
      console.error("Topological QKD key routing failed", err);
    } finally {
      setRoutingTopoKey(false);
    }
  };

  // Action: Disperse Calcite Aerosol for Stratospheric Albedo Modification
  const handleDisperseCalciteAerosol = async (fleetId: string = "aerosol-fleet-equatorial-01", tons: number = 120.0) => {
    setDispersingCalcite(true);
    try {
      const res = await fetch("/api/infrastructure/stratospheric-aerosol-albedo/disperse-aerosol", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ fleet_id: fleetId, tons: tons }),
      });
      if (res.ok) {
        const data: AerosolDispersalReceipt = await res.json();
        setAlbedoReceipt(data);
      }
    } catch (err) {
      console.error("Calcite aerosol dispersal failed", err);
    } finally {
      setDispersingCalcite(false);
    }
  };

  // Action: Settle Platinum-Iridium PEM Electrolyzer Catalyst Forward
  const handleSettleCatalystHedging = async (vaultId: string = "pgm-vault-zurich-01", amountUsd: number = 25000000.0, iridiumOz: number = 250.0, platinumOz: number = 1000.0) => {
    setSettlingCatalyst(true);
    try {
      const res = await fetch("/api/finance/sovereign-platinum-iridium-depository/settle-catalyst", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, iridium_oz: iridiumOz, platinum_oz: platinumOz }),
      });
      if (res.ok) {
        const data: CatalystClearingReceipt = await res.json();
        setPgmReceipt(data);
      }
    } catch (err) {
      console.error("Catalyst forward settlement failed", err);
    } finally {
      setSettlingCatalyst(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXVII handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
          type="button"
          data-testid="sovereign-cobalt-nickel-depository-tab"
          onClick={() => setActiveTab("sovereign_cobalt_nickel_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_cobalt_nickel_depository"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Anchor className="w-4 h-4 text-blue-400" />
          Deep-Sea Cobalt-Nickel Strategic Depository &amp; Hedging
        </button>"""

nav_to_add = """
        <button
          type="button"
          data-testid="photonic-topological-qkd-tab"
          onClick={() => setActiveTab("photonic_topological_insulator_qkd")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "photonic_topological_insulator_qkd"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4 text-emerald-400" />
          Photonic Topological Insulator QKD Mesh
        </button>

        <button
          type="button"
          data-testid="stratospheric-albedo-tab"
          onClick={() => setActiveTab("stratospheric_aerosol_albedo_hypergrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "stratospheric_aerosol_albedo_hypergrid"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Stratospheric Aerosol Injection Albedo Hypergrid
        </button>

        <button
          type="button"
          data-testid="sovereign-platinum-iridium-depository-tab"
          onClick={() => setActiveTab("sovereign_platinum_iridium_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_platinum_iridium_depository"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-purple-400" />
          Sovereign Platinum-Iridium Catalyst Depository &amp; Hedging
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXVII navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 79, 80, 81
jsx_panels = """
      {/* TAB 79: Photonic Topological Insulator Backscattering-Immune QKD Mesh */}
      {activeTab === "photonic_topological_insulator_qkd" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 79: TOPOLOGICAL PHOTONIC QKD
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {topoPosture?.status ?? "TOPOLOGICAL_EDGE_QKD_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Key className="w-5 h-5 text-emerald-400" />
                Photonic Topological Insulator Backscattering-Immune Quantum Key Distribution Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Silicon-on-insulator chiral edge-state optical waveguide fabric immune to sharp corner backscattering and structural impurities, routing 40.0 Gbps quantum cryptographic keys across metropolitan financial clusters.
              </p>
            </div>

            <button
              type="button"
              data-testid="route-topological-key-btn"
              onClick={() => handleRouteTopologicalKey()}
              disabled={routingTopoKey}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${routingTopoKey ? "animate-spin" : ""}`} />
              {routingTopoKey ? "Routing Chiral Photons..." : "Route Topological Quantum Key"}
            </button>
          </div>

          {/* Receipt Banner */}
          {topoReceipt && (
            <div
              data-testid="topological-qkd-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Topological Key Routing Receipt: {topoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Waveguide: <span className="font-mono text-emerald-300 font-bold">{topoReceipt.waveguide_name}</span> | Key Volume: <span className="font-mono text-cyan-300 font-bold">{topoReceipt.allocated_key_volume_gb} GB</span> | QBER: <span className="font-mono text-teal-300 font-bold">{topoReceipt.qber_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Chiral edge mode confirmed; zero backscattering reflection over 120° sharp bends; quantum entropy distributed to tier-1 settlement vault.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {topoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-emerald-400" /> Aggregate Key Rate
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {topoPosture?.aggregate_secret_key_rate_gbps ?? 40.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {topoPosture?.photonic_platform ?? "Silicon-on-Insulator Photonic Crystal"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Backscattering Suppression
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {topoPosture?.backscattering_suppression_db ?? -68.4} dB
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Invariant: {topoPosture?.topological_invariants ?? "Chern Number C=1 Edge State"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Quantum Bit Error Rate
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {topoPosture?.quantum_bit_error_rate_pct ?? 0.82}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Telecom C-Band: {topoPosture?.optical_fiber_wavelength_nm ?? 1550.0} nm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-purple-400" /> Active Waveguide Nodes
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {topoPosture?.active_topological_waveguide_nodes ?? 64} Nodes
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Zero Reflection at Sharp Bends
              </span>
            </div>
          </div>

          {/* Waveguides Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Key className="w-4 h-4 text-emerald-400" />
                Metropolitan Topological Waveguide Optical Links
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {topoWaveguides.length} Inter-City Chiral Channels
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Waveguide ID</th>
                    <th className="pb-3 px-3">Route Name</th>
                    <th className="pb-3 px-3">Metropolitan Corridor</th>
                    <th className="pb-3 px-3">Length</th>
                    <th className="pb-3 px-3">Key Rate</th>
                    <th className="pb-3 px-3">Edge Mode</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {topoWaveguides.map((w) => (
                    <tr key={w.waveguide_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{w.waveguide_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{w.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{w.metropolitan_route}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{w.length_km} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{w.secret_key_rate_gbps} Gbps</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[10px] font-bold">{w.backscattering_immunity}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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

      {/* TAB 80: Stratospheric Aerosol Injection Albedo Modification & Climate Risk Hypergrid */}
      {activeTab === "stratospheric_aerosol_albedo_hypergrid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 80: STRATOSPHERIC ALBEDO HYPERGRID
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {albedoTelemetry?.status ?? "STRATOSPHERIC_DISPERSAL_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-amber-400" />
                Autonomous Stratospheric Aerosol Injection Albedo Modification &amp; Climate Risk Platform
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-altitude solar-electric drone fleet dispersing sub-micron engineered calcite (CaCO3) aerosols at 22.0 km altitude, neutralizing -1.45 W/m² of radiative forcing with zero stratospheric ozone depletion.
              </p>
            </div>

            <button
              type="button"
              data-testid="disperse-calcite-aerosol-btn"
              onClick={() => handleDisperseCalciteAerosol()}
              disabled={dispersingCalcite}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispersingCalcite ? "animate-spin" : ""}`} />
              {dispersingCalcite ? "Dispersing Sub-Micron Aerosol..." : "Disperse Calcite Aerosol"}
            </button>
          </div>

          {/* Receipt Banner */}
          {albedoReceipt && (
            <div
              data-testid="aerosol-disperse-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Calcite Aerosol Dispersal Receipt: {albedoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Fleet: <span className="font-mono text-amber-300 font-bold">{albedoReceipt.fleet_name}</span> | Dispersed Calcite: <span className="font-mono text-cyan-300 font-bold">{albedoReceipt.dispersed_calcite_tons} t</span> | Radiative Forcing Reduction: <span className="font-mono text-emerald-300 font-bold">-{albedoReceipt.forcing_reduction_mw_per_m2} mW/m²</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Electrostatic aerosolization verified; sub-micron particles distributed into lower stratosphere without halogen catalytic ozone activation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {albedoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Radiative Cooling Forcing
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                -{albedoTelemetry?.global_cooling_forcing_mw_per_m2 ?? 1450.0} mW/m²
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Equates to -1.45 W/m² Net Albedo Flux
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-cyan-400" /> Cruising Injection Altitude
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {albedoTelemetry?.injection_altitude_km ?? 22.0} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Stratospheric Residence: {albedoTelemetry?.stratospheric_residence_time_months ?? 14.5} mo
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Ozone Depletion (ODP)
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {albedoTelemetry?.ozone_depletion_potential_odp ?? 0.0} ODP
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Material: {albedoTelemetry?.injection_material ?? "Engineered Calcite (CaCO3)"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-orange-400" /> Active High-Altitude Drones
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {albedoTelemetry?.active_stratospheric_uas_drones ?? 48} Wings
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Annual Rate: {albedoTelemetry?.annual_calcite_injection_megatons ?? 2.4} Mt/yr
              </span>
            </div>
          </div>

          {/* Fleet Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-amber-400" />
                Stratospheric Autonomous Drone Fleets
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {albedoFleets.length} High-Altitude Aerosol Wings
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Fleet ID</th>
                    <th className="pb-3 px-3">Wing Name</th>
                    <th className="pb-3 px-3">Stratospheric Station</th>
                    <th className="pb-3 px-3">Altitude</th>
                    <th className="pb-3 px-3">Aerosol Payload</th>
                    <th className="pb-3 px-3">Dispersal System</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {albedoFleets.map((f) => (
                    <tr key={f.fleet_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{f.fleet_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{f.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{f.stratospheric_station}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{f.cruising_altitude_km} km</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{f.aerosol_payload_tons} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{f.dispersion_nozzle_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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

      {/* TAB 81: Sovereign Platinum-Group Green Hydrogen Catalyst Depository & Electrolyzer Hedging */}
      {activeTab === "sovereign_platinum_iridium_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  DIRECTIVE 81: PLATINUM-GROUP CATALYST DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {pgmSummary?.status ?? "GREEN_HYDROGEN_CATALYST_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Award className="w-5 h-5 text-purple-400" />
                Sovereign Platinum-Group Green Hydrogen Catalyst Depository &amp; Electrolyzer Hedging Facility
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Physical custodial reserve holding 15,000 oz Iridium and 65,000 oz Platinum backing $3.6B USD in proton exchange membrane (PEM) electrolyzer catalyst forward offtake commitments.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-catalyst-hedging-btn"
              onClick={() => handleSettleCatalystHedging()}
              disabled={settlingCatalyst}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-pink-700 hover:from-purple-500 hover:to-pink-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingCatalyst ? "animate-spin" : ""}`} />
              {settlingCatalyst ? "Allocating PGM Bars..." : "Settle Catalyst Hedging Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {pgmReceipt && (
            <div
              data-testid="catalyst-settle-receipt"
              className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Catalyst Forward Settlement Receipt: {pgmReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Depository Vault: <span className="font-mono text-purple-300 font-bold">{pgmReceipt.vault_name}</span> | Allocated: <span className="font-mono text-cyan-300 font-bold">{pgmReceipt.iridium_oz_allocated} oz Ir</span> + <span className="font-mono text-amber-300 font-bold">{pgmReceipt.platinum_oz_allocated} oz Pt</span> | Cleared: <span className="font-mono text-emerald-300 font-bold">${(pgmReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    99.99% high-purity catalytic sponge &amp; ingot assigned; guaranteed physical supply hedging 1.2 GW of gigawatt-scale PEM electrolyzer cell stacks.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30 whitespace-nowrap">
                {pgmReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-purple-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                ${((pgmSummary?.depository_valuation_usd ?? 3600000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((pgmSummary?.cleared_pem_electrolyzer_hedging_usd ?? 1440000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Award className="w-3.5 h-3.5 text-cyan-400" /> Physical Iridium Reserve
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(pgmSummary?.total_iridium_troy_oz ?? 15000).toLocaleString()} oz
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Purity: {pgmSummary?.iridium_purity_pct ?? 99.99}% (9999 Pure)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> Physical Platinum Reserve
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {(pgmSummary?.total_platinum_troy_oz ?? 65000).toLocaleString()} oz
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Purity: {pgmSummary?.platinum_purity_pct ?? 99.995}% Fine Bullion
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-pink-400" /> Supported Green H2 Capacity
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {pgmSummary?.supported_green_h2_capacity_gw ?? 24.5} GW
              </p>
              <span className="text-[10px] text-purple-400 font-mono">
                {pgmSummary?.participating_electrolyzer_giga_grids ?? 18} Participating Giga-Grids
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Award className="w-4 h-4 text-purple-400" />
                Sovereign High-Security PGM Precious Metals Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {pgmVaults.length} Inspected Custodial Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Iridium Reserve</th>
                    <th className="pb-3 px-3">Platinum Reserve</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Hedged Capacity</th>
                    <th className="pb-3 px-3 text-right">Custodial Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {pgmVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{v.jurisdiction}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.iridium_reserve_troy_oz ?? 5000).toLocaleString()} oz</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(v.platinum_reserve_troy_oz ?? 20000).toLocaleString()} oz</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((v.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.hedged_electrolyzer_gw} GW</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                          {v.allocated_status}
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
    print("Added Phase XXVII JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXVII successfully!")
