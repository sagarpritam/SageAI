import re

studio_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces for Phase XXX (Directives 88, 89, 90)
interfaces_to_add = """
// Directive 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
interface CasimirPosture {
  beacon_system_id: string;
  status: string;
  cavity_architecture: string;
  operating_gap_nanometers: number;
  entropy_sampling_rate_gbps: number;
  vacuum_negative_energy_density_j_m3: number;
  active_microcavity_dies: number;
  quantum_indeterminacy_purity_pct: number;
  thermal_noise_suppression_db: number;
  last_entropy_sample_timestamp: string;
}

interface CasimirCavity {
  cavity_id: string;
  name: string;
  location: string;
  gap_nm: number;
  modulation_frequency_ghz: number;
  entropy_rate_gbps: number;
  status: string;
}

interface CasimirSampleReceipt {
  success: boolean;
  receipt_id: string;
  cavity_id: string;
  cavity_name: string;
  entropy_bits_sampled: number;
  vacuum_negative_energy_density_j_m3: number;
  quantum_entropy_hash: string;
  status: string;
  timestamp: string;
}

// Directive 89: Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh
interface MagnetosphereTelemetry {
  mesh_id: string;
  status: string;
  superconductor_material: string;
  orbital_induction_altitude_km: number;
  magnetic_dipole_moment_t_m3: number;
  deflected_solar_wind_flux_pct: number;
  atmospheric_loss_rate_reduction_pct: number;
  active_superconducting_loop_nodes: number;
  stored_magnetic_energy_terajoules: number;
  cryogenic_cooling_temp_kelvin: number;
  last_field_modulation_timestamp: string;
}

interface MagnetosphereCoil {
  coil_id: string;
  name: string;
  orbital_plane: string;
  current_capacity_megaamps: number;
  magnetic_field_strength_tesla: number;
  cryocooling_efficiency_cop: number;
  status: string;
}

interface MagnetosphereModulationReceipt {
  success: boolean;
  receipt_id: string;
  coil_id: string;
  coil_name: string;
  current_delta_megaamps: number;
  deflection_boundary_km: number;
  solar_wind_pressure_npa: number;
  status: string;
  timestamp: string;
}

// Directive 90: Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse
interface FusionFuelSummary {
  clearinghouse_id: string;
  status: string;
  regulatory_framework: string;
  total_custodial_deuterium_kg: number;
  total_custodial_helium3_kg: number;
  aggregate_thermal_energy_petajoules: number;
  clearinghouse_valuation_usd: number;
  cleared_power_purchase_hedging_usd: number;
  deuterium_purity_pct: number;
  helium3_purity_pct: number;
  participating_fusion_giga_reactors: number;
  last_custodial_assay_timestamp: string;
}

interface FusionVault {
  vault_id: string;
  name: string;
  jurisdiction: string;
  deuterium_kg: number;
  helium3_kg: number;
  valuation_usd: number;
  containment_type: string;
  status: string;
}

interface FusionClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  deuterium_kg_allocated: number;
  helium3_kg_allocated: number;
  status: string;
  timestamp: string;
}
"""

target_interface_anchor = """interface AsteroidVoucherReceipt {
  success: boolean;
  receipt_id: string;
  asteroid_id: string;
  asteroid_name: string;
  settlement_usd: number;
  platinum_tons_allocated: number;
  nickel_tons_allocated: number;
  status: string;
  timestamp: string;
}"""

if target_interface_anchor in content:
    content = content.replace(target_interface_anchor, target_interface_anchor + "\n" + interfaces_to_add)
    print("Added Phase XXX interfaces.")
else:
    raise Exception("Target interface anchor not found")

# 2. Add Tab types to activeTab union
active_tab_anchor = '| "sovereign_asteroid_platinum_nickel_clearing"'
active_tab_replacement = """| "sovereign_asteroid_platinum_nickel_clearing"
    | "casimir_cavity_vacuum_entropy_beacon"
    | "planetary_artificial_magnetosphere_mesh"
    | "sovereign_fusion_fuel_clearinghouse\""""

if active_tab_anchor in content:
    content = content.replace(active_tab_anchor, active_tab_replacement, 1)
    print("Extended activeTab union.")
else:
    raise Exception("activeTab anchor not found")

