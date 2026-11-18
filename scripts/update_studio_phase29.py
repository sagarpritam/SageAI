import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXIX (Directives 85, 86, 87)
interfaces_to_add = """
// Directive 85: Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh
interface GraserPosture {
  defense_mesh_id: string;
  status: string;
  lasing_medium: string;
  photon_energy_kev: number;
  pulse_peak_power_terawatts: number;
  effective_range_km: number;
  active_graser_turrets: number;
  targeting_tracking_jitter_microrad: number;
  atmospheric_penetration_bloom_suppression_pct: number;
  last_intercept_test_timestamp: string;
}

interface GraserEmitter {
  emitter_id: string;
  name: string;
  location: string;
  storage_capacity_nanograms_positrons: number;
  coherent_flux_density_w_cm2: number;
  optical_cavity_type: string;
  status: string;
}

interface GraserPulseReceipt {
  success: boolean;
  receipt_id: string;
  emitter_id: string;
  emitter_name: string;
  photon_energy_kev: number;
  coherent_511kev_megajoules: number;
  target_ablation_status: string;
  status: string;
  timestamp: string;
}

// Directive 86: Terrestrial-to-Orbital Laser Thermal Propulsion Highway
interface LaserPropulsionTelemetry {
  propulsion_highway_id: string;
  status: string;
  laser_technology: string;
  operating_wavelength_microns: number;
  aggregate_beamed_power_gigawatts: number;
  launcher_specific_impulse_seconds: number;
  payload_to_leo_cost_usd_per_kg: number;
  active_ground_phased_arrays: number;
  adaptive_optics_strehl_ratio: number;
  daily_orbital_launch_capacity_metric_tons: number;
  last_beam_launch_timestamp: string;
}

interface LaserArray {
  array_id: string;
  name: string;
  location: string;
  beamed_power_gw: number;
  emitter_elements_count: number;
  target_leo_inclination_deg: number;
  status: string;
}

interface LaserBeamReceipt {
  success: boolean;
  receipt_id: string;
  array_id: string;
  array_name: string;
  payload_metric_tons: number;
  beamed_power_gw: number;
  specific_impulse_s: number;
  status: string;
  timestamp: string;
}

// Directive 87: Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse
interface AsteroidClearingSummary {
  clearinghouse_id: string;
  status: string;
  total_custodial_asteroid_mass_million_tons: number;
  assayed_platinum_group_tons: number;
  assayed_high_purity_nickel_tons: number;
  clearinghouse_valuation_usd: number;
  cleared_forward_settlements_usd: number;
  participating_aerospace_smelters: number;
  active_orbital_assay_drones: number;
  spectral_survey_verification_standard: string;
  last_custodial_assay_timestamp: string;
}

interface AsteroidReserve {
  asteroid_id: string;
  name: string;
  spectral_class: string;
  semi_major_axis_au: number;
  estimated_mass_million_tons: number;
  platinum_reserve_tons: number;
  nickel_reserve_million_tons: number;
  valuation_usd: number;
  status: string;
}

interface AsteroidVoucherReceipt {
  success: boolean;
  receipt_id: string;
  asteroid_id: string;
  asteroid_name: string;
  settlement_usd: number;
  platinum_tons_allocated: number;
  nickel_tons_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = """interface LunarIceClearingReceipt {
  success: boolean;
  receipt_id: string;
  reserve_id: string;
  reserve_name: string;
  settlement_usd: number;
  water_ice_metric_tons_allocated: number;
  equivalent_lh2_tons: number;
  status: string;
  timestamp: string;
}"""

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXIX interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_lunar_ice_hydration_syndicate"'
active_tab_replacement = """| "sovereign_lunar_ice_hydration_syndicate"
    | "antimatter_graser_directed_energy_mesh"
    | "laser_thermal_propulsion_highway"
    | "sovereign_asteroid_platinum_nickel_clearing\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXIX
states_anchor = "const [lunarIceReceipt, setLunarIceReceipt] = useState<LunarIceClearingReceipt | null>(null);"
states_to_add = """
  // Tab 85: Antimatter Graser Defense Mesh States
  const [graserPosture, setGraserPosture] = useState<GraserPosture | null>(null);
  const [graserEmitters, setGraserEmitters] = useState<GraserEmitter[]>([]);
  const [firingGraser, setFiringGraser] = useState<boolean>(false);
  const [graserReceipt, setGraserReceipt] = useState<GraserPulseReceipt | null>(null);

  // Tab 86: Laser Thermal Propulsion Highway States
  const [laserPropulsionTelemetry, setLaserPropulsionTelemetry] = useState<LaserPropulsionTelemetry | null>(null);
  const [laserArrays, setLaserArrays] = useState<LaserArray[]>([]);
  const [beamingLaser, setBeamingLaser] = useState<boolean>(false);
  const [laserReceipt, setLaserReceipt] = useState<LaserBeamReceipt | null>(null);

  // Tab 87: Sovereign Asteroid Platinum-Nickel Clearinghouse States
  const [asteroidSummary, setAsteroidSummary] = useState<AsteroidClearingSummary | null>(null);
  const [asteroids, setAsteroids] = useState<AsteroidReserve[]>([]);
  const [settlingAsteroidVoucher, setSettlingAsteroidVoucher] = useState<boolean>(false);
  const [asteroidReceipt, setAsteroidReceipt] = useState<AsteroidVoucherReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXIX states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (iceResRes && iceResRes.ok) {
        const data: LunarIceReserve[] = await iceResRes.json();
        setLunarIceReserves(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXIX Directives 85, 86, 87
      const [
        grsPosRes, grsEmtRes,
        lsrTelRes, lsrArrRes,
        astSumRes, astAstRes,
      ] = await Promise.all([
        fetch("/api/security/antimatter-graser/posture"),
        fetch("/api/security/antimatter-graser/emitters"),
        fetch("/api/infrastructure/laser-thermal-propulsion/telemetry"),
        fetch("/api/infrastructure/laser-thermal-propulsion/arrays"),
        fetch("/api/finance/sovereign-asteroid-clearing/summary"),
        fetch("/api/finance/sovereign-asteroid-clearing/asteroids"),
      ]);
      if (grsPosRes && grsPosRes.ok) {
        const data: GraserPosture = await grsPosRes.json();
        setGraserPosture(data);
      }
      if (grsEmtRes && grsEmtRes.ok) {
        const data: GraserEmitter[] = await grsEmtRes.json();
        setGraserEmitters(data);
      }
      if (lsrTelRes && lsrTelRes.ok) {
        const data: LaserPropulsionTelemetry = await lsrTelRes.json();
        setLaserPropulsionTelemetry(data);
      }
      if (lsrArrRes && lsrArrRes.ok) {
        const data: LaserArray[] = await lsrArrRes.json();
        setLaserArrays(data);
      }
      if (astSumRes && astSumRes.ok) {
        const data: AsteroidClearingSummary = await astSumRes.json();
        setAsteroidSummary(data);
      }
      if (astAstRes && astAstRes.ok) {
        const data: AsteroidReserve[] = await astAstRes.json();
        setAsteroids(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXIX data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXIX
handlers_anchor = """  // Action: Settle Lunar Polar Ice Hydration Forward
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

