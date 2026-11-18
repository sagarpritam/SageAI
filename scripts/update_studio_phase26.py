import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXVI (Directives 76, 77, 78)
interfaces_to_add = """
// Directive 76: Neutrino Flux Deep-Earth Tomography
interface NeutrinoTomographyPosture {
  network_id: string;
  status: string;
  detector_medium: string;
  total_target_mass_kilotons: number;
  energy_threshold_mev: number;
  spatial_resolution_km: number;
  active_deep_cavern_observatories: number;
  detected_geoneutrino_events_per_day: number;
  subterranean_density_anomalies_mapped: number;
  last_tomography_inversion_timestamp: string;
}

interface NeutrinoObservatory {
  obs_id: string;
  name: string;
  location: string;
  depth_mwe: number;
  scintillator_mass_kt: number;
  background_rejection_pct: number;
  status: string;
}

interface NeutrinoTomographyReceipt {
  success: boolean;
  receipt_id: string;
  obs_id: string;
  obs_name: string;
  target_mantle_layer: string;
  flux_rate_per_cm2_s: number;
  anomalies_resolved: number;
  status: string;
  timestamp: string;
}

// Directive 77: Orbital Kinetic Space Elevator Tether
interface OrbitalElevatorTelemetry {
  tether_system_id: string;
  status: string;
  tether_length_km: number;
  material_composition: string;
  tensile_strength_gigapascals: number;
  payload_capacity_tons_per_day: number;
  climber_cruise_speed_kmh: number;
  geostationary_counterweight_mass_kt: number;
  cost_reduction_over_rocketry_pct: number;
  active_climber_carriages: number;
  last_transit_hoist_timestamp: string;
}

interface SpaceElevatorClimber {
  climber_id: string;
  name: string;
  altitude_km: number;
  payload_tons: number;
  power_transmission: string;
  velocity_kmh: number;
  status: string;
}

interface ElevatorHoistReceipt {
  success: boolean;
  receipt_id: string;
  climber_id: string;
  climber_name: string;
  payload_metric_tons: number;
  orbital_destination: string;
  transit_efficiency_pct: number;
  status: string;
  timestamp: string;
}

// Directive 78: Sovereign Deep-Sea Cobalt-Nickel Depository
interface CobaltNickelSummary {
  depository_id: string;
  status: string;
  total_stock_cobalt_nickel_tons: number;
  depository_valuation_usd: number;
  cleared_hedging_volume_usd: number;
  cobalt_metric_tons: number;
  nickel_class1_metric_tons: number;
  nodule_provenance: string;
  participating_battery_gigafactories: number;
  average_ore_grade_combined_pct: number;
  last_depository_audit_timestamp: string;
}

interface CobaltNickelVault {
  vault_id: string;
  name: string;
  location: string;
  cobalt_tons: number;
  nickel_tons: number;
  smelting_readiness: string;
  audit_standard: string;
  status: string;
}

interface CobaltNickelHedgingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  cobalt_tons_allocated: number;
  nickel_tons_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = "interface NeodymiumOfftakeReceipt {\n  success: boolean;\n  receipt_id: string;\n  vault_id: string;\n  vault_name: string;\n  settlement_usd: number;\n  ndfeb_metric_tons_allocated: number;\n  status: string;\n  timestamp: string;\n}"

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXVI interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_neodymium_depository"'
active_tab_replacement = """| "sovereign_neodymium_depository"
    | "neutrino_flux_deep_earth_tomography"
    | "orbital_kinetic_space_elevator_tether"
    | "sovereign_cobalt_nickel_depository\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXVI
states_anchor = "const [neodymiumReceipt, setNeodymiumReceipt] = useState<NeodymiumOfftakeReceipt | null>(null);"
states_to_add = """
  // Tab 76: Neutrino Flux Deep-Earth Tomography States
  const [neutrinoPosture, setNeutrinoPosture] = useState<NeutrinoTomographyPosture | null>(null);
  const [neutrinoObservatories, setNeutrinoObservatories] = useState<NeutrinoObservatory[]>([]);
  const [sweepingNeutrino, setSweepingNeutrino] = useState<boolean>(false);
  const [neutrinoReceipt, setNeutrinoReceipt] = useState<NeutrinoTomographyReceipt | null>(null);

  // Tab 77: Orbital Space Elevator Tether States
  const [elevatorTelemetry, setElevatorTelemetry] = useState<OrbitalElevatorTelemetry | null>(null);
  const [elevatorClimbers, setElevatorClimbers] = useState<SpaceElevatorClimber[]>([]);
  const [hoistingElevator, setHoistingElevator] = useState<boolean>(false);
  const [elevatorReceipt, setElevatorReceipt] = useState<ElevatorHoistReceipt | null>(null);

  // Tab 78: Sovereign Cobalt-Nickel Depository States
  const [noduleSummary, setNoduleSummary] = useState<CobaltNickelSummary | null>(null);
  const [noduleVaults, setNoduleVaults] = useState<CobaltNickelVault[]>([]);
  const [settlingNoduleHedging, setSettlingNoduleHedging] = useState<boolean>(false);
  const [noduleReceipt, setNoduleReceipt] = useState<CobaltNickelHedgingReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXVI states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (neoVltRes && neoVltRes.ok) {
        const data: NeodymiumVault[] = await neoVltRes.json();
        setNeodymiumVaults(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXVI Directives 76, 77, 78
      const [
        neuPosRes, neuObsRes,
        eleTelRes, eleClmRes,
        nodSumRes, nodVltRes,
      ] = await Promise.all([
        fetch("/api/security/neutrino-flux-tomography/posture"),
        fetch("/api/security/neutrino-flux-tomography/observatories"),
        fetch("/api/infrastructure/orbital-space-elevator/telemetry"),
        fetch("/api/infrastructure/orbital-space-elevator/climbers"),
        fetch("/api/finance/sovereign-cobalt-nickel-depository/summary"),
        fetch("/api/finance/sovereign-cobalt-nickel-depository/vaults"),
      ]);
      if (neuPosRes && neuPosRes.ok) {
        const data: NeutrinoTomographyPosture = await neuPosRes.json();
        setNeutrinoPosture(data);
      }
      if (neuObsRes && neuObsRes.ok) {
        const data: NeutrinoObservatory[] = await neuObsRes.json();
        setNeutrinoObservatories(data);
      }
      if (eleTelRes && eleTelRes.ok) {
        const data: OrbitalElevatorTelemetry = await eleTelRes.json();
        setElevatorTelemetry(data);
      }
      if (eleClmRes && eleClmRes.ok) {
        const data: SpaceElevatorClimber[] = await eleClmRes.json();
        setElevatorClimbers(data);
      }
      if (nodSumRes && nodSumRes.ok) {
        const data: CobaltNickelSummary = await nodSumRes.json();
        setNoduleSummary(data);
      }
      if (nodVltRes && nodVltRes.ok) {
        const data: CobaltNickelVault[] = await nodVltRes.json();
        setNoduleVaults(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXVI data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXVI
handlers_anchor = """  // Action: Settle Permanent Magnet Offtake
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