# 3. Add States for Phase XXX
states_anchor = "const [asteroidReceipt, setAsteroidReceipt] = useState<AsteroidVoucherReceipt | null>(null);"
states_to_add = """
  // Tab 88: Casimir Cavity Vacuum Entropy Beacon States
  const [casimirPosture, setCasimirPosture] = useState<CasimirPosture | null>(null);
  const [casimirCavities, setCasimirCavities] = useState<CasimirCavity[]>([]);
  const [samplingCasimir, setSamplingCasimir] = useState<boolean>(false);
  const [casimirReceipt, setCasimirReceipt] = useState<CasimirSampleReceipt | null>(null);

  // Tab 89: Planetary Artificial Magnetosphere Mesh States
  const [magnetosphereTelemetry, setMagnetosphereTelemetry] = useState<MagnetosphereTelemetry | null>(null);
  const [magnetosphereCoils, setMagnetosphereCoils] = useState<MagnetosphereCoil[]>([]);
  const [modulatingMagnetosphere, setModulatingMagnetosphere] = useState<boolean>(false);
  const [magnetosphereReceipt, setMagnetosphereReceipt] = useState<MagnetosphereModulationReceipt | null>(null);

  // Tab 90: Sovereign Fusion Fuel Basel III Clearinghouse States
  const [fusionSummary, setFusionSummary] = useState<FusionFuelSummary | null>(null);
  const [fusionVaults, setFusionVaults] = useState<FusionVault[]>([]);
  const [settlingFusionForward, setSettlingFusionForward] = useState<boolean>(false);
  const [fusionReceipt, setFusionReceipt] = useState<FusionClearingReceipt | null>(null);"""

if states_anchor in content:
    content = content.replace(states_anchor, states_anchor + "\n" + states_to_add)
    print("Added Phase XXX states.")
else:
    raise Exception("states anchor not found")

# 4. Add data fetch in fetchCbdcLiquidity
fetch_anchor = """      if (astAstRes && astAstRes.ok) {
        const data: AsteroidReserve[] = await astAstRes.json();
        setAsteroids(data);
      }"""

fetch_to_add = """
      // Fetch Phase XXX Directives 88, 89, 90
      const [
        casPosRes, casCavRes,
        magTelRes, magColRes,
        fusSumRes, fusVltRes,
      ] = await Promise.all([
        fetch("/api/security/casimir-vacuum-entropy/posture"),
        fetch("/api/security/casimir-vacuum-entropy/cavities"),
        fetch("/api/infrastructure/planetary-magnetosphere/telemetry"),
        fetch("/api/infrastructure/planetary-magnetosphere/coils"),
        fetch("/api/finance/sovereign-fusion-fuel/summary"),
        fetch("/api/finance/sovereign-fusion-fuel/vaults"),
      ]);
      if (casPosRes && casPosRes.ok) {
        const data: CasimirPosture = await casPosRes.json();
        setCasimirPosture(data);
      }
      if (casCavRes && casCavRes.ok) {
        const data: CasimirCavity[] = await casCavRes.json();
        setCasimirCavities(data);
      }
      if (magTelRes && magTelRes.ok) {
        const data: MagnetosphereTelemetry = await magTelRes.json();
        setMagnetosphereTelemetry(data);
      }
      if (magColRes && magColRes.ok) {
        const data: MagnetosphereCoil[] = await magColRes.json();
        setMagnetosphereCoils(data);
      }
      if (fusSumRes && fusSumRes.ok) {
        const data: FusionFuelSummary = await fusSumRes.json();
        setFusionSummary(data);
      }
      if (fusVltRes && fusVltRes.ok) {
        const data: FusionVault[] = await fusVltRes.json();
        setFusionVaults(data);
      }"""

if fetch_anchor in content:
    content = content.replace(fetch_anchor, fetch_anchor + "\n" + fetch_to_add)
    print("Added Phase XXX data fetching.")
else:
    raise Exception("fetch anchor not found")

