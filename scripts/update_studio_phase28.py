import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXVIII (Directives 82, 83, 84)
interfaces_to_add = """
// Directive 82: High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter
interface HfgwPosture {
  network_id: string;
  status: string;
  interferometer_medium: string;
  operating_frequency_ghz: number;
  strain_sensitivity_h: number;
  aggregate_beacon_entropy_gbps: number;
  active_cavity_nodes: number;
  spacetime_curvature_jitter_rad: number;
  electromagnetic_shielding_penetration_pct: number;
  last_beacon_pulse_timestamp: string;
}

interface HfgwInterferometer {
  node_id: string;
  name: string;
  location: string;
  cavity_length_meters: number;
  resonance_frequency_ghz: number;
  q_factor: number;
  strain_resolution: string;
  status: string;
}

interface HfgwBeaconReceipt {
  success: boolean;
  receipt_id: string;
  node_id: string;
  node_name: string;
  beacon_entropy_bits: number;
  strain_perturbation_h: number;
  spacetime_metric_hash: string;
  status: string;
  timestamp: string;
}

// Directive 83: Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
interface WaveriderTelemetry {
  hypergrid_id: string;
  status: string;
  fleet_class: string;
  cruising_speed_mach: number;
  service_ceiling_altitude_km: number;
  max_point_to_point_transit_minutes: number;
  active_waverider_airframes: number;
  daily_payload_capacity_metric_tons: number;
  thermal_protection_system: string;
  successful_orbital_reentry_rate_pct: number;
  last_flight_dispatch_timestamp: string;
}

interface WaveriderCorridor {
  corridor_id: string;
  name: string;
  origin: string;
  destination: string;
  distance_km: number;
  flight_time_minutes: number;
  assigned_airframe: string;
  status: string;
}

interface WaveriderFlightReceipt {
  success: boolean;
  receipt_id: string;
  corridor_id: string;
  corridor_name: string;
  airframe_name: string;
  payload_tons: number;
  mach_velocity: number;
  flight_time_minutes: number;
  status: string;
  timestamp: string;
}

// Directive 84: Sovereign Lunar Volatile & Polar Ice Forward Hydration Syndicate
interface LunarIceSummary {
  syndicate_id: string;
  status: string;
  custodial_extraction_site: string;
  total_extracted_polar_ice_metric_tons: number;
  electrolyzed_propellant_reserve_lh2_tons: number;
  electrolyzed_propellant_reserve_lox_tons: number;
  syndicate_valuation_usd: number;
  cleared_orbital_hydration_hedging_usd: number;
  ice_purity_pct: number;
  participating_lunar_orbital_gateways: number;
  supported_deep_space_missions: number;
  last_custodial_audit_timestamp: string;
}

interface LunarIceReserve {
  reserve_id: string;
  name: string;
  location: string;
  extracted_water_ice_tons: number;
  stored_lh2_tons: number;
  valuation_usd: number;
  cryo_containment_temp_kelvin: number;
  status: string;
}

interface LunarIceClearingReceipt {
  success: boolean;
  receipt_id: string;
  reserve_id: string;
  reserve_name: string;
  settlement_usd: number;
  water_ice_metric_tons_allocated: number;
  equivalent_lh2_tons: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = """interface CatalystClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  iridium_oz_allocated: number;
  platinum_oz_allocated: number;
  status: string;
  timestamp: string;
}"""

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXVIII interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_platinum_iridium_depository"'
active_tab_replacement = """| "sovereign_platinum_iridium_depository"
    | "hfgw_gravitational_wave_cryptographic_perimeter"
    | "hypersonic_waverider_logistics_hypergrid"
    | "sovereign_lunar_ice_hydration_syndicate\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXVIII
states_anchor = "const [pgmReceipt, setPgmReceipt] = useState<CatalystClearingReceipt | null>(null);"
states_to_add = """
  // Tab 82: HFGW Cryptographic Perimeter States
  const [hfgwPosture, setHfgwPosture] = useState<HfgwPosture | null>(null);
  const [hfgwInterferometers, setHfgwInterferometers] = useState<HfgwInterferometer[]>([]);
  const [emittingBeacon, setEmittingBeacon] = useState<boolean>(false);
  const [hfgwReceipt, setHfgwReceipt] = useState<HfgwBeaconReceipt | null>(null);

  // Tab 83: Hypersonic WaveRider Logistics Hyper-Grid States
  const [waveriderTelemetry, setWaveriderTelemetry] = useState<WaveriderTelemetry | null>(null);
  const [waveriderCorridors, setWaveriderCorridors] = useState<WaveriderCorridor[]>([]);
  const [dispatchingFlight, setDispatchingFlight] = useState<boolean>(false);
  const [waveriderReceipt, setWaveriderReceipt] = useState<WaveriderFlightReceipt | null>(null);

  // Tab 84: Sovereign Lunar Polar Ice Hydration Syndicate States
  const [lunarIceSummary, setLunarIceSummary] = useState<LunarIceSummary | null>(null);
  const [lunarIceReserves, setLunarIceReserves] = useState<LunarIceReserve[]>([]);
  const [settlingHydration, setSettlingHydration] = useState<boolean>(false);
  const [lunarIceReceipt, setLunarIceReceipt] = useState<LunarIceClearingReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXVIII states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (pgmVltRes && pgmVltRes.ok) {
        const data: PgmVault[] = await pgmVltRes.json();
        setPgmVaults(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXVIII Directives 82, 83, 84
      const [
        hfgwPosRes, hfgwIntRes,
        wvrTelRes, wvrCorRes,
        iceSumRes, iceResRes,
      ] = await Promise.all([
        fetch("/api/security/hfgw-cryptographic-perimeter/posture"),
        fetch("/api/security/hfgw-cryptographic-perimeter/interferometers"),
        fetch("/api/infrastructure/hypersonic-waverider/telemetry"),
        fetch("/api/infrastructure/hypersonic-waverider/corridors"),
        fetch("/api/finance/sovereign-lunar-ice/summary"),
        fetch("/api/finance/sovereign-lunar-ice/reserves"),
      ]);
      if (hfgwPosRes && hfgwPosRes.ok) {
        const data: HfgwPosture = await hfgwPosRes.json();
        setHfgwPosture(data);
      }
      if (hfgwIntRes && hfgwIntRes.ok) {
        const data: HfgwInterferometer[] = await hfgwIntRes.json();
        setHfgwInterferometers(data);
      }
      if (wvrTelRes && wvrTelRes.ok) {
        const data: WaveriderTelemetry = await wvrTelRes.json();
        setWaveriderTelemetry(data);
      }
      if (wvrCorRes && wvrCorRes.ok) {
        const data: WaveriderCorridor[] = await wvrCorRes.json();
        setWaveriderCorridors(data);
      }
      if (iceSumRes && iceSumRes.ok) {
        const data: LunarIceSummary = await iceSumRes.json();
        setLunarIceSummary(data);
      }
      if (iceResRes && iceResRes.ok) {
        const data: LunarIceReserve[] = await iceResRes.json();
        setLunarIceReserves(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXVIII data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXVIII
handlers_anchor = """  // Action: Settle Platinum-Iridium PEM Electrolyzer Catalyst Forward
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