handlers_to_add = """
  // Action: Sweep Neutrino Flux Deep-Earth Tomography
  const handleSweepNeutrinoTomography = async (obsId: string = "neutrino-obs-gran-sasso-01", layer: string = "Core-Mantle Boundary D'' Layer") => {
    setSweepingNeutrino(true);
    try {
      const res = await fetch("/api/security/neutrino-flux-tomography/sweep-tomography", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ obs_id: obsId, target_layer: layer }),
      });
      if (res.ok) {
        const data: NeutrinoTomographyReceipt = await res.json();
        setNeutrinoReceipt(data);
      }
    } catch (err) {
      console.error("Neutrino tomography sweep failed", err);
    } finally {
      setSweepingNeutrino(false);
    }
  };

  // Action: Hoist Orbital Payload via Space Elevator Tether
  const handleHoistElevatorPayload = async (climberId: string = "climber-maglev-hyperion-01", payloadTons: number = 85.0, destination: string = "Geostationary Apex Anchor (35,786 km)") => {
    setHoistingElevator(true);
    try {
      const res = await fetch("/api/infrastructure/orbital-space-elevator/hoist-payload", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ climber_id: climberId, payload_tons: payloadTons, destination }),
      });
      if (res.ok) {
        const data: ElevatorHoistReceipt = await res.json();
        setElevatorReceipt(data);
      }
    } catch (err) {
      console.error("Elevator payload hoist failed", err);
    } finally {
      setHoistingElevator(false);
    }
  };

  // Action: Settle Deep-Sea Cobalt-Nickel Hedging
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

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXVI handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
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

nav_to_add = """
        <button
          type="button"
          data-testid="neutrino-flux-tomography-tab"
          onClick={() => setActiveTab("neutrino_flux_deep_earth_tomography")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "neutrino_flux_deep_earth_tomography"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Eye className="w-4 h-4 text-purple-400" />
          Neutrino Flux Deep-Earth Tomography Mesh
        </button>

        <button
          type="button"
          data-testid="space-elevator-tether-tab"
          onClick={() => setActiveTab("orbital_kinetic_space_elevator_tether")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "orbital_kinetic_space_elevator_tether"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-sky-400" />
          Equatorial Carbon Nanotube Orbital Space Elevator
        </button>

        <button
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

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXVI navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 76, 77, 78
jsx_panels = """
      {/* TAB 76: Neutrino Flux Deep-Earth Tomography & Subterranean Sensor Mesh */}
      {activeTab === "neutrino_flux_deep_earth_tomography" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  DIRECTIVE 76: NEUTRINO FLUX TOMOGRAPHY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {neutrinoPosture?.status ?? "NEUTRINO_MANTLE_INVERSION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Eye className="w-5 h-5 text-purple-400" />
                Neutrino Flux Deep-Earth Tomography &amp; Subterranean Geoneutrino Sensor Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Ultra-deep kiloton linear alkylbenzene scintillation detector array mapping mantle density anomalies, core-mantle boundary perturbations, and detecting unannounced subterranean mass shifts at 12.5 km spatial resolution.
              </p>
            </div>

            <button
              type="button"
              data-testid="sweep-neutrino-tomography-btn"
              onClick={() => handleSweepNeutrinoTomography()}
              disabled={sweepingNeutrino}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-500 hover:to-indigo-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${sweepingNeutrino ? "animate-spin" : ""}`} />
              {sweepingNeutrino ? "Inverting Mantle Flux..." : "Sweep Geoneutrino Tomography"}
            </button>
          </div>

          {/* Receipt Banner */}
          {neutrinoReceipt && (
            <div
              data-testid="neutrino-tomography-receipt"
              className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Mantle Density Inversion Receipt: {neutrinoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Observatory: <span className="font-mono text-purple-300 font-bold">{neutrinoReceipt.obs_name}</span> | Target Layer: <span className="font-mono text-cyan-300 font-bold">{neutrinoReceipt.target_mantle_layer}</span> | Resolved Anomalies: <span className="font-mono text-amber-300 font-bold">{neutrinoReceipt.anomalies_resolved}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Inverse beta decay coincident signal filtered; geoneutrino flux verified at 4.2e6 /cm²·s with 99.98% background muon rejection.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30 whitespace-nowrap">
                {neutrinoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-purple-400" /> Target Scintillator Mass
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {(neutrinoPosture?.total_target_mass_kilotons ?? 150.0).toLocaleString()} kt
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Ultra-Pure Linear Alkylbenzene
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-cyan-400" /> Spatial Resolution
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {neutrinoPosture?.spatial_resolution_km ?? 12.5} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Threshold: {neutrinoPosture?.energy_threshold_mev ?? 1.8} MeV
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Geoneutrino Event Rate
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {neutrinoPosture?.detected_geoneutrino_events_per_day ?? 420.0} /day
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {neutrinoPosture?.active_deep_cavern_observatories ?? 8} Underground Facilities
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Mapped Mantle Anomalies
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {neutrinoPosture?.subterranean_density_anomalies_mapped ?? 34} Zones
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Core-Mantle Boundary D'' Layer
              </span>
            </div>
          </div>

          {/* Observatories Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Eye className="w-4 h-4 text-purple-400" />
                Deep Subterranean Kiloton Neutrino Observatories
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {neutrinoObservatories.length} Ultra-Shielded Physics Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Observatory ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Depth (m.w.e.)</th>
                    <th className="pb-3 px-3">Target Mass</th>
                    <th className="pb-3 px-3">Muon Rejection</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {neutrinoObservatories.map((o) => (
                    <tr key={o.obs_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{o.obs_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{o.name}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{o.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(o.depth_mwe ?? 3000).toLocaleString()} mwe</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{o.scintillator_mass_kt ?? 30.0} kt</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{o.background_rejection_pct ?? 99.98}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                          {o.status}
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

      {/* TAB 77: Equatorial Carbon Nanotube Orbital Space Elevator Tether */}
      {activeTab === "orbital_kinetic_space_elevator_tether" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-sky-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                  DIRECTIVE 77: ORBITAL SPACE ELEVATOR
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {elevatorTelemetry?.status ?? "TETHER_DYNAMIC_TENSION_STABLE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-sky-400" />
                Equatorial Carbon Nanotube Orbital Elevator Tether &amp; High-Tensile Space Logistics HyperLoop
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                36,000 km continuous carbon nanotube-boron nitride composite tether dynamically anchored to an equatorial mobile ocean platform, hoisting 500 tons of orbital payload per day at 99.2% cost reduction over rocketry.
              </p>
            </div>

            <button
              type="button"
              data-testid="hoist-elevator-climber-btn"
              onClick={() => handleHoistElevatorPayload()}
              disabled={hoistingElevator}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${hoistingElevator ? "animate-spin" : ""}`} />
              {hoistingElevator ? "Accelerating MagLev Climber..." : "Hoist Orbital Space Payload"}
            </button>
          </div>

          {/* Receipt Banner */}
          {elevatorReceipt && (
            <div
              data-testid="elevator-hoist-receipt"
              className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Orbital Space Elevator Hoist Receipt: {elevatorReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Climber: <span className="font-mono text-sky-300 font-bold">{elevatorReceipt.climber_name}</span> | Payload Mass: <span className="font-mono text-emerald-300 font-bold">{elevatorReceipt.payload_metric_tons} Tons</span> | Destination: <span className="font-mono text-cyan-300 font-bold">{elevatorReceipt.orbital_destination}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Free-electron laser wireless power beaming locked; MagLev ascent efficiency verified at 99.2% over conventional launch.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                {elevatorReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-sky-400" /> Tether Continuous Length
              </span>
              <p className="text-2xl font-black text-sky-300 font-mono">
                {(elevatorTelemetry?.tether_length_km ?? 36000).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Tensile Strength: {elevatorTelemetry?.tensile_strength_gigapascals ?? 130.0} GPa
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-cyan-400" /> Daily Hoist Throughput
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {elevatorTelemetry?.payload_capacity_tons_per_day ?? 500.0} t/day
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Cost Reduction: {elevatorTelemetry?.cost_reduction_over_rocketry_pct ?? 99.2}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Climber Cruise Speed
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {elevatorTelemetry?.climber_cruise_speed_kmh ?? 450.0} km/h
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {elevatorTelemetry?.active_climber_carriages ?? 6} Active Carriages
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Apex Counterweight
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {(elevatorTelemetry?.geostationary_counterweight_mass_kt ?? 1500.0).toLocaleString()} kt
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Captured Asteroid Tether Anchor
              </span>
            </div>
          </div>

          {/* Climbers Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-sky-400" />
                Active MagLev Space Elevator Climbers
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {elevatorClimbers.length} Superconducting MagLev Transits
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Climber ID</th>
                    <th className="pb-3 px-3">Carriage Name</th>
                    <th className="pb-3 px-3">Current Altitude</th>
                    <th className="pb-3 px-3">Payload Mass</th>
                    <th className="pb-3 px-3">Power Mode</th>
                    <th className="pb-3 px-3">Ascent Velocity</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {elevatorClimbers.map((c) => (
                    <tr key={c.climber_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.climber_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-sky-300 font-bold">{(c.altitude_km ?? 10000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.payload_tons ?? 85.0} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{c.power_transmission}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.velocity_kmh ?? 450.0} km/h</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                          {c.status}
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

      {/* TAB 78: Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository */}
      {activeTab === "sovereign_cobalt_nickel_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-blue-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-blue-500/20 text-blue-300 border border-blue-500/30">
                  DIRECTIVE 78: STRATEGIC COBALT-NICKEL DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {noduleSummary?.status ?? "SEABED_NODULE_CRITICAL_MINERALS_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Anchor className="w-5 h-5 text-blue-400" />
                Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository &amp; Forward Smelting Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody warehouse network holding 40,000 metric tons of battery-grade cobalt and Class 1 nickel extracted under ISA exploration regulations, clearing $3.2B USD in physical forward hedging for EV battery cell gigafactories.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-cobalt-nickel-btn"
              onClick={() => handleSettleCobaltNickelHedging()}
              disabled={settlingNoduleHedging}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-blue-600 to-indigo-700 hover:from-blue-500 hover:to-indigo-600 text-white shadow-lg shadow-blue-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingNoduleHedging ? "animate-spin" : ""}`} />
              {settlingNoduleHedging ? "Clearing Minerals Forward..." : "Settle Cobalt-Nickel Hedging"}
            </button>
          </div>

          {/* Receipt Banner */}
          {noduleReceipt && (
            <div
              data-testid="cobalt-nickel-settle-receipt"
              className="p-4 rounded-xl bg-blue-950/30 border border-blue-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-blue-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Polymetallic Nodule Hedging Settlement Receipt: {noduleReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Vault: <span className="font-mono text-blue-300 font-bold">{noduleReceipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(noduleReceipt.settlement_usd ?? 65000000).toLocaleString()} USD</span> | Cobalt: <span className="font-mono text-cyan-300 font-bold">{noduleReceipt.cobalt_tons_allocated ?? 75.0} t</span> | Nickel: <span className="font-mono text-amber-300 font-bold">{noduleReceipt.nickel_tons_allocated ?? 325.0} t</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    ISA environmental chain of custody attested; hydrometallurgical refining readiness verified for Class 1 sulfate production.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-blue-500/20 text-blue-300 border border-blue-500/30 whitespace-nowrap">
                {noduleReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-blue-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                ${((noduleSummary?.depository_valuation_usd || 3.2e9) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((noduleSummary?.cleared_hedging_volume_usd || 1.28e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Anchor className="w-3.5 h-3.5 text-cyan-400" /> Total Critical Metals
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(noduleSummary?.total_stock_cobalt_nickel_tons ?? 40000).toLocaleString()} Tons
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Nickel: {(noduleSummary?.nickel_class1_metric_tons ?? 31500).toLocaleString()} t | Cobalt: {(noduleSummary?.cobalt_metric_tons ?? 8500).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-indigo-400" /> Participating Gigafactories
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {noduleSummary?.participating_battery_gigafactories ?? 22} Battery Plants
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Clarion-Clipperton Zone (CCZ)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Average Combined Ore Grade
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {noduleSummary?.average_ore_grade_combined_pct ?? 3.25}% Ni+Co
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                ISA Environmental Traceability Certified
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Anchor className="w-4 h-4 text-blue-400" />
                Deep-Sea Polymetallic Nodule Custody Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {noduleVaults.length} Strategic Smelting Terminals
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Cobalt Stock</th>
                    <th className="pb-3 px-3">Nickel Stock</th>
                    <th className="pb-3 px-3">Smelting Readiness</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {noduleVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-blue-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.cobalt_tons ?? 2000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(v.nickel_tons ?? 8000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.smelting_readiness}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_standard}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-blue-500/10 text-blue-400 border border-blue-500/30">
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
    print("Added Phase XXVI JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXVI successfully!")
