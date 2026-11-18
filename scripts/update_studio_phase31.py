import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface FusionClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  deuterium_kg_allocated: number;
  helium3_kg_allocated: number;
  status: string;
  timestamp: string;
}"""

NEW_INTERFACES = """interface FusionClearingReceipt {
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

// Directive 91: Relativistic Muon Collider Cryptographic Tomography Network
interface MuonPosture {
  network_id: string;
  status: string;
  accelerator_topology: string;
  muon_beam_energy_gev: number;
  flux_intensity_muons_per_cm2_sec: number;
  spatial_resolution_femtometers: number;
  scanned_mantle_depth_km: number;
  active_detector_clusters: number;
  tomographic_snr_db: number;
  last_mantle_scan_timestamp: string;
}

interface MuonDetector {
  detector_id: string;
  name: string;
  location: string;
  beam_energy_gev: number;
  detection_plane_m2: number;
  penetration_depth_km: number;
  resolution_femtometers: number;
  status: string;
}

interface MuonScanReceipt {
  success: boolean;
  scan_id: string;
  detector_id: string;
  detector_name: string;
  target_depth_km: number;
  beam_energy_gev: number;
  scattering_angle_milliradians: number;
  density_anomaly_sigma: number;
  cavity_volume_m3: number;
  spatial_resolution_fm: number;
  timestamp: string;
  status: string;
}

// Directive 92: Stellar-Orbital O'Neill Cylinder Atmospheric Closed-Cycle Biome
interface ONeillTelemetry {
  biome_system_id: string;
  status: string;
  habitat_architecture: string;
  cylinder_length_km: number;
  cylinder_radius_km: number;
  centrifugal_gravity_g: number;
  atmospheric_pressure_kpa: number;
  biome_vegetation_coverage_pct: number;
  mhd_precipitation_cycle_hours: number;
  nitrogen_buffer_reserve_tons: number;
  radiation_shadow_attenuation_db: number;
  last_atmospheric_cycle_timestamp: string;
}

interface ONeillHabitat {
  habitat_id: string;
  name: string;
  location: string;
  cylinder_radius_km: number;
  population_capacity: number;
  oxygen_partial_pressure_pct: number;
  humidity_pct: number;
  status: string;
}

interface ONeillCycleReceipt {
  success: boolean;
  cycle_id: string;
  habitat_id: string;
  habitat_name: string;
  target_humidity_pct: number;
  precipitation_volume_m3: number;
  mhd_plasma_scrubbing_efficiency_pct: number;
  nitrogen_refreshed_tons: number;
  timestamp: string;
  status: string;
}

// Directive 93: Sovereign Inter-Planetary Bond Issuance & Credit Default Swap Clearinghouse
interface InterplanetaryBondSummary {
  clearinghouse_id: string;
  status: string;
  regulatory_standard: string;
  total_issued_bonds_usd: number;
  active_cds_hedging_volume_usd: number;
  weighted_average_coupon_pct: number;
  sovereign_backing_reserve_usd: number;
  lunar_isotope_collateral_ratio_pct: number;
  participating_sovereign_syndicates: number;
  systemic_default_probability_pct: number;
  last_debt_auction_timestamp: string;
}

interface BondTranche {
  tranche_id: string;
  name: string;
  issuer: string;
  notional_usd: number;
  coupon_pct: number;
  maturity_year: number;
  credit_rating: string;
  collateral_backing: string;
  status: string;
}

interface InterplanetaryCDSReceipt {
  success: boolean;
  cds_id: string;
  tranche_id: string;
  tranche_name: string;
  notional_insured_usd: number;
  spread_bps: number;
  counterparty: string;
  tenor_years: number;
  collateral_ratio_pct: number;
  timestamp: string;
  status: string;
}"""

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXI interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "sovereign_fusion_fuel_clearinghouse"'
NEW_TABS = '| "sovereign_fusion_fuel_clearinghouse"\n    | "relativistic_muon_cryptographic_tomography"\n    | "oneill_cylinder_biome_life_support"\n    | "interplanetary_bond_cds_clearinghouse"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [fusionFuelReceipt, setFusionFuelReceipt] = useState<FusionClearingReceipt | null>(null);"
NEW_STATES = """  const [fusionFuelReceipt, setFusionFuelReceipt] = useState<FusionClearingReceipt | null>(null);

  // Tab 91: Relativistic Muon Tomography Network States
  const [muonPosture, setMuonPosture] = useState<MuonPosture | null>(null);
  const [muonDetectors, setMuonDetectors] = useState<MuonDetector[]>([]);
  const [scanningMantle, setScanningMantle] = useState<boolean>(false);
  const [muonReceipt, setMuonReceipt] = useState<MuonScanReceipt | null>(null);

  // Tab 92: O'Neill Cylinder Biome States
  const [oneillTelemetry, setONeillTelemetry] = useState<ONeillTelemetry | null>(null);
  const [oneillHabitats, setONeillHabitats] = useState<ONeillHabitat[]>([]);
  const [cyclingAtmosphere, setCyclingAtmosphere] = useState<boolean>(false);
  const [oneillReceipt, setONeillReceipt] = useState<ONeillCycleReceipt | null>(null);

  // Tab 93: Sovereign Interplanetary Bond & CDS States
  const [bondSummary, setBondSummary] = useState<InterplanetaryBondSummary | null>(null);
  const [bondTranches, setBondTranches] = useState<BondTranche[]>([]);
  const [issuingBondCDS, setIssuingBondCDS] = useState<boolean>(false);
  const [bondCDSReceipt, setBondCDSReceipt] = useState<InterplanetaryCDSReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXI states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        fusSumRes, fusVltRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        fusSumRes, fusVltRes,
        muonPosRes, muonDetRes,
        oneillTelRes, oneillHabRes,
        bondSumRes, bondTrnRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/finance/sovereign-fusion-fuel/summary"),
        fetch("/api/finance/sovereign-fusion-fuel/vaults"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/finance/sovereign-fusion-fuel/summary"),
        fetch("/api/finance/sovereign-fusion-fuel/vaults"),
        fetch("/api/security/muon-tomography/posture"),
        fetch("/api/security/muon-tomography/detectors"),
        fetch("/api/infrastructure/oneill-cylinder/telemetry"),
        fetch("/api/infrastructure/oneill-cylinder/habitats"),
        fetch("/api/finance/interplanetary-bond/summary"),
        fetch("/api/finance/interplanetary-bond/tranches"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (fusVltRes && fusVltRes.ok) {
        const data: FusionVault[] = await fusVltRes.json();
        setFusionVaults(data);
      }"""

NEW_FETCH_SETTERS = """      if (fusVltRes && fusVltRes.ok) {
        const data: FusionVault[] = await fusVltRes.json();
        setFusionVaults(data);
      }
      if (muonPosRes && muonPosRes.ok) {
        const data: MuonPosture = await muonPosRes.json();
        setMuonPosture(data);
      }
      if (muonDetRes && muonDetRes.ok) {
        const data: MuonDetector[] = await muonDetRes.json();
        setMuonDetectors(data);
      }
      if (oneillTelRes && oneillTelRes.ok) {
        const data: ONeillTelemetry = await oneillTelRes.json();
        setONeillTelemetry(data);
      }
      if (oneillHabRes && oneillHabRes.ok) {
        const data: ONeillHabitat[] = await oneillHabRes.json();
        setONeillHabitats(data);
      }
      if (bondSumRes && bondSumRes.ok) {
        const data: InterplanetaryBondSummary = await bondSumRes.json();
        setBondSummary(data);
      }
      if (bondTrnRes && bondTrnRes.ok) {
        const data: BondTranche[] = await bondTrnRes.json();
        setBondTranches(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXI fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Settle Basel III Sovereign Fusion Fuel Forward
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
        setFusionFuelReceipt(data);
      }
    } catch (err) {
      console.error("Fusion fuel forward settlement failed", err);
    } finally {
      setSettlingFusionForward(false);
    }
  };"""

NEW_HANDLERS = """  // Action: Settle Basel III Sovereign Fusion Fuel Forward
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
        setFusionFuelReceipt(data);
      }
    } catch (err) {
      console.error("Fusion fuel forward settlement failed", err);
    } finally {
      setSettlingFusionForward(false);
    }
  };

  // Action: Trigger Relativistic Muon Mantle Density Tomography Scan
  const handleScanMantle = async (detectorId: string = "detector-cerro-tololo-01", depthKm: number = 38.5) => {
    setScanningMantle(true);
    try {
      const res = await fetch("/api/security/muon-tomography/scan-mantle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ detector_id: detectorId, depth_km: depthKm }),
      });
      if (res.ok) {
        const data: MuonScanReceipt = await res.json();
        setMuonReceipt(data);
      }
    } catch (err) {
      console.error("Muon tomography scan failed", err);
    } finally {
      setScanningMantle(false);
    }
  };

  // Action: Trigger O'Neill Cylinder Closed-Loop Atmospheric Cycle
  const handleCycleAtmosphere = async (habitatId: string = "oneill-habitat-alpha-01", targetHumidity: number = 50.0) => {
    setCyclingAtmosphere(true);
    try {
      const res = await fetch("/api/infrastructure/oneill-cylinder/cycle-atmosphere", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ habitat_id: habitatId, target_humidity_pct: targetHumidity }),
      });
      if (res.ok) {
        const data: ONeillCycleReceipt = await res.json();
        setONeillReceipt(data);
      }
    } catch (err) {
      console.error("O'Neill atmosphere cycle failed", err);
    } finally {
      setCyclingAtmosphere(false);
    }
  };

  // Action: Issue Sovereign Inter-Planetary Credit Default Swap (CDS)
  const handleIssueBondCDS = async (trancheId: string = "bond-tranche-luna-01", notionalUsd: number = 250000000.0, spreadBps: number = 18.5) => {
    setIssuingBondCDS(true);
    try {
      const res = await fetch("/api/finance/interplanetary-bond/issue-cds", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, notional_usd: notionalUsd, spread_bps: spreadBps }),
      });
      if (res.ok) {
        const data: InterplanetaryCDSReceipt = await res.json();
        setBondCDSReceipt(data);
      }
    } catch (err) {
      console.error("Bond CDS issuance failed", err);
    } finally {
      setIssuingBondCDS(false);
    }
  };"""

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXI handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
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

NEW_NAV = """        <button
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
        </button>

        <button
          type="button"
          data-testid="muon-tomography-tab"
          onClick={() => setActiveTab("relativistic_muon_cryptographic_tomography")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "relativistic_muon_cryptographic_tomography"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Activity className="w-4 h-4 text-emerald-400" />
          Relativistic Muon Collider Cryptographic Tomography Network
        </button>

        <button
          type="button"
          data-testid="oneill-cylinder-tab"
          onClick={() => setActiveTab("oneill_cylinder_biome_life_support")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "oneill_cylinder_biome_life_support"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4 text-teal-400" />
          Stellar-Orbital O'Neill Cylinder Closed-Cycle Biome
        </button>

        <button
          type="button"
          data-testid="interplanetary-bond-tab"
          onClick={() => setActiveTab("interplanetary_bond_cds_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interplanetary_bond_cds_clearinghouse"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4 text-amber-400" />
          Sovereign Inter-Planetary Bond Issuance &amp; CDS Clearinghouse
        </button>"""

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXI navigation buttons.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 91: Relativistic Muon Collider Cryptographic Tomography Network */}
      {activeTab === "relativistic_muon_cryptographic_tomography" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  Directive 91 • Relativistic Muon Tomography
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  {muonPosture?.status ?? "INELASTIC_MUON_SCATTERING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Activity className="w-5 h-5 text-emerald-400" />
                Relativistic Muon Collider Cryptographic Tomography Network &amp; Mantle Scanner
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Femtometer-scale deep inelastic muon scattering collider arrays providing sub-atomic non-destructive density tomography of subterranean installations and planetary mantle cavities at 1,500.0 GeV with 91.4 dB SNR.
              </p>
            </div>

            <button
              type="button"
              data-testid="scan-mantle-btn"
              onClick={() => handleScanMantle()}
              disabled={scanningMantle}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${scanningMantle ? "animate-spin" : ""}`} />
              {scanningMantle ? "Penetrating Mantle Strata..." : "Scan Mantle Strata"}
            </button>
          </div>

          {/* Receipt Banner */}
          {muonReceipt && (
            <div
              data-testid="muon-scan-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Muon Tomography Mantle Scan Receipt: {muonReceipt.scan_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Detector: <span className="font-mono text-emerald-300 font-bold">{muonReceipt.detector_name}</span> | Depth: <span className="font-mono text-cyan-300 font-bold">{muonReceipt.target_depth_km} km</span> | Scattering Angle: <span className="font-mono text-amber-300 font-bold">{muonReceipt.scattering_angle_milliradians} mrad</span> | Anomaly Sigma: <span className="font-mono text-emerald-400 font-bold">{muonReceipt.density_anomaly_sigma}σ</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Deep inelastic muon trajectories reconstructed; femtometer mantle density variation confirms subterranean cavity void volume {muonReceipt.cavity_volume_m3.toLocaleString()} m³.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {muonReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-emerald-400" /> Beam Energy
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {muonPosture?.muon_beam_energy_gev ?? 1500.0} GeV
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Relativistic Muon Storage Ring
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-cyan-400" /> Spatial Resolution
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {muonPosture?.spatial_resolution_femtometers ?? 0.85} fm
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Sub-Atomic Deep Density Resolution
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-amber-400" /> Scanned Mantle Depth
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {muonPosture?.scanned_mantle_depth_km ?? 42.5} km
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Lithosphere-to-Asthenosphere Boundary
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-indigo-400" /> Tomographic SNR
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {muonPosture?.tomographic_snr_db ?? 91.4} dB
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Clusters: {muonPosture?.active_detector_clusters ?? 36} Calibrated Arrays
              </span>
            </div>
          </div>

          {/* Detectors Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Activity className="w-4 h-4 text-emerald-400" />
                Relativistic Muon Deep Cavity Detector Arrays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {muonDetectors.length} Active Detector Rigs
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Detector ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Geographic Location</th>
                    <th className="pb-3 px-3">Beam Energy</th>
                    <th className="pb-3 px-3">Detection Plane</th>
                    <th className="pb-3 px-3">Penetration Depth</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {muonDetectors.map((d) => (
                    <tr key={d.detector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{d.detector_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{d.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{d.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{d.beam_energy_gev} GeV</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{d.detection_plane_m2} m²</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{d.penetration_depth_km} km</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {d.status}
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

      {/* TAB 92: Stellar-Orbital O'Neill Cylinder Atmospheric Closed-Cycle Biome */}
      {activeTab === "oneill_cylinder_biome_life_support" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-teal-500/10 text-teal-400 border border-teal-500/20">
                  Directive 92 • Closed-Cycle Biome
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  {oneillTelemetry?.status ?? "CENTRIFUGAL_BIOME_STABILIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Layers className="w-5 h-5 text-teal-400" />
                Stellar-Orbital O'Neill Cylinder Atmospheric Closed-Cycle Biome &amp; Habitat Array
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Twin counter-rotating 32.0 km O'Neill Island Three cylinders generating 1.002g centrifugal gravity with closed-loop magnetohydrodynamic climatology, trans-atmospheric nitrogen buffering, and 72.8 dB radiation attenuation.
              </p>
            </div>

            <button
              type="button"
              data-testid="cycle-atmosphere-btn"
              onClick={() => handleCycleAtmosphere()}
              disabled={cyclingAtmosphere}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-cyan-700 hover:from-teal-500 hover:to-cyan-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${cyclingAtmosphere ? "animate-spin" : ""}`} />
              {cyclingAtmosphere ? "Condensing MHD Weather..." : "Cycle Biome Atmosphere"}
            </button>
          </div>

          {/* Receipt Banner */}
          {oneillReceipt && (
            <div
              data-testid="oneill-cycle-receipt"
              className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    O'Neill Biome Cycle Receipt: {oneillReceipt.cycle_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Habitat: <span className="font-mono text-teal-300 font-bold">{oneillReceipt.habitat_name}</span> | Target Humidity: <span className="font-mono text-cyan-300 font-bold">{oneillReceipt.target_humidity_pct}%</span> | Precipitation: <span className="font-mono text-emerald-300 font-bold">{oneillReceipt.precipitation_volume_m3.toLocaleString()} m³</span> | Scrub Efficiency: <span className="font-mono text-amber-300 font-bold">{oneillReceipt.mhd_plasma_scrubbing_efficiency_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Centrifugal precipitation condensation sequence completed; nitrogen buffer refreshed by {oneillReceipt.nitrogen_refreshed_tons} tons with nominal partial pressure.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                {oneillReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-teal-400" /> Centrifugal Gravity
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {oneillTelemetry?.centrifugal_gravity_g ?? 1.002} g
              </p>
              <span className="text-[10px] text-teal-400 font-mono">
                Radius: {oneillTelemetry?.cylinder_radius_km ?? 4.0} km • Length: {oneillTelemetry?.cylinder_length_km ?? 32.0} km
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-cyan-400" /> Atmospheric Pressure
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {oneillTelemetry?.atmospheric_pressure_kpa ?? 101.3} kPa
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Earth Sea-Level Equivalence (1.0 atm)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Biome Flora Canopy
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {oneillTelemetry?.biome_vegetation_coverage_pct ?? 68.5}%
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                MHD Rain Cycle: {oneillTelemetry?.mhd_precipitation_cycle_hours ?? 24.0}h Diurnal
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-indigo-400" /> Radiation Shadow
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {oneillTelemetry?.radiation_shadow_attenuation_db ?? 72.8} dB
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Buffer Reserve: {(oneillTelemetry?.nitrogen_buffer_reserve_tons ?? 450000).toLocaleString()} t N2
              </span>
            </div>
          </div>

          {/* Habitats Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Layers className="w-4 h-4 text-teal-400" />
                Centrifugal Closed-Loop Habitat Biome Cylinders
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {oneillHabitats.length} Operational Habitats
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Habitat ID</th>
                    <th className="pb-3 px-3">Cylinder Name</th>
                    <th className="pb-3 px-3">Orbital Station</th>
                    <th className="pb-3 px-3">Radius</th>
                    <th className="pb-3 px-3">Capacity</th>
                    <th className="pb-3 px-3">O2 Level</th>
                    <th className="pb-3 px-3">Humidity</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {oneillHabitats.map((h) => (
                    <tr key={h.habitat_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{h.habitat_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{h.name}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{h.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{h.cylinder_radius_km} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{h.population_capacity.toLocaleString()}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{h.oxygen_partial_pressure_pct}%</td>
                      <td className="py-3 px-3 text-sky-300 font-bold">{h.humidity_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                          {h.status}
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

      {/* TAB 93: Sovereign Inter-Planetary Bond Issuance & Credit Default Swap Clearinghouse */}
      {activeTab === "interplanetary_bond_cds_clearinghouse" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">
                  Directive 93 • Inter-Planetary Sovereign Debt
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  {bondSummary?.status ?? "INTERPLANETARY_SOVEREIGN_DEBT_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-amber-400" />
                Sovereign Inter-Planetary Bond Issuance &amp; Credit Default Swap Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Algorithmic multi-currency sovereign debt issuance and dynamic credit default swap clearinghouse under Basel IV Solar System Sovereign Credit Accord, securing $24.5B in debt tranches backed by lunar volatiles and orbital kinetic yields.
              </p>
            </div>

            <button
              type="button"
              data-testid="issue-bond-cds-btn"
              onClick={() => handleIssueBondCDS()}
              disabled={issuingBondCDS}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-600 hover:from-amber-500 hover:to-yellow-500 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${issuingBondCDS ? "animate-spin" : ""}`} />
              {issuingBondCDS ? "Underwriting Sovereign CDS..." : "Issue Sovereign CDS"}
            </button>
          </div>

          {/* Receipt Banner */}
          {bondCDSReceipt && (
            <div
              data-testid="bond-cds-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Inter-Planetary CDS Issuance Receipt: {bondCDSReceipt.cds_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Tranche: <span className="font-mono text-amber-300 font-bold">{bondCDSReceipt.tranche_name}</span> | Insured Notional: <span className="font-mono text-cyan-300 font-bold">${(bondCDSReceipt.notional_insured_usd / 1e6).toFixed(1)}M USD</span> | Spread: <span className="font-mono text-emerald-300 font-bold">{bondCDSReceipt.spread_bps} bps</span> | Collateral Backing: <span className="font-mono text-pink-300 font-bold">{bondCDSReceipt.collateral_ratio_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Bilateral master credit swap executed with {bondCDSReceipt.counterparty}; off-world infrastructure cashflow covenant established under Basel IV standards.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {bondCDSReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Total Issued Bonds
              </span>
              <p className="text-2xl font-black text-white font-mono">
                ${((bondSummary?.total_issued_bonds_usd ?? 24500000000) / 1e9).toFixed(1)}B
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Average Coupon: {bondSummary?.weighted_average_coupon_pct ?? 3.85}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Active CDS Hedging
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                ${((bondSummary?.active_cds_hedging_volume_usd ?? 8200000000) / 1e9).toFixed(1)}B
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Default Risk: {((bondSummary?.systemic_default_probability_pct ?? 0.0004) * 100).toFixed(4)}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-emerald-400" /> Sovereign Backing Reserve
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${((bondSummary?.sovereign_backing_reserve_usd ?? 31200000000) / 1e9).toFixed(1)}B
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Collateral Ratio: {bondSummary?.lunar_isotope_collateral_ratio_pct ?? 138.4}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Building className="w-3.5 h-3.5 text-indigo-400" /> Sovereign Syndicates
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {bondSummary?.participating_sovereign_syndicates ?? 19} Authorities
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Basel IV Solar System Accord
              </span>
            </div>
          </div>

          {/* Tranches Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <TrendingUp className="w-4 h-4 text-amber-400" />
                Basel IV Assayed Sovereign Off-World Debt Tranches
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {bondTranches.length} Active Debt Tranches
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Tranche ID</th>
                    <th className="pb-3 px-3">Bond Issue Name</th>
                    <th className="pb-3 px-3">Sovereign Issuer</th>
                    <th className="pb-3 px-3">Notional USD</th>
                    <th className="pb-3 px-3">Coupon</th>
                    <th className="pb-3 px-3">Maturity</th>
                    <th className="pb-3 px-3">Rating</th>
                    <th className="pb-3 px-3">Collateral Backing</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {bondTranches.map((t) => (
                    <tr key={t.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{t.tranche_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{t.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{t.issuer}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">${(t.notional_usd / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{t.coupon_pct}%</td>
                      <td className="py-3 px-3 text-white font-bold">{t.maturity_year}</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{t.credit_rating}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{t.collateral_backing}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                          {t.status}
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
print("Added Phase XXXI JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXI successfully!")
