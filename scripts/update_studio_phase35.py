import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface CentennialHarmonizationReceipt {
  success: boolean;
  harmonization_id: string;
  cluster_id: string;
  cluster_name: string;
  directives_converged: number;
  clusters_harmonized: number;
  cross_pillar_fidelity_pct: number;
  latency_microseconds: number;
  entropy_reduction_ratio: number;
  timestamp: string;
  status: string;
}"""

NEW_INTERFACES = """interface CentennialHarmonizationReceipt {
  success: boolean;
  harmonization_id: string;
  cluster_id: string;
  cluster_name: string;
  directives_converged: number;
  clusters_harmonized: number;
  cross_pillar_fidelity_pct: number;
  latency_microseconds: number;
  entropy_reduction_ratio: number;
  timestamp: string;
  status: string;
}

// Directive 101: Stellar Megastructure Shkadov Kinematic Solar Thruster Propulsion Mesh
interface ShkadovTelemetry {
  thruster_system_id: string;
  status: string;
  megastructure_architecture: string;
  heliocentric_orbital_radius_au: number;
  active_reflector_surface_km2: number;
  net_directional_thrust_newtons: number;
  solar_luminosity_intercept_pct: number;
  star_system_delta_v_per_megayear_km_s: number;
  active_statite_mirror_arrays: number;
  last_thrust_modulation_timestamp: string;
}

interface ShkadovMirror {
  mirror_id: string;
  name: string;
  location: string;
  reflector_area_km2: number;
  radiation_thrust_mn: number;
  albedo_reflectivity_pct: number;
  status: string;
}

interface ShkadovModulationReceipt {
  success: boolean;
  modulation_id: string;
  mirror_id: string;
  mirror_name: string;
  duration_hours: number;
  thrust_output_meganewtons: number;
  total_impulse_newton_seconds: number;
  albedo_efficiency_pct: number;
  trajectory_vector_arcsec: number;
  timestamp: string;
  status: string;
}

// Directive 102: Sovereign Intergalactic Reserve Basel VI Multi-Planetary Clearinghouse (IR-EX)
interface IntergalacticReserveSummary {
  reserve_clearinghouse_id: string;
  status: string;
  regulatory_framework: string;
  total_underwritten_liquidity_usd: number;
  daily_cleared_volume_usd: number;
  multi_stellar_collateral_ratio_pct: number;
  participating_stellar_empires: number;
  sovereign_intergalactic_reserve_tokens: number;
  relativistic_time_dilation_hedging_alpha: number;
  last_intergalactic_settlement_timestamp: string;
}

interface IntergalacticLiquidityPool {
  pool_id: string;
  name: string;
  counterparty: string;
  liquidity_usd: number;
  settlement_tenor_years: number;
  dilation_spread_bps: number;
  status: string;
}

interface IntergalacticSettlementReceipt {
  success: boolean;
  settlement_id: string;
  pool_id: string;
  pool_name: string;
  counterparty: string;
  settlement_usd: number;
  minted_reserve_tokens: number;
  collateral_locked_usd: number;
  tenor_years: number;
  dilation_hedge_alpha: number;
  timestamp: string;
  status: string;
}

// Directive 103: Traversable Einstein-Rosen Bridge Metric Corridor Gate & Sub-Space Perimeter
interface WormholePosture {
  perimeter_id: string;
  status: string;
  stabilization_mechanism: string;
  throat_diameter_meters: number;
  exotic_matter_density_kg_m3: number;
  traversable_mass_flux_limit_kg_s: number;
  cauchy_horizon_stability_pct: number;
  active_stabilized_macro_gates: number;
  ctc_causality_violation_margin_sigma: number;
  last_throat_stabilization_timestamp: string;
}

interface WormholeGate {
  gate_id: string;
  name: string;
  endpoint_coordinates: string;
  throat_radius_m: number;
  mass_capacity_megatons_sec: number;
  casimir_flux_density_pj: number;
  status: string;
}