# 5. Add action handlers for Phase XXX
handlers_anchor = """  // Action: Settle Asteroid Metallic Offtake Voucher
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

handlers_to_add = """
  // Action: Sample Casimir Cavity Quantum Vacuum Zero-Point Entropy
  const handleSampleCasimirEntropy = async (cavityId: string = "casimir-die-zurich-01", bits: number = 8192) => {
    setSamplingCasimir(true);
    try {
      const res = await fetch("/api/security/casimir-vacuum-entropy/sample-entropy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cavity_id: cavityId, bits: bits }),
      });
      if (res.ok) {
        const data: CasimirSampleReceipt = await res.json();
        setCasimirReceipt(data);
      }
    } catch (err) {
      console.error("Casimir vacuum entropy sampling failed", err);
    } finally {
      setSamplingCasimir(false);
    }
  };

  // Action: Modulate Planetary Artificial Magnetosphere Field Induction
  const handleModulateMagnetosphereField = async (coilId: string = "mag-coil-equatorial-alpha-01", delta: number = 2.5) => {
    setModulatingMagnetosphere(true);
    try {
      const res = await fetch("/api/infrastructure/planetary-magnetosphere/modulate-field", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ coil_id: coilId, current_delta: delta }),
      });
      if (res.ok) {
        const data: MagnetosphereModulationReceipt = await res.json();
        setMagnetosphereReceipt(data);
      }
    } catch (err) {
      console.error("Magnetosphere field modulation failed", err);
    } finally {
      setModulatingMagnetosphere(false);
    }
  };

  // Action: Settle Basel III Sovereign Fusion Fuel Forward
  const handleSettleFusionFuelForward = async (vaultId: string = "fusion-vault-cadarache-01", amountUsd: number = 65000000.0, deutKg: number = 120.0, he3Kg: number = 45.0) => {
    setSettlingFusionForward(true);
    try {
      const res = await fetch("/api/finance/sovereign-fusion-fuel/settle-forward", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, deuterium_kg: deutKg, helium3_kg: he3Kg }),
      });
      if (res.ok) {
        const data: FusionClearingReceipt = await res.json();
        setFusionReceipt(data);
      }
    } catch (err) {
      console.error("Fusion fuel forward settlement failed", err);
    } finally {
      setSettlingFusionForward(false);
    }
  };"""

if handlers_anchor in content:
    content = content.replace(handlers_anchor, handlers_anchor + "\n" + handlers_to_add)
    print("Added Phase XXX handlers.")
else:
    raise Exception("handlers anchor not found")

# 6. Add navigation buttons
nav_anchor = """        <button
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

nav_to_add = """
        <button
          type="button"
          data-testid="casimir-vacuum-entropy-tab"
          onClick={() => setActiveTab("casimir_cavity_vacuum_entropy_beacon")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "casimir_cavity_vacuum_entropy_beacon"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Lock className="w-4 h-4 text-violet-400" />
          Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
        </button>

        <button
          type="button"
          data-testid="planetary-magnetosphere-tab"
          onClick={() => setActiveTab("planetary_artificial_magnetosphere_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "planetary_artificial_magnetosphere_mesh"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-sky-400" />
          Planetary Artificial Magnetosphere Superconducting Induction Mesh
        </button>

        <button
          type="button"
          data-testid="sovereign-fusion-fuel-tab"
          onClick={() => setActiveTab("sovereign_fusion_fuel_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_fusion_fuel_clearinghouse"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-amber-400" />
          Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Clearinghouse
        </button>"""

if nav_anchor in content:
    content = content.replace(nav_anchor, nav_anchor + "\n" + nav_to_add)
    print("Added Phase XXX navigation buttons.")
else:
    raise Exception("nav anchor not found")