handlers_to_add = """
  // Action: Fire Coherent 511 keV Gamma-Ray Laser Pulse
  const handleFireGraserPulse = async (emitterId: string = "graser-emitter-maunakea-01", azimuth: number = 142.5, elevation: number = 68.2) => {
    setFiringGraser(true);
    try {
      const res = await fetch("/api/security/antimatter-graser/fire-pulse", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ emitter_id: emitterId, target_azimuth: azimuth, target_elevation: elevation }),
      });
      if (res.ok) {
        const data: GraserPulseReceipt = await res.json();
        setGraserReceipt(data);
      }
    } catch (err) {
      console.error("Graser pulse fire failed", err);
    } finally {
      setFiringGraser(false);
    }
  };

  // Action: Beam Laser Thermal Propulsion Launch
  const handleBeamLaserPropulsion = async (arrayId: string = "laser-array-atacama-01", payloadTons: number = 22.5) => {
    setBeamingLaser(true);
    try {
      const res = await fetch("/api/infrastructure/laser-thermal-propulsion/beam-propulsion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ array_id: arrayId, payload_tons: payloadTons }),
      });
      if (res.ok) {
        const data: LaserBeamReceipt = await res.json();
        setLaserReceipt(data);
      }
    } catch (err) {
      console.error("Laser propulsion beaming failed", err);
    } finally {
      setBeamingLaser(false);
    }
  };

  // Action: Settle Asteroid Metallic Offtake Voucher
  const handleSettleAsteroidVoucher = async (asteroidId: string = "nea-1986-da-01", amountUsd: number = 85000000.0, platTons: number = 35.0, nickTons: number = 42000.0) => {
    setSettlingAsteroidVoucher(true);
    try {
      const res = await fetch("/api/finance/sovereign-asteroid-clearing/settle-voucher", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ asteroid_id: asteroidId, settlement_usd: amountUsd, platinum_tons: platTons, nickel_tons: nickTons }),
      });
      if (res.ok) {
        const data: AsteroidVoucherReceipt = await res.json();
        setAsteroidReceipt(data);
      }
    } catch (err) {
      console.error("Asteroid voucher settlement failed", err);
    } finally {
      setSettlingAsteroidVoucher(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXIX handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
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

nav_to_add = """
        <button
          type="button"
          data-testid="antimatter-graser-tab"
          onClick={() => setActiveTab("antimatter_graser_directed_energy_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "antimatter_graser_directed_energy_mesh"
              ? "border-red-400 text-red-300 bg-red-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Crosshair className="w-4 h-4 text-red-400" />
          Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh
        </button>

        <button
          type="button"
          data-testid="laser-thermal-propulsion-tab"
          onClick={() => setActiveTab("laser_thermal_propulsion_highway")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "laser_thermal_propulsion_highway"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Terrestrial-to-Orbital Laser Thermal Propulsion Highway
        </button>

        <button
          type="button"
          data-testid="sovereign-asteroid-clearing-tab"
          onClick={() => setActiveTab("sovereign_asteroid_platinum_nickel_clearing")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_asteroid_platinum_nickel_clearing"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-emerald-400" />
          Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXIX navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 85, 86, 87
jsx_panels = """
      {/* TAB 85: Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh */}
      {activeTab === "antimatter_graser_directed_energy_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-red-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-red-500/20 text-red-300 border border-red-500/30">
                  DIRECTIVE 85: ANTIMATTER GRASER DEFENSE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {graserPosture?.status ?? "GAMMA_RAY_LASER_PERIMETER_ARMED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Crosshair className="w-5 h-5 text-red-400" />
                Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh &amp; Relativistic Interceptor
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Positronium Bose-Einstein Condensate annihilation producing coherent 511 keV monochromatic gamma-ray pulses at 145 Terawatts peak power, vaporizing hypersonic, orbital, and ballistic threats at light-speed over 12,500 km range.
              </p>
            </div>

            <button
              type="button"
              data-testid="fire-graser-pulse-btn"
              onClick={() => handleFireGraserPulse()}
              disabled={firingGraser}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-500 hover:to-rose-600 text-white shadow-lg shadow-red-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${firingGraser ? "animate-spin" : ""}`} />
              {firingGraser ? "Annihilating Positrons..." : "Fire Coherent Graser Pulse"}
            </button>
          </div>

          {/* Receipt Banner */}
          {graserReceipt && (
            <div
              data-testid="graser-pulse-receipt"
              className="p-4 rounded-xl bg-red-950/30 border border-red-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-red-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Graser Pulse Fire Receipt: {graserReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Defense Station: <span className="font-mono text-red-300 font-bold">{graserReceipt.emitter_name}</span> | Energy: <span className="font-mono text-cyan-300 font-bold">{graserReceipt.photon_energy_kev} keV</span> | Energy Yield: <span className="font-mono text-amber-300 font-bold">{graserReceipt.coherent_511kev_megajoules} MJ</span> | Target Status: <span className="font-mono text-emerald-300 font-bold">{graserReceipt.target_ablation_status}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Relativistic Bragg crystal reflection verified; sub-picosecond gamma burst delivered with zero atmospheric blooming.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-red-500/20 text-red-300 border border-red-500/30 whitespace-nowrap">
                {graserReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-red-400" /> Pulse Peak Power
              </span>
              <p className="text-2xl font-black text-red-300 font-mono">
                {graserPosture?.pulse_peak_power_terawatts ?? 145.0} TW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Photon Energy: {graserPosture?.photon_energy_kev ?? 511.0} keV Annihilation
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Crosshair className="w-3.5 h-3.5 text-cyan-400" /> Effective Range
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(graserPosture?.effective_range_km ?? 12500).toLocaleString()} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Atmospheric Bloom Suppression: {graserPosture?.atmospheric_penetration_bloom_suppression_pct ?? 99.4}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Tracking Jitter
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {graserPosture?.targeting_tracking_jitter_microrad ?? 0.08} μrad
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Relativistic Bragg Crystal Cavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-purple-400" /> Active Graser Turrets
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {graserPosture?.active_graser_turrets ?? 12} Turrets
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Global High-Altitude Mountain Rings
              </span>
            </div>
          </div>

          {/* Emitters Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Crosshair className="w-4 h-4 text-red-400" />
                High-Altitude Antimatter Annihilation Graser Stations
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {graserEmitters.length} Fortified Surface Stations
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Emitter ID</th>
                    <th className="pb-3 px-3">Station Name</th>
                    <th className="pb-3 px-3">Location &amp; Altitude</th>
                    <th className="pb-3 px-3">Positron Mass</th>
                    <th className="pb-3 px-3">Flux Density</th>
                    <th className="pb-3 px-3">Resonator Optics</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {graserEmitters.map((e) => (
                    <tr key={e.emitter_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{e.emitter_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{e.name}</td>
                      <td className="py-3 px-3 text-red-300 font-sans text-[11px] font-bold">{e.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{e.storage_capacity_nanograms_positrons} ng</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(e.coherent_flux_density_w_cm2 ?? 4.2e14).toExponential(1)} W/cm²</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[10px] font-bold">{e.optical_cavity_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-red-500/10 text-red-400 border border-red-500/30">
                          {e.status}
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

      {/* TAB 86: Terrestrial-to-Orbital Laser Thermal Propulsion Highway */}
      {activeTab === "laser_thermal_propulsion_highway" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 86: LASER PROPULSION HIGHWAY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {laserPropulsionTelemetry?.status ?? "BEAM_POWERED_ORBITAL_LAUNCH_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-amber-400" />
                Terrestrial-to-Orbital Laser Thermal Propulsion Highway &amp; Beamed Energy Launcher
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Multi-gigawatt phased fiber array coherent beam combination (CBC) beaming 8.5 GW of continuous infrared propulsion energy to hydrogen thermal rocket engines, achieving 1,250s Isp at $45/kg payload launch economics to LEO.
              </p>
            </div>

            <button
              type="button"
              data-testid="beam-laser-propulsion-btn"
              onClick={() => handleBeamLaserPropulsion()}
              disabled={beamingLaser}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${beamingLaser ? "animate-spin" : ""}`} />
              {beamingLaser ? "Beaming 8.5 GW Energy..." : "Beam Laser Propulsion Launch"}
            </button>
          </div>

          {/* Receipt Banner */}
          {laserReceipt && (
            <div
              data-testid="laser-propulsion-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Laser Propulsion Beaming Receipt: {laserReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Array Terminal: <span className="font-mono text-amber-300 font-bold">{laserReceipt.array_name}</span> | Beamed Power: <span className="font-mono text-cyan-300 font-bold">{laserReceipt.beamed_power_gw} GW</span> | Payload: <span className="font-mono text-emerald-300 font-bold">{laserReceipt.payload_metric_tons} t</span> | Specific Impulse: <span className="font-mono text-pink-300 font-bold">{laserReceipt.specific_impulse_s} s</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Adaptive optics wavefront locked at Strehl ratio 0.94; thermal heat exchanger reached 2,800 K; clean orbital insertion verified.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {laserReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Aggregate Beamed Power
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {laserPropulsionTelemetry?.aggregate_beamed_power_gigawatts ?? 8.5} GW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Wavelength: {laserPropulsionTelemetry?.operating_wavelength_microns ?? 1.064} μm Fiber Laser
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-cyan-400" /> Specific Impulse (Isp)
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {laserPropulsionTelemetry?.launcher_specific_impulse_seconds ?? 1250.0} s
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Pure Hydrogen Reaction Mass (No LOX)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> LEO Launch Cost
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${laserPropulsionTelemetry?.payload_to_leo_cost_usd_per_kg ?? 45.0} /kg
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Strehl Ratio: {laserPropulsionTelemetry?.adaptive_optics_strehl_ratio ?? 0.94}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-indigo-400" /> Daily Launch Capacity
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {laserPropulsionTelemetry?.daily_orbital_launch_capacity_metric_tons ?? 520.0} t/day
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                {laserPropulsionTelemetry?.active_ground_phased_arrays ?? 16} Phased Optical Terminals
              </span>
            </div>
          </div>

          {/* Arrays Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-amber-400" />
                Coherent Fiber Phased Laser Ascent Arrays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {laserArrays.length} High-Power Optical Terminals
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Array ID</th>
                    <th className="pb-3 px-3">Terminal Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Power</th>
                    <th className="pb-3 px-3">Elements</th>
                    <th className="pb-3 px-3">LEO Inclination</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {laserArrays.map((a) => (
                    <tr key={a.array_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{a.array_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{a.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{a.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{a.beamed_power_gw} GW</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(a.emitter_elements_count ?? 50000).toLocaleString()}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{a.target_leo_inclination_deg}°</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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

      {/* TAB 87: Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse */}
      {activeTab === "sovereign_asteroid_platinum_nickel_clearing" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 87: ASTEROID COMMODITY CLEARINGHOUSE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {asteroidSummary?.status ?? "ORBITAL_METALLIC_OFFTAKE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-emerald-400" />
                Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse &amp; Assay Custody
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Custodial clearinghouse backing 450M metric tons of surveyed metallic M-type near-Earth asteroid cores, guaranteeing forward smelter offtake contracts for 2,800 tons of platinum-group metals and 32M tons of Class-1 nickel.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-asteroid-voucher-btn"
              onClick={() => handleSettleAsteroidVoucher()}
              disabled={settlingAsteroidVoucher}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingAsteroidVoucher ? "animate-spin" : ""}`} />
              {settlingAsteroidVoucher ? "Allocating Asteroid Core..." : "Settle Asteroid Offtake Voucher"}
            </button>
          </div>

          {/* Receipt Banner */}
          {asteroidReceipt && (
            <div
              data-testid="asteroid-voucher-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Asteroid Offtake Voucher Receipt: {asteroidReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Asteroid: <span className="font-mono text-emerald-300 font-bold">{asteroidReceipt.asteroid_name}</span> | Platinum Allocated: <span className="font-mono text-cyan-300 font-bold">{asteroidReceipt.platinum_tons_allocated} t</span> | Nickel Allocated: <span className="font-mono text-amber-300 font-bold">{(asteroidReceipt.nickel_tons_allocated).toLocaleString()} t</span> | Cleared: <span className="font-mono text-purple-300 font-bold">${(asteroidReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Spectral optical polarimetry verified; orbital mining concession rights assigned to orbital manufacturing consortium.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {asteroidReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Clearinghouse Valuation
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${((asteroidSummary?.clearinghouse_valuation_usd ?? 7200000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Offtake: ${((asteroidSummary?.cleared_forward_settlements_usd ?? 2850000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-cyan-400" /> Custodial Asteroid Mass
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(asteroidSummary?.total_custodial_asteroid_mass_million_tons ?? 450).toLocaleString()} Mt
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Platinum Assayed: {(asteroidSummary?.assayed_platinum_group_tons ?? 2800).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> High-Purity Nickel Reserve
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {((asteroidSummary?.assayed_high_purity_nickel_tons ?? 32000000) / 1e6).toFixed(1)} Mt
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Standard: SmassII-M Type Optical Polarimetry
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-purple-400" /> Participating Smelters
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {asteroidSummary?.participating_aerospace_smelters ?? 16} Smelters
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                {asteroidSummary?.active_orbital_assay_drones ?? 32} Autonomous Assay Drones
              </span>
            </div>
          </div>

          {/* Asteroids Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Scale className="w-4 h-4 text-emerald-400" />
                Custodial Metallic M-Type Near-Earth Asteroid Offtake Concessions
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {asteroids.length} Surveyed Orbital Assets
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Asteroid ID</th>
                    <th className="pb-3 px-3">Concession Name</th>
                    <th className="pb-3 px-3">Spectral Class</th>
                    <th className="pb-3 px-3">Semi-Major Axis</th>
                    <th className="pb-3 px-3">Platinum Yield</th>
                    <th className="pb-3 px-3">Nickel Yield</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {asteroids.map((ast) => (
                    <tr key={ast.asteroid_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ast.asteroid_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{ast.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{ast.spectral_class}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{ast.semi_major_axis_au} AU</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{(ast.platinum_reserve_tons ?? 500).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{ast.nickel_reserve_million_tons} Mt</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">${((ast.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ast.status}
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
    print("Added Phase XXIX JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXIX successfully!")