interface WormholeStabilizationReceipt {
  success: boolean;
  stabilization_id: string;
  gate_id: string;
  gate_name: string;
  endpoint_coordinates: string;
  throat_radius_m: number;
  exotic_mass_injected_kg: number;
  cauchy_stability_pct: number;
  transit_capacity_megatons_sec: number;
  chronology_protection_status: string;
  timestamp: string;
  status: string;
}"""

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXV interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "centennial_kardashev_panopticon_core"'
NEW_TABS = '| "centennial_kardashev_panopticon_core"\n    | "shkadov_stellar_thruster_propulsion_grid"\n    | "intergalactic_reserve_clearinghouse"\n    | "macro_wormhole_transit_perimeter"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [centennialReceipt, setCentennialReceipt] = useState<CentennialHarmonizationReceipt | null>(null);"
NEW_STATES = """  const [centennialReceipt, setCentennialReceipt] = useState<CentennialHarmonizationReceipt | null>(null);

  // Tab 101: Shkadov Stellar Thruster States
  const [shkadovTelemetry, setShkadovTelemetry] = useState<ShkadovTelemetry | null>(null);
  const [shkadovMirrors, setShkadovMirrors] = useState<ShkadovMirror[]>([]);
  const [modulatingShkadovThrust, setModulatingShkadovThrust] = useState<boolean>(false);
  const [shkadovReceipt, setShkadovReceipt] = useState<ShkadovModulationReceipt | null>(null);

  // Tab 102: Intergalactic Reserve Clearinghouse States
  const [intergalacticSummary, setIntergalacticSummary] = useState<IntergalacticReserveSummary | null>(null);
  const [intergalacticPools, setIntergalacticPools] = useState<IntergalacticLiquidityPool[]>([]);
  const [clearingIntergalacticSettlement, setClearingIntergalacticSettlement] = useState<boolean>(false);
  const [intergalacticReceipt, setIntergalacticReceipt] = useState<IntergalacticSettlementReceipt | null>(null);

  // Tab 103: Wormhole Transit Perimeter States
  const [wormholePosture, setWormholePosture] = useState<WormholePosture | null>(null);
  const [wormholeGates, setWormholeGates] = useState<WormholeGate[]>([]);
  const [stabilizingWormholeThroat, setStabilizingWormholeThroat] = useState<boolean>(false);
  const [wormholeReceipt, setWormholeReceipt] = useState<WormholeStabilizationReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXV states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        centStatRes, centSubsRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        centStatRes, centSubsRes,
        shkadovTelRes, shkadovMirRes,
        irSumRes, irPlsRes,
        whPosRes, whGatRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/governance/centennial-panopticon/status"),
        fetch("/api/governance/centennial-panopticon/subsystems"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/governance/centennial-panopticon/status"),
        fetch("/api/governance/centennial-panopticon/subsystems"),
        fetch("/api/infrastructure/shkadov-thruster/telemetry"),
        fetch("/api/infrastructure/shkadov-thruster/mirrors"),
        fetch("/api/finance/intergalactic-reserve/summary"),
        fetch("/api/finance/intergalactic-reserve/pools"),
        fetch("/api/security/wormhole-transit/posture"),
        fetch("/api/security/wormhole-transit/gates"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (centSubsRes && centSubsRes.ok) {
        const data: CentennialSubsystem[] = await centSubsRes.json();
        setCentennialSubsystems(data);
      }"""

NEW_FETCH_SETTERS = """      if (centSubsRes && centSubsRes.ok) {
        const data: CentennialSubsystem[] = await centSubsRes.json();
        setCentennialSubsystems(data);
      }
      if (shkadovTelRes && shkadovTelRes.ok) {
        const data: ShkadovTelemetry = await shkadovTelRes.json();
        setShkadovTelemetry(data);
      }
      if (shkadovMirRes && shkadovMirRes.ok) {
        const data: ShkadovMirror[] = await shkadovMirRes.json();
        setShkadovMirrors(data);
      }
      if (irSumRes && irSumRes.ok) {
        const data: IntergalacticReserveSummary = await irSumRes.json();
        setIntergalacticSummary(data);
      }
      if (irPlsRes && irPlsRes.ok) {
        const data: IntergalacticLiquidityPool[] = await irPlsRes.json();
        setIntergalacticPools(data);
      }
      if (whPosRes && whPosRes.ok) {
        const data: WormholePosture = await whPosRes.json();
        setWormholePosture(data);
      }
      if (whGatRes && whGatRes.ok) {
        const data: WormholeGate[] = await whGatRes.json();
        setWormholeGates(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXV fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Harmonize Centennial Planetary Singularity Convergence across Directives 01-100
  const handleHarmonizeSingularity = async (clusterId: string = "cluster-ceo-01", entropyThreshold: number = 0.0001) => {
    setHarmonizingSingularity(true);
    try {
      const res = await fetch("/api/governance/centennial-panopticon/harmonize-singularity", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cluster_id: clusterId, entropy_threshold: entropyThreshold }),
      });
      if (res.ok) {
        const data: CentennialHarmonizationReceipt = await res.json();
        setCentennialReceipt(data);
      }
    } catch (err) {
      console.error("Centennial singularity harmonization failed", err);
    } finally {
      setHarmonizingSingularity(false);
    }
  };"""

NEW_HANDLERS = """  // Action: Harmonize Centennial Planetary Singularity Convergence across Directives 01-100
  const handleHarmonizeSingularity = async (clusterId: string = "cluster-ceo-01", entropyThreshold: number = 0.0001) => {
    setHarmonizingSingularity(true);
    try {
      const res = await fetch("/api/governance/centennial-panopticon/harmonize-singularity", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cluster_id: clusterId, entropy_threshold: entropyThreshold }),
      });
      if (res.ok) {
        const data: CentennialHarmonizationReceipt = await res.json();
        setCentennialReceipt(data);
      }
    } catch (err) {
      console.error("Centennial singularity harmonization failed", err);
    } finally {
      setHarmonizingSingularity(false);
    }
  };

  // Action: Modulate Shkadov Stellar Kinematic Radiation Pressure Thrust
  const handleModulateShkadovThrust = async (mirrorId: string = "mirror-helios-north-01", durationHours: number = 72.0) => {
    setModulatingShkadovThrust(true);
    try {
      const res = await fetch("/api/infrastructure/shkadov-thruster/modulate-thrust", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mirror_id: mirrorId, duration_hours: durationHours }),
      });
      if (res.ok) {
        const data: ShkadovModulationReceipt = await res.json();
        setShkadovReceipt(data);
      }
    } catch (err) {
      console.error("Shkadov stellar thrust modulation failed", err);
    } finally {
      setModulatingShkadovThrust(false);
    }
  };

  // Action: Clear Sovereign Intergalactic Basel VI Settlement Trade
  const handleClearIntergalacticSettlement = async (poolId: string = "pool-sol-alpha-centauri-01", settlementUsd: number = 5000000000.0) => {
    setClearingIntergalacticSettlement(true);
    try {
      const res = await fetch("/api/finance/intergalactic-reserve/clear-settlement", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pool_id: poolId, settlement_usd: settlementUsd }),
      });
      if (res.ok) {
        const data: IntergalacticSettlementReceipt = await res.json();
        setIntergalacticReceipt(data);
      }
    } catch (err) {
      console.error("Intergalactic settlement clearing failed", err);
    } finally {
      setClearingIntergalacticSettlement(false);
    }
  };

  // Action: Stabilize Traversable Einstein-Rosen Wormhole Throat Metric
  const handleStabilizeWormholeThroat = async (gateId: string = "gate-sol-centauri-nexus-01", exoticMassKg: number = 1.5e15) => {
    setStabilizingWormholeThroat(true);
    try {
      const res = await fetch("/api/security/wormhole-transit/stabilize-throat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ gate_id: gateId, exotic_mass_kg: exoticMassKg }),
      });
      if (res.ok) {
        const data: WormholeStabilizationReceipt = await res.json();
        setWormholeReceipt(data);
      }
    } catch (err) {
      console.error("Wormhole throat stabilization failed", err);
    } finally {
      setStabilizingWormholeThroat(false);
    }
  };"""

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXV handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
          type="button"
          data-testid="centennial-panopticon-tab"
          onClick={() => setActiveTab("centennial_kardashev_panopticon_core")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "centennial_kardashev_panopticon_core"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/10 shadow-lg shadow-yellow-500/10"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-yellow-400" />
          Centennial Sovereign Kardashev Planetary Panopticon Core
        </button>"""