# 7. Add JSX Panels for Tabs 88, 89, 90
jsx_panels = """
      {/* TAB 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon */}
      {activeTab === "casimir_cavity_vacuum_entropy_beacon" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-violet-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  DIRECTIVE 88: CASIMIR VACUUM ENTROPY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {casimirPosture?.status ?? "ZERO_POINT_FLUCTUATION_HARVESTING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Lock className="w-5 h-5 text-violet-400" />
                Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon &amp; Zero-Point Entropy Generator
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Sub-10nm dynamic Casimir microcavity arrays harvesting quantum electrodynamic zero-point vacuum fluctuations at 120.0 Gbps entropy rate with 99.99999% quantum indeterminacy purity and 84.5 dB thermal noise suppression.
              </p>
            </div>

            <button
              type="button"
              data-testid="sample-casimir-entropy-btn"
              onClick={() => handleSampleCasimirEntropy()}
              disabled={samplingCasimir}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${samplingCasimir ? "animate-spin" : ""}`} />
              {samplingCasimir ? "Sampling Zero-Point Field..." : "Sample Quantum Vacuum Entropy"}
            </button>
          </div>

          {/* Receipt Banner */}
          {casimirReceipt && (
            <div
              data-testid="casimir-sample-receipt"
              className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Vacuum Entropy Sampling Receipt: {casimirReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Cavity Die: <span className="font-mono text-violet-300 font-bold">{casimirReceipt.cavity_name}</span> | Sampled Bits: <span className="font-mono text-cyan-300 font-bold">{casimirReceipt.entropy_bits_sampled} bits</span> | Negative Energy: <span className="font-mono text-pink-300 font-bold">{casimirReceipt.vacuum_negative_energy_density_j_m3} J/m³</span> | Hash: <span className="font-mono text-emerald-300 font-bold">{casimirReceipt.quantum_entropy_hash.slice(0, 18)}...</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    True quantum indeterminacy harvested from zero-point ground state; thermal noise filtered below -84 dB floor.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                {casimirReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-violet-400" /> Entropy Sampling Rate
              </span>
              <p className="text-2xl font-black text-violet-300 font-mono">
                {casimirPosture?.entropy_sampling_rate_gbps ?? 120.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Gap: {casimirPosture?.operating_gap_nanometers ?? 7.4} nm Microcavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Quantum Purity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {casimirPosture?.quantum_indeterminacy_purity_pct ?? 99.99999}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Thermal Suppression: {casimirPosture?.thermal_noise_suppression_db ?? 84.5} dB
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Lock className="w-3.5 h-3.5 text-pink-400" /> Negative Energy Density
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                -1.85e-6 J/m³
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Dynamic Casimir Graphene-Gold
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-indigo-400" /> Active Cavity Dies
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {casimirPosture?.active_microcavity_dies ?? 64} Micro-Dies
              </p>
              <span className="text-[10px] text-violet-400 font-mono">
                Sub-Kelvin Cryogenic Standards
              </span>
            </div>
          </div>

          {/* Cavities Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Lock className="w-4 h-4 text-violet-400" />
                Cryogenic Casimir Quantum Metrology Micro-Dies
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {casimirCavities.length} Calibrated Quantum Dies
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cavity ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Cavity Gap</th>
                    <th className="pb-3 px-3">Modulation Frequency</th>
                    <th className="pb-3 px-3">Entropy Rate</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {casimirCavities.map((c) => (
                    <tr key={c.cavity_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.cavity_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{c.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.gap_nm} nm</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.modulation_frequency_ghz} GHz</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.entropy_rate_gbps} Gbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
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

      {/* TAB 89: Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh */}
      {activeTab === "planetary_artificial_magnetosphere_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-sky-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                  DIRECTIVE 89: PLANETARY MAGNETOSPHERE MESH
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {magnetosphereTelemetry?.status ?? "GEO_MAGNETIC_INDUCTION_STABILIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Globe className="w-5 h-5 text-sky-400" />
                Geo-Engineering Planetary Artificial Magnetosphere Superconducting Induction Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Equatorial and polar orbital high-Tc YBCO superconducting current rings at 1,250 km altitude generating 4.8e15 T·m³ magnetic dipole moment, deflecting 98.6% of solar wind ion flux and reducing planetary atmospheric stripping by 99.1%.
              </p>
            </div>

            <button
              type="button"
              data-testid="modulate-magnetosphere-field-btn"
              onClick={() => handleModulateMagnetosphereField()}
              disabled={modulatingMagnetosphere}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${modulatingMagnetosphere ? "animate-spin" : ""}`} />
              {modulatingMagnetosphere ? "Modulating Superconducting Loops..." : "Modulate Magnetosphere Field"}
            </button>
          </div>

          {/* Receipt Banner */}
          {magnetosphereReceipt && (
            <div
              data-testid="magnetosphere-modulation-receipt"
              className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Magnetosphere Induction Receipt: {magnetosphereReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Superconducting Coil: <span className="font-mono text-sky-300 font-bold">{magnetosphereReceipt.coil_name}</span> | Current Delta: <span className="font-mono text-cyan-300 font-bold">+{magnetosphereReceipt.current_delta_megaamps} MA</span> | Deflection Boundary: <span className="font-mono text-emerald-300 font-bold">{magnetosphereReceipt.deflection_boundary_km} km</span> | Solar Wind Pressure: <span className="font-mono text-amber-300 font-bold">{magnetosphereReceipt.solar_wind_pressure_npa} nPa</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Equatorial Lorentz deflection stabilized; bow shock stand-off boundary verified against Coronal Mass Ejection proton flux.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                {magnetosphereReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-sky-400" /> Magnetic Dipole Moment
              </span>
              <p className="text-2xl font-black text-sky-300 font-mono">
                4.8e15 T·m³
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Induction Altitude: {magnetosphereTelemetry?.orbital_induction_altitude_km ?? 1250.0} km
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Solar Wind Deflection
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {magnetosphereTelemetry?.deflected_solar_wind_flux_pct ?? 98.6}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Atmosphere Stripping Loss: -{magnetosphereTelemetry?.atmospheric_loss_rate_reduction_pct ?? 99.1}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> Stored Magnetic Energy
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {magnetosphereTelemetry?.stored_magnetic_energy_terajoules ?? 850.0} TJ
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cryo Temp: {magnetosphereTelemetry?.cryogenic_cooling_temp_kelvin ?? 65.0} K (High-Tc YBCO)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-indigo-400" /> Active Induction Nodes
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {magnetosphereTelemetry?.active_superconducting_loop_nodes ?? 24} Coils
              </p>
              <span className="text-[10px] text-sky-400 font-mono">
                Full Planetary Shell Coverage
              </span>
            </div>
          </div>

          {/* Coils Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Globe className="w-4 h-4 text-sky-400" />
                Orbital Superconducting Magnetosphere Coils
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {magnetosphereCoils.length} Superconducting Ring Nodes
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Coil ID</th>
                    <th className="pb-3 px-3">Ring Node Name</th>
                    <th className="pb-3 px-3">Orbital Plane</th>
                    <th className="pb-3 px-3">Current Capacity</th>
                    <th className="pb-3 px-3">B-Field</th>
                    <th className="pb-3 px-3">Cryo COP</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {magnetosphereCoils.map((c) => (
                    <tr key={c.coil_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.coil_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{c.orbital_plane}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.current_capacity_megaamps} MA</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.magnetic_field_strength_tesla} T</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.cryocooling_efficiency_cop}</td>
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

      {/* TAB 90: Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse */}
      {activeTab === "sovereign_fusion_fuel_clearinghouse" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 90: FUSION FUEL CLEARINGHOUSE (MILESTONE)
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {fusionSummary?.status ?? "BASEL_III_FUSION_RESERVE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-amber-400" />
                Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Physical custodial depository securing 18,000 kg of purified Deuterium (99.995%) and 7,000 kg of Helium-3 (99.999%) valued at $6.80B USD, clearing 18,500 Petajoules in forward power offtake commitments across 22 global fusion giga-reactors.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-fusion-fuel-btn"
              onClick={() => handleSettleFusionFuelForward()}
              disabled={settlingFusionForward}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingFusionForward ? "animate-spin" : ""}`} />
              {settlingFusionForward ? "Allocating Cryogenic Fuel..." : "Settle Fusion Fuel Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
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
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((fusionSummary?.clearinghouse_valuation_usd ?? 6800000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((fusionSummary?.cleared_power_purchase_hedging_usd ?? 2450000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-cyan-400" /> Custodial Deuterium
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(fusionSummary?.total_custodial_deuterium_kg ?? 18000).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Purity: {fusionSummary?.deuterium_purity_pct ?? 99.995}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-pink-400" /> Custodial Helium-3
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {(fusionSummary?.total_custodial_helium3_kg ?? 7000).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Purity: {fusionSummary?.helium3_purity_pct ?? 99.999}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-purple-400" /> Thermal Energy Backing
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {(fusionSummary?.aggregate_thermal_energy_petajoules ?? 18500).toLocaleString()} PJ
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                {fusionSummary?.participating_fusion_giga_reactors ?? 22} Participating Giga-Reactors
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Flame className="w-4 h-4 text-amber-400" />
                Basel III Inspected Supercritical Fusion Fuel Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {fusionVaults.length} Inspected Depository Vaults
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Depository Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Deuterium</th>
                    <th className="pb-3 px-3">Helium-3</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Containment</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {fusionVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.jurisdiction}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.deuterium_kg ?? 5000).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(v.helium3_kg ?? 2000).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((v.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.containment_type}</td>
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
    print("Added Phase XXX JSX panels.")
else:
    raise Exception("target_end_div not found")

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXX successfully!")