handlers_to_add = """
  // Action: Emit Relativistic Spacetime Cryptographic Beacon
  const handleGenerateSpacetimeBeacon = async (nodeId: string = "hfgw-node-geneva-cern-01", bits: number = 4096) => {
    setEmittingBeacon(true);
    try {
      const res = await fetch("/api/security/hfgw-cryptographic-perimeter/generate-spacetime-beacon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, entropy_bits: bits }),
      });
      if (res.ok) {
        const data: HfgwBeaconReceipt = await res.json();
        setHfgwReceipt(data);
      }
    } catch (err) {
      console.error("HFGW spacetime beacon generation failed", err);
    } finally {
      setEmittingBeacon(false);
    }
  };

  // Action: Dispatch Sub-Orbital Hypersonic WaveRider Flight
  const handleDispatchHypersonicFlight = async (corridorId: string = "waverider-corridor-tokyo-frankfurt-01", payloadTons: number = 15.0) => {
    setDispatchingFlight(true);
    try {
      const res = await fetch("/api/infrastructure/hypersonic-waverider/dispatch-flight", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ corridor_id: corridorId, payload_tons: payloadTons }),
      });
      if (res.ok) {
        const data: WaveriderFlightReceipt = await res.json();
        setWaveriderReceipt(data);
      }
    } catch (err) {
      console.error("Hypersonic flight dispatch failed", err);
    } finally {
      setDispatchingFlight(false);
    }
  };

  // Action: Settle Lunar Polar Ice Hydration Forward
  const handleSettleLunarHydrationForward = async (reserveId: string = "lunar-ice-res-shackleton-01", amountUsd: number = 45000000.0, waterIceTons: number = 750.0) => {
    setSettlingHydration(true);
    try {
      const res = await fetch("/api/finance/sovereign-lunar-ice/settle-hydration-forward", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reserve_id: reserveId, settlement_usd: amountUsd, water_ice_tons: waterIceTons }),
      });
      if (res.ok) {
        const data: LunarIceClearingReceipt = await res.json();
        setLunarIceReceipt(data);
      }
    } catch (err) {
      console.error("Lunar hydration forward settlement failed", err);
    } finally {
      setSettlingHydration(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXVIII handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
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

nav_to_add = """
        <button
          type="button"
          data-testid="hfgw-cryptographic-perimeter-tab"
          onClick={() => setActiveTab("hfgw_gravitational_wave_cryptographic_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hfgw_gravitational_wave_cryptographic_perimeter"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-indigo-400" />
          High-Frequency Gravitational Wave Cryptographic Perimeter
        </button>

        <button
          type="button"
          data-testid="hypersonic-waverider-tab"
          onClick={() => setActiveTab("hypersonic_waverider_logistics_hypergrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hypersonic_waverider_logistics_hypergrid"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Send className="w-4 h-4 text-rose-400" />
          Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
        </button>

        <button
          type="button"
          data-testid="sovereign-lunar-ice-syndicate-tab"
          onClick={() => setActiveTab("sovereign_lunar_ice_hydration_syndicate")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_lunar_ice_hydration_syndicate"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-cyan-400" />
          Sovereign Lunar Polar Ice Hydration Syndicate &amp; Propellant Depository
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXVIII navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 82, 83, 84
jsx_panels = """
      {/* TAB 82: High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter */}
      {activeTab === "hfgw_gravitational_wave_cryptographic_perimeter" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                  DIRECTIVE 82: HFGW CRYPTOGRAPHIC PERIMETER
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {hfgwPosture?.status ?? "RELATIVISTIC_SPACETIME_BEACON_SYNCHRONIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-indigo-400" />
                High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter &amp; Relativistic Spacetime Beacon
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Gigahertz-frequency microwave cavity interferometer network generating spacetime strain perturbation keys (h = 1.2e-31) immune to electromagnetic shielding, Faraday attenuation, and interstellar noise.
              </p>
            </div>

            <button
              type="button"
              data-testid="generate-spacetime-beacon-btn"
              onClick={() => handleGenerateSpacetimeBeacon()}
              disabled={emittingBeacon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-600 to-purple-700 hover:from-indigo-500 hover:to-purple-600 text-white shadow-lg shadow-indigo-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${emittingBeacon ? "animate-spin" : ""}`} />
              {emittingBeacon ? "Modulating Spacetime Metric..." : "Emit Spacetime Cryptographic Beacon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {hfgwReceipt && (
            <div
              data-testid="hfgw-beacon-receipt"
              className="p-4 rounded-xl bg-indigo-950/30 border border-indigo-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Spacetime Beacon Receipt: {hfgwReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Cavity Node: <span className="font-mono text-indigo-300 font-bold">{hfgwReceipt.node_name}</span> | Beacon Entropy: <span className="font-mono text-cyan-300 font-bold">{hfgwReceipt.beacon_entropy_bits} bits</span> | Metric Hash: <span className="font-mono text-emerald-300 font-bold">{hfgwReceipt.spacetime_metric_hash.slice(0, 18)}...</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Spacetime strain modulation confirmed; 100% penetration across underground Faraday shields; relativistic entropy broadcast across global nodes.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 whitespace-nowrap">
                {hfgwReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-indigo-400" /> Aggregate Beacon Entropy
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {hfgwPosture?.aggregate_beacon_entropy_gbps ?? 65.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Frequency: {hfgwPosture?.operating_frequency_ghz ?? 2.45} GHz Microwave Cavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Spacetime Strain Sensitivity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                h = 1.2e-31
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Superconducting Levitated Nanospheres
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Lock className="w-3.5 h-3.5 text-purple-400" /> EM Shielding Penetration
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {hfgwPosture?.electromagnetic_shielding_penetration_pct ?? 100.0}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Curvature Jitter: 4.1e-18 rad
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-pink-400" /> Active Cavity Nodes
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {hfgwPosture?.active_cavity_nodes ?? 16} Facilities
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Global Relativistic Mesh
              </span>
            </div>
          </div>

          {/* Interferometers Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-indigo-400" />
                Underground Resonant Microwave Cavity Interferometers
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {hfgwInterferometers.length} Synchronized Nodes
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Length</th>
                    <th className="pb-3 px-3">Frequency</th>
                    <th className="pb-3 px-3">Quality Factor (Q)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {hfgwInterferometers.map((i) => (
                    <tr key={i.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{i.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{i.name}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{i.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{i.cavity_length_meters} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{i.resonance_frequency_ghz} GHz</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{(i.q_factor ?? 4.8e10).toExponential(1)}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                          {i.status}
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

      {/* TAB 83: Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid */}
      {activeTab === "hypersonic_waverider_logistics_hypergrid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-rose-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-rose-500/20 text-rose-300 border border-rose-500/30">
                  DIRECTIVE 83: HYPERSONIC WAVERIDER HYPER-GRID
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {waveriderTelemetry?.status ?? "SUB_ORBITAL_CORRIDORS_CLEAR"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Send className="w-5 h-5 text-rose-400" />
                Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Mach 14.2 scramjet wave-riding sub-orbital autonomous shuttle fleet cruising at 42.0 km altitude, delivering mission-critical quantum ASICs and emergency materials anywhere on Earth in under 45 minutes.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-waverider-flight-btn"
              onClick={() => handleDispatchHypersonicFlight()}
              disabled={dispatchingFlight}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-orange-700 hover:from-rose-500 hover:to-orange-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingFlight ? "animate-spin" : ""}`} />
              {dispatchingFlight ? "Launching Scramjet WaveRider..." : "Dispatch Hypersonic Flight"}
            </button>
          </div>

          {/* Receipt Banner */}
          {waveriderReceipt && (
            <div
              data-testid="waverider-flight-receipt"
              className="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Hypersonic Flight Dispatch Receipt: {waveriderReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Corridor: <span className="font-mono text-rose-300 font-bold">{waveriderReceipt.corridor_name}</span> | Airframe: <span className="font-mono text-amber-300 font-bold">{waveriderReceipt.airframe_name}</span> | Velocity: <span className="font-mono text-cyan-300 font-bold">Mach {waveriderReceipt.mach_velocity}</span> | ETA: <span className="font-mono text-emerald-300 font-bold">{waveriderReceipt.flight_time_minutes} min</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Scramjet ignition nominal; compression lift boundary layer stabilized; sub-orbital trajectory locked to spaceport glidepath.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30 whitespace-nowrap">
                {waveriderReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Crosshair className="w-3.5 h-3.5 text-rose-400" /> Cruising Speed
              </span>
              <p className="text-2xl font-black text-rose-300 font-mono">
                Mach {waveriderTelemetry?.cruising_speed_mach ?? 14.2}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                ~17,400 km/h Sub-Orbital Cruise
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-cyan-400" /> Max Global Transit
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {waveriderTelemetry?.max_point_to_point_transit_minutes ?? 42.5} min
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Any Continental Point &lt; 45m
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Re-entry Success Rate
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {waveriderTelemetry?.successful_orbital_reentry_rate_pct ?? 100.0}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Thermal Shield: ZrB2-SiC Ultra-High Temp
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Send className="w-3.5 h-3.5 text-emerald-400" /> Active WaveRider Fleet
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {waveriderTelemetry?.active_waverider_airframes ?? 24} Airframes
              </p>
              <span className="text-[10px] text-rose-400 font-mono">
                Daily Capacity: {waveriderTelemetry?.daily_payload_capacity_metric_tons ?? 380.0} t/day
              </span>
            </div>
          </div>

          {/* Corridors Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Send className="w-4 h-4 text-rose-400" />
                Sub-Orbital WaveRider Point-to-Point Hyper-Corridors
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {waveriderCorridors.length} Verified Flight Trajectories
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Corridor ID</th>
                    <th className="pb-3 px-3">Corridor Name</th>
                    <th className="pb-3 px-3">Origin</th>
                    <th className="pb-3 px-3">Destination</th>
                    <th className="pb-3 px-3">Distance</th>
                    <th className="pb-3 px-3">Flight Time</th>
                    <th className="pb-3 px-3">Airframe</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {waveriderCorridors.map((c) => (
                    <tr key={c.corridor_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.corridor_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{c.origin}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{c.destination}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(c.distance_km ?? 10000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.flight_time_minutes} min</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[10px] font-bold">{c.assigned_airframe}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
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

      {/* TAB 84: Sovereign Lunar Volatile & Polar Ice Forward Hydration Syndicate */}
      {activeTab === "sovereign_lunar_ice_hydration_syndicate" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  DIRECTIVE 84: LUNAR ICE HYDRATION SYNDICATE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {lunarIceSummary?.status ?? "POLAR_VOLATILE_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-cyan-400" />
                Sovereign Lunar Volatile &amp; Polar Ice Forward Hydration Syndicate &amp; Propellant Depository
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Shackleton Crater Permanently Shadowed Region custodial ice reserve holding 85,000 metric tons of extracted volatile ice, underwriting $4.85B USD in orbital hydration liquidity and deep-space cryogenic propellant forward contracts.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-lunar-hydration-btn"
              onClick={() => handleSettleLunarHydrationForward()}
              disabled={settlingHydration}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-teal-700 hover:from-cyan-500 hover:to-teal-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingHydration ? "animate-spin" : ""}`} />
              {settlingHydration ? "Allocating Polar Volatiles..." : "Settle Lunar Hydration Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {lunarIceReceipt && (
            <div
              data-testid="lunar-ice-settle-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Lunar Hydration Forward Settlement Receipt: {lunarIceReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Reserve Silo: <span className="font-mono text-cyan-300 font-bold">{lunarIceReceipt.reserve_name}</span> | Allocated Ice: <span className="font-mono text-amber-300 font-bold">{lunarIceReceipt.water_ice_metric_tons_allocated} t</span> | Equivalent LH2: <span className="font-mono text-emerald-300 font-bold">{lunarIceReceipt.equivalent_lh2_tons} t</span> | Cleared: <span className="font-mono text-purple-300 font-bold">${(lunarIceReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Cryogenic containment verified at 38 Kelvin; physical custody assigned to orbital gateway propellant transfer manifold.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {lunarIceReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-cyan-400" /> Syndicate Valuation
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                ${((lunarIceSummary?.syndicate_valuation_usd ?? 4850000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((lunarIceSummary?.cleared_orbital_hydration_hedging_usd ?? 1920000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Waves className="w-3.5 h-3.5 text-teal-400" /> Extracted Polar Ice
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {(lunarIceSummary?.total_extracted_polar_ice_metric_tons ?? 85000).toLocaleString()} t
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Ice Purity: {lunarIceSummary?.ice_purity_pct ?? 99.85}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-pink-400" /> Cryogenic LH2 Propellant
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {(lunarIceSummary?.electrolyzed_propellant_reserve_lh2_tons ?? 9444).toLocaleString()} t
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                LOX Reserve: {(lunarIceSummary?.electrolyzed_propellant_reserve_lox_tons ?? 75556).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-indigo-400" /> Supported Deep Space Missions
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {lunarIceSummary?.supported_deep_space_missions ?? 36} Missions
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                {lunarIceSummary?.participating_lunar_orbital_gateways ?? 14} Orbital Gateways
              </span>
            </div>
          </div>

          {/* Reserves Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Waves className="w-4 h-4 text-cyan-400" />
                Shackleton &amp; South Pole Cryogenic Ice Silos
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {lunarIceReserves.length} PSR Mining Depots
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Reserve ID</th>
                    <th className="pb-3 px-3">Silo Name</th>
                    <th className="pb-3 px-3">Lunar Coordinates</th>
                    <th className="pb-3 px-3">Extracted Ice</th>
                    <th className="pb-3 px-3">Stored LH2</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Temp (K)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {lunarIceReserves.map((r) => (
                    <tr key={r.reserve_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{r.reserve_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{r.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{r.location}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{(r.extracted_water_ice_tons ?? 10000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(r.stored_lh2_tons ?? 1000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((r.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{r.cryo_containment_temp_kelvin} K</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {r.status}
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
    print("Added Phase XXVIII JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXVIII successfully!")