NEW_NAV = """        <button
          type="button"
          data-testid="centennial-panopticon-tab"
          onClick={() => setActiveTab("centennial_kardashev_panopticon_core")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "centennial_kardashev_panopticon_core"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/10 shadow-lg shadow-yellow-500/10"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-yellow-400" />
          Centennial Sovereign Kardashev Planetary Panopticon Core
        </button>

        <button
          type="button"
          data-testid="shkadov-thruster-tab"
          onClick={() => setActiveTab("shkadov_stellar_thruster_propulsion_grid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "shkadov_stellar_thruster_propulsion_grid"
              ? "border-orange-400 text-orange-300 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-orange-400" />
          Stellar Megastructure Shkadov Kinematic Propulsion Mesh
        </button>

        <button
          type="button"
          data-testid="intergalactic-reserve-tab"
          onClick={() => setActiveTab("intergalactic_reserve_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "intergalactic_reserve_clearinghouse"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Sovereign Intergalactic Reserve Basel VI Clearinghouse
        </button>

        <button
          type="button"
          data-testid="wormhole-transit-tab"
          onClick={() => setActiveTab("macro_wormhole_transit_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "macro_wormhole_transit_perimeter"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4 text-purple-400" />
          Traversable Einstein-Rosen Wormhole Metric Corridor Gate
        </button>"""

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXV navigation buttons.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 101: Stellar Megastructure Shkadov Kinematic Solar Thruster Propulsion Mesh */}
      {activeTab === "shkadov_stellar_thruster_propulsion_grid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-orange-950/40 via-slate-900/60 to-slate-950/80 border border-orange-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-orange-500/10 text-orange-400 border border-orange-500/20">
                  Directive 101 • Stellar Megastructure Propulsion
                </span>
                <span className="flex items-center gap-1 text-[11px] text-orange-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-orange-400 animate-pulse" />
                  {shkadovTelemetry?.status ?? "STELLAR_PROPULSION_THRUST_LOCKED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-orange-400" />
                Stellar Megastructure Shkadov Kinematic Solar Thruster Propulsion Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Colossal asymmetric parabolic radiation pressure mirrors in heliocentric statite orbit at 0.45 AU reflecting solar luminosity to produce 1.85e9 N of directional thrust steering the entire star system along galactic trajectories.
              </p>
            </div>

            <button
              type="button"
              data-testid="modulate-shkadov-thrust-btn"
              onClick={() => handleModulateShkadovThrust()}
              disabled={modulatingShkadovThrust}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-orange-600 to-amber-700 hover:from-orange-500 hover:to-amber-600 text-white shadow-lg shadow-orange-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${modulatingShkadovThrust ? "animate-spin" : ""}`} />
              {modulatingShkadovThrust ? "Modulating Solar Radiation Pressure..." : "Modulate Stellar Thrust"}
            </button>
          </div>

          {/* Receipt Banner */}
          {shkadovReceipt && (
            <div
              data-testid="shkadov-modulation-receipt"
              className="p-4 rounded-xl bg-orange-950/30 border border-orange-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-orange-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Shkadov Thrust Modulation Receipt: {shkadovReceipt.modulation_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Statite Reflector: <span className="font-mono text-orange-300 font-bold">{shkadovReceipt.mirror_name}</span> | Thrust: <span className="font-mono text-amber-300 font-bold">{shkadovReceipt.thrust_output_meganewtons} MN</span> | Total Impulse: <span className="font-mono text-cyan-300 font-bold">{shkadovReceipt.total_impulse_newton_seconds.toExponential(2)} N·s</span> | Vector: <span className="font-mono text-emerald-400 font-bold">{shkadovReceipt.trajectory_vector_arcsec} arcsec</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Solar radiation pressure burn sustained for {shkadovReceipt.duration_hours}h; albedo reflectivity locked at {shkadovReceipt.albedo_efficiency_pct}%.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-orange-500/20 text-orange-300 border border-orange-500/30 whitespace-nowrap">
                {shkadovReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Net Directional Thrust</span>
              <p className="text-lg font-bold text-orange-400 mt-1 font-mono">
                {shkadovTelemetry?.net_directional_thrust_newtons != null ? `${(shkadovTelemetry.net_directional_thrust_newtons / 1e9).toFixed(2)} GN` : "1.85 GN"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Solar Radiation Pressure</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Statite Orbital Radius</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {shkadovTelemetry?.heliocentric_orbital_radius_au ?? 0.45} AU
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Heliocentric Hover Orbit</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Active Reflector Area</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {((shkadovTelemetry?.active_reflector_surface_km2 ?? 1.2e9) / 1e6).toFixed(0)}M km²
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Parabolic Mirror Fabric</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Galactic Delta-V</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {shkadovTelemetry?.star_system_delta_v_per_megayear_km_s ?? 42.5} km/s / Myr
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Kinematic System Kinematics</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <SunMedium className="w-4 h-4 text-orange-400" />
              Heliocentric Statite Parabolic Mirror Arrays
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Mirror ID</th>
                    <th className="pb-3 px-3">Statite Array Name</th>
                    <th className="pb-3 px-3">Orbital Station</th>
                    <th className="pb-3 px-3">Reflector Area</th>
                    <th className="pb-3 px-3">Thrust (MN)</th>
                    <th className="pb-3 px-3">Albedo Reflectivity</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {shkadovMirrors.map((m) => (
                    <tr key={m.mirror_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{m.mirror_id}</td>
                      <td className="py-3 px-3 text-orange-300 font-sans text-[11px] font-bold">{m.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{m.location}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(m.reflector_area_km2 / 1e6).toFixed(0)}M km²</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{m.radiation_thrust_mn} MN</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{m.albedo_reflectivity_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                          {m.status}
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

      {/* TAB 102: Sovereign Intergalactic Reserve Basel VI Multi-Planetary Clearinghouse */}
      {activeTab === "intergalactic_reserve_clearinghouse" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  Directive 102 • Basel VI Intergalactic Clearing
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  {intergalacticSummary?.status ?? "BASEL_VI_INTERGALACTIC_CLEARING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-emerald-400" />
                Sovereign Intergalactic Reserve Basel VI Multi-Planetary Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Multi-stellar reserve clearinghouse under the Basel VI Intergalactic Accord underwriting relativistic commerce, interstellar debt bonds, and deep-space liquidity pools across 18 participating stellar empires.
              </p>
            </div>

            <button
              type="button"
              data-testid="clear-intergalactic-settlement-btn"
              onClick={() => handleClearIntergalacticSettlement()}
              disabled={clearingIntergalacticSettlement}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${clearingIntergalacticSettlement ? "animate-spin" : ""}`} />
              {clearingIntergalacticSettlement ? "Clearing Basel VI Relativistic Settlement..." : "Clear Intergalactic Settlement"}
            </button>
          </div>

          {/* Receipt Banner */}
          {intergalacticReceipt && (
            <div
              data-testid="intergalactic-settle-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Intergalactic Settlement Receipt: {intergalacticReceipt.settlement_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Pool: <span className="font-mono text-emerald-300 font-bold">{intergalacticReceipt.pool_name}</span> | Counterparty: <span className="font-mono text-cyan-300 font-bold">{intergalacticReceipt.counterparty}</span> | Settlement: <span className="font-mono text-amber-300 font-bold">${(intergalacticReceipt.settlement_usd / 1e9).toFixed(2)}B USD</span> | Minted Tokens: <span className="font-mono text-emerald-400 font-bold">{intergalacticReceipt.minted_reserve_tokens.toLocaleString()} SIR</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Settlement sealed under Basel VI Intergalactic Accord; multi-stellar collateral locked at ${(intergalacticReceipt.collateral_locked_usd / 1e9).toFixed(2)}B USD with relativistic time-dilation hedge alpha {intergalacticReceipt.dilation_hedge_alpha}.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {intergalacticReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Underwritten Liquidity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                ${((intergalacticSummary?.total_underwritten_liquidity_usd ?? 240000000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Basel VI Multi-Stellar Tier-1</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Daily Cleared Volume</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                ${((intergalacticSummary?.daily_cleared_volume_usd ?? 54200000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Relativistic Daily Flow</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Collateral Coverage Ratio</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {intergalacticSummary?.multi_stellar_collateral_ratio_pct ?? 184.6}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Multi-Stellar Asset Backing</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Participating Empires</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">
                {intergalacticSummary?.participating_stellar_empires ?? 18} Empires
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Basel VI Treaty Signatories</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-emerald-400" />
              Basel VI Relativistic Interstellar Liquidity Pools
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Pool ID</th>
                    <th className="pb-3 px-3">Pool Description</th>
                    <th className="pb-3 px-3">Sovereign Counterparty</th>
                    <th className="pb-3 px-3">Liquidity (USD)</th>
                    <th className="pb-3 px-3">Tenor (Years)</th>
                    <th className="pb-3 px-3">Dilation Spread</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {intergalacticPools.map((p) => (
                    <tr key={p.pool_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{p.pool_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{p.name}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{p.counterparty}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">${(p.liquidity_usd / 1e9).toFixed(1)}B</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{p.settlement_tenor_years} ly</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">+{p.dilation_spread_bps} bps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {p.status}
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

      {/* TAB 103: Traversable Einstein-Rosen Bridge Metric Corridor Gate & Sub-Space Perimeter */}
      {activeTab === "macro_wormhole_transit_perimeter" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-purple-950/40 via-slate-900/60 to-slate-950/80 border border-purple-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/20">
                  Directive 103 • Spacetime Metric Transit Gate
                </span>
                <span className="flex items-center gap-1 text-[11px] text-purple-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-purple-400 animate-pulse" />
                  {wormholePosture?.status ?? "EINSTEIN_ROSEN_METRIC_TRANSIT_STABILIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Compass className="w-5 h-5 text-purple-400" />
                Traversable Einstein-Rosen Bridge Metric Corridor Gate &amp; Sub-Space Perimeter
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Ellis-Bronnikov traversable wormhole throat metric stabilizers sustained by negative exotic matter Casimir envelopes facilitating instantaneous multi-lightyear transit corridors with chronology protection locking.
              </p>
            </div>

            <button
              type="button"
              data-testid="stabilize-wormhole-throat-btn"
              onClick={() => handleStabilizeWormholeThroat()}
              disabled={stabilizingWormholeThroat}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-500 hover:to-indigo-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${stabilizingWormholeThroat ? "animate-spin" : ""}`} />
              {stabilizingWormholeThroat ? "Injecting Exotic Mass Casimir Flux..." : "Stabilize Wormhole Throat"}
            </button>
          </div>

          {/* Receipt Banner */}
          {wormholeReceipt && (
            <div
              data-testid="wormhole-stabilize-receipt"
              className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Wormhole Throat Stabilization Receipt: {wormholeReceipt.stabilization_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Gate: <span className="font-mono text-purple-300 font-bold">{wormholeReceipt.gate_name}</span> | Destination: <span className="font-mono text-cyan-300 font-bold">{wormholeReceipt.endpoint_coordinates}</span> | Throat Radius: <span className="font-mono text-amber-300 font-bold">{wormholeReceipt.throat_radius_m} m</span> | Cauchy Stability: <span className="font-mono text-emerald-400 font-bold">{wormholeReceipt.cauchy_stability_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Exotic negative mass injected at {wormholeReceipt.exotic_mass_injected_kg.toExponential(2)} kg; mass flux capacity verified at {wormholeReceipt.transit_capacity_megatons_sec} Mt/s under chronology protection status {wormholeReceipt.chronology_protection_status}.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30 whitespace-nowrap">
                {wormholeReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Throat Diameter</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">
                {wormholePosture?.throat_diameter_meters ?? 450.0} m
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Traversable Metric Clearance</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Exotic Mass Density</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {wormholePosture?.exotic_matter_density_kg_m3 != null ? `${wormholePosture.exotic_matter_density_kg_m3} kg/m³` : "-4.8e18 kg/m³"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Casimir Negative Vacuum Torus</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Mass Flux Capacity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {wormholePosture?.traversable_mass_flux_limit_kg_s != null ? `${(wormholePosture.traversable_mass_flux_limit_kg_s / 1e9).toFixed(1)} Mt/s` : "1.2 Mt/s"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Continuous Cargo Transit Rate</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Cauchy Stability</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {wormholePosture?.cauchy_horizon_stability_pct ?? 99.9998}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Chronology Protection Sensor</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Compass className="w-4 h-4 text-purple-400" />
              Stabilized Traversable Einstein-Rosen Gate Array
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Gate ID</th>
                    <th className="pb-3 px-3">Transit Gateway Name</th>
                    <th className="pb-3 px-3">Interstellar Endpoint</th>
                    <th className="pb-3 px-3">Throat Radius</th>
                    <th className="pb-3 px-3">Capacity (Mt/s)</th>
                    <th className="pb-3 px-3">Casimir Flux</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {wormholeGates.map((g) => (
                    <tr key={g.gate_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{g.gate_id}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{g.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{g.endpoint_coordinates}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{g.throat_radius_m} m</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{g.mass_capacity_megatons_sec} Mt/s</td>
                      <td className="py-3 px-3 text-purple-400 font-bold">{g.casimir_flux_density_pj} PJ</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                          {g.status}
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

content = content[:pos] + JSX_PANELS + content[pos:]
print("Added Phase XXXV JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXV successfully!")
