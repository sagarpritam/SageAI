import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface ISRCReceipt {
  success: boolean;
  mint_id: string;
  vault_id: string;
  vault_name: string;
  minted_isrc: number;
  energy_allocated_mwh: number;
  settlement_usd: number;
  peg_ratio: number;
  timestamp: string;
  status: string;
}"""

NEW_INTERFACES = """interface ISRCReceipt {
  success: boolean;
  mint_id: string;
  vault_id: string;
  vault_name: string;
  minted_isrc: number;
  energy_allocated_mwh: number;
  settlement_usd: number;
  peg_ratio: number;
  timestamp: string;
  status: string;
}

// Directive 97: Warp-Bubble Spacetime Metric Distortion Perimeter Guard
interface WarpPosture {
  perimeter_id: string;
  status: string;
  sensor_architecture: string;
  spatial_curvature_resolution_planck: number;
  negative_energy_density_threshold_j_m3: number;
  active_graviton_interferometers: number;
  perimeter_radius_km: number;
  cloaked_singularity_detection_ratio: number;
  metric_strain_sensitivity_h: number;
  last_distortion_scan_timestamp: string;
}

interface WarpSensor {
  sensor_id: string;
  name: string;
  location: string;
  baseline_length_km: number;
  strain_sensitivity_h: number;
  curvature_tensor_ricci: number;
  status: string;
}

interface WarpDistortionReceipt {
  success: boolean;
  scan_id: string;
  sensor_id: string;
  sensor_name: string;
  target_radius_km: number;
  metric_gradient_c2_m: number;
  negative_energy_density_j_m3: number;
  detected_warp_factor: number;
  curvature_strain_h: number;
  anomaly_confidence_pct: number;
  timestamp: string;
  status: string;
}

// Directive 98: Planetary Core Geothermal Thermoelectric Direct-Conversion Ring
interface PlanetaryCoreTelemetry {
  ring_system_id: string;
  status: string;
  induction_topology: string;
  operating_depth_km: number;
  core_heat_flux_temperature_celsius: number;
  extracted_thermal_power_terawatts: number;
  thermoelectric_efficiency_pct: number;
  active_superconducting_moho_rings: number;
  mantle_borehole_cooling_cop: number;
  baseload_grid_injection_terawatts: number;
  last_core_harvest_timestamp: string;
}

interface PlanetaryCoreRing {
  ring_id: string;
  name: string;
  location: string;
  depth_km: number;
  thermal_output_terawatts: number;
  operating_temp_celsius: number;
  seebeck_coefficient_uv_k: number;
  status: string;
}

interface PlanetaryCoreHarvestReceipt {
  success: boolean;
  harvest_id: string;
  ring_id: string;
  ring_name: string;
  thermal_output_terawatts: number;
  extraction_duration_hours: number;
  energy_harvested_terajoules: number;
  thermal_gradient_celsius_km: number;
  cooling_cop: number;
  timestamp: string;
  status: string;
}

// Directive 99: Kardashev Energy Forward Futures & Basel V Inter-Stellar Exchange (K-EX)
interface KardashevExchangeSummary {
  exchange_id: string;
  status: string;
  regulatory_treaty: string;
  total_open_interest_usd: number;
  cleared_daily_volume_usd: number;
  notional_energy_underwritten_petawatt_hours: number;
  sol_flux_beaming_collateral_ratio_pct: number;
  participating_sovereign_trading_desks: number;
  systemic_clearing_liquidity_usd: number;
  last_clearing_settlement_timestamp: string;
}

interface KardashevContract {
  contract_id: string;
  symbol: string;
  name: string;
  issuer: string;
  notional_petawatt_hours: number;
  price_per_mwh_usd: number;
  settlement_type: string;
  credit_rating: string;
  status: string;
}

interface KardashevTradeReceipt {
  success: boolean;
  trade_id: string;
  contract_id: string;
  symbol: string;
  contract_name: string;
  contracts_cleared: number;
  cleared_pwh: number;
  settlement_usd: number;
  margin_locked_usd: number;
  counterparty: string;
  timestamp: string;
  status: string;
}"""

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXIII interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "interstellar_reserve_currency_mint"'
NEW_TABS = '| "interstellar_reserve_currency_mint"\n    | "warp_bubble_metric_perimeter_guard"\n    | "planetary_core_thermoelectric_ring"\n    | "kardashev_energy_futures_exchange"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [isrcReceipt, setISRCReceipt] = useState<ISRCReceipt | null>(null);"
NEW_STATES = """  const [isrcReceipt, setISRCReceipt] = useState<ISRCReceipt | null>(null);

  // Tab 97: Warp Metric Distortion Perimeter Guard States
  const [warpPosture, setWarpPosture] = useState<WarpPosture | null>(null);
  const [warpSensors, setWarpSensors] = useState<WarpSensor[]>([]);
  const [scanningWarpDistortion, setScanningWarpDistortion] = useState<boolean>(false);
  const [warpReceipt, setWarpReceipt] = useState<WarpDistortionReceipt | null>(null);

  // Tab 98: Planetary Core Geothermal States
  const [planetaryCoreTelemetry, setPlanetaryCoreTelemetry] = useState<PlanetaryCoreTelemetry | null>(null);
  const [planetaryCoreRings, setPlanetaryCoreRings] = useState<PlanetaryCoreRing[]>([]);
  const [harvestingPlanetaryCore, setHarvestingPlanetaryCore] = useState<boolean>(false);
  const [planetaryCoreReceipt, setPlanetaryCoreReceipt] = useState<PlanetaryCoreHarvestReceipt | null>(null);

  // Tab 99: Kardashev Futures Exchange States
  const [kexSummary, setKexSummary] = useState<KardashevExchangeSummary | null>(null);
  const [kexContracts, setKexContracts] = useState<KardashevContract[]>([]);
  const [clearingKexTrade, setClearingKexTrade] = useState<boolean>(false);
  const [kexReceipt, setKexReceipt] = useState<KardashevTradeReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXIII states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        isrcSumRes, isrcResRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        isrcSumRes, isrcResRes,
        warpPosRes, warpSenRes,
        planCoreTelRes, planCoreRngRes,
        kexSumRes, kexCntRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/finance/interstellar-currency/summary"),
        fetch("/api/finance/interstellar-currency/reserves"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/finance/interstellar-currency/summary"),
        fetch("/api/finance/interstellar-currency/reserves"),
        fetch("/api/security/warp-metric-perimeter/posture"),
        fetch("/api/security/warp-metric-perimeter/sensors"),
        fetch("/api/infrastructure/planetary-core-thermoelectric/telemetry"),
        fetch("/api/infrastructure/planetary-core-thermoelectric/rings"),
        fetch("/api/finance/kardashev-futures-exchange/summary"),
        fetch("/api/finance/kardashev-futures-exchange/contracts"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (isrcResRes && isrcResRes.ok) {
        const data: ISRCReserve[] = await isrcResRes.json();
        setISRCReserves(data);
      }"""

NEW_FETCH_SETTERS = """      if (isrcResRes && isrcResRes.ok) {
        const data: ISRCReserve[] = await isrcResRes.json();
        setISRCReserves(data);
      }
      if (warpPosRes && warpPosRes.ok) {
        const data: WarpPosture = await warpPosRes.json();
        setWarpPosture(data);
      }
      if (warpSenRes && warpSenRes.ok) {
        const data: WarpSensor[] = await warpSenRes.json();
        setWarpSensors(data);
      }
      if (planCoreTelRes && planCoreTelRes.ok) {
        const data: PlanetaryCoreTelemetry = await planCoreTelRes.json();
        setPlanetaryCoreTelemetry(data);
      }
      if (planCoreRngRes && planCoreRngRes.ok) {
        const data: PlanetaryCoreRing[] = await planCoreRngRes.json();
        setPlanetaryCoreRings(data);
      }
      if (kexSumRes && kexSumRes.ok) {
        const data: KardashevExchangeSummary = await kexSumRes.json();
        setKexSummary(data);
      }
      if (kexCntRes && kexCntRes.ok) {
        const data: KardashevContract[] = await kexCntRes.json();
        setKexContracts(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXIII fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Mint Energy-Backed Sovereign Inter-Stellar Reserve Currency (ISRC)
  const handleMintISRC = async (vaultId: string = "isrc-vault-sol-01", amountIsrc: number = 5000000.0) => {
    setMintingISRC(true);
    try {
      const res = await fetch("/api/finance/interstellar-currency/mint-currency", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, amount_isrc: amountIsrc }),
      });
      if (res.ok) {
        const data: ISRCReceipt = await res.json();
        setISRCReceipt(data);
      }
    } catch (err) {
      console.error("ISRC currency minting failed", err);
    } finally {
      setMintingISRC(false);
    }
  };"""

NEW_HANDLERS = """  // Action: Mint Energy-Backed Sovereign Inter-Stellar Reserve Currency (ISRC)
  const handleMintISRC = async (vaultId: string = "isrc-vault-sol-01", amountIsrc: number = 5000000.0) => {
    setMintingISRC(true);
    try {
      const res = await fetch("/api/finance/interstellar-currency/mint-currency", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, amount_isrc: amountIsrc }),
      });
      if (res.ok) {
        const data: ISRCReceipt = await res.json();
        setISRCReceipt(data);
      }
    } catch (err) {
      console.error("ISRC currency minting failed", err);
    } finally {
      setMintingISRC(false);
    }
  };

  // Action: Scan Alcubierre Warp-Bubble Spacetime Metric Distortion
  const handleScanWarpDistortion = async (sensorId: string = "sensor-lagrange-l1-01", radiusKm: number = 750000.0) => {
    setScanningWarpDistortion(true);
    try {
      const res = await fetch("/api/security/warp-metric-perimeter/scan-distortion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sensor_id: sensorId, target_radius_km: radiusKm }),
      });
      if (res.ok) {
        const data: WarpDistortionReceipt = await res.json();
        setWarpReceipt(data);
      }
    } catch (err) {
      console.error("Warp metric distortion scan failed", err);
    } finally {
      setScanningWarpDistortion(false);
    }
  };

  // Action: Harvest Planetary Core Geothermal Thermoelectric Direct-Conversion Flux
  const handleHarvestPlanetaryCore = async (ringId: string = "ring-moho-pacific-01", durationHours: number = 24.0) => {
    setHarvestingPlanetaryCore(true);
    try {
      const res = await fetch("/api/infrastructure/planetary-core-thermoelectric/harvest-core", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ring_id: ringId, extraction_duration_hours: durationHours }),
      });
      if (res.ok) {
        const data: PlanetaryCoreHarvestReceipt = await res.json();
        setPlanetaryCoreReceipt(data);
      }
    } catch (err) {
      console.error("Planetary core harvest failed", err);
    } finally {
      setHarvestingPlanetaryCore(false);
    }
  };

  // Action: Clear Kardashev Energy Derivative Forward Trade under Basel V Accord
  const handleClearKardashevTrade = async (contractId: string = "kex-contract-dyson-01", count: number = 1500) => {
    setClearingKexTrade(true);
    try {
      const res = await fetch("/api/finance/kardashev-futures-exchange/clear-trade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contract_id: contractId, contracts_count: count }),
      });
      if (res.ok) {
        const data: KardashevTradeReceipt = await res.json();
        setKexReceipt(data);
      }
    } catch (err) {
      console.error("Kardashev trade clearing failed", err);
    } finally {
      setClearingKexTrade(false);
    }
  };"""

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXIII handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
          type="button"
          data-testid="interstellar-currency-tab"
          onClick={() => setActiveTab("interstellar_reserve_currency_mint")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_reserve_currency_mint"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Sovereign Inter-Stellar Reserve Currency (ISRC) Mint
        </button>"""

NEW_NAV = """        <button
          type="button"
          data-testid="interstellar-currency-tab"
          onClick={() => setActiveTab("interstellar_reserve_currency_mint")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_reserve_currency_mint"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Sovereign Inter-Stellar Reserve Currency (ISRC) Mint
        </button>

        <button
          type="button"
          data-testid="warp-metric-perimeter-tab"
          onClick={() => setActiveTab("warp_bubble_metric_perimeter_guard")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "warp_bubble_metric_perimeter_guard"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-cyan-400" />
          Warp-Bubble Spacetime Metric Distortion Perimeter Guard
        </button>

        <button
          type="button"
          data-testid="planetary-core-thermoelectric-tab"
          onClick={() => setActiveTab("planetary_core_thermoelectric_ring")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "planetary_core_thermoelectric_ring"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-rose-400" />
          Planetary Core Geothermal Thermoelectric Direct-Conversion Ring
        </button>

        <button
          type="button"
          data-testid="kardashev-futures-exchange-tab"
          onClick={() => setActiveTab("kardashev_energy_futures_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kardashev_energy_futures_exchange"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-amber-400" />
          Kardashev Energy Forward Futures &amp; Basel V Inter-Stellar Exchange (K-EX)
        </button>"""

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXIII navigation buttons.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 97: Warp-Bubble Spacetime Metric Distortion Perimeter Guard */}
      {activeTab === "warp_bubble_metric_perimeter_guard" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/60 to-slate-950/80 border border-cyan-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
                  Directive 97 • Spacetime Metric Guard
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  {warpPosture?.status ?? "METRIC_DISTORTION_DETECTION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-cyan-400" />
                Warp-Bubble Spacetime Metric Distortion Perimeter Guard
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Alcubierre metric gradient sensors detecting negative energy spacetime distortions, warp signatures, and micro-singularity cloaking fields with 1.2e-35 m Planck-scale curvature resolution across an 850,000 km orbital perimeter.
              </p>
            </div>

            <button
              type="button"
              data-testid="scan-warp-distortion-btn"
              onClick={() => handleScanWarpDistortion()}
              disabled={scanningWarpDistortion}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-teal-700 hover:from-cyan-500 hover:to-teal-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${scanningWarpDistortion ? "animate-spin" : ""}`} />
              {scanningWarpDistortion ? "Scanning Spacetime Metric Curvature..." : "Scan Metric Distortion"}
            </button>
          </div>

          {/* Receipt Banner */}
          {warpReceipt && (
            <div
              data-testid="warp-distortion-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Warp Distortion Detection Receipt: {warpReceipt.scan_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Sensor: <span className="font-mono text-cyan-300 font-bold">{warpReceipt.sensor_name}</span> | Radius: <span className="font-mono text-amber-300 font-bold">{warpReceipt.target_radius_km.toLocaleString()} km</span> | Metric Gradient: <span className="font-mono text-violet-300 font-bold">{warpReceipt.metric_gradient_c2_m} c²/m</span> | Warp Factor: <span className="font-mono text-emerald-400 font-bold">{warpReceipt.detected_warp_factor} v/c</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Spacetime curvature strain locked at {warpReceipt.curvature_strain_h} h; negative energy density measured at {warpReceipt.negative_energy_density_j_m3} J/m³ with {warpReceipt.anomaly_confidence_pct}% detection confidence.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {warpReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Curvature Resolution</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {warpPosture?.spatial_curvature_resolution_planck != null ? `${warpPosture.spatial_curvature_resolution_planck} m` : "1.2e-35 m"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Planck Scale Sub-Metric</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Negative Energy Threshold</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {warpPosture?.negative_energy_density_threshold_j_m3 != null ? `${warpPosture.negative_energy_density_threshold_j_m3} J/m³` : "-1.0e-12 J/m³"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Alcubierre Metric Stress</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Orbital Perimeter Radius</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {(warpPosture?.perimeter_radius_km ?? 850000.0).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Lunar-Lagrange Boundary</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Cloaking Detection Ratio</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">
                {((warpPosture?.cloaked_singularity_detection_ratio ?? 0.9994) * 100).toFixed(2)}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Micro-Singularity Shield</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Waves className="w-4 h-4 text-cyan-400" />
              Graviton Tensor Curvature Interferometer Array
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Sensor ID</th>
                    <th className="pb-3 px-3">Array Name</th>
                    <th className="pb-3 px-3">Orbital Coordinates</th>
                    <th className="pb-3 px-3">Baseline</th>
                    <th className="pb-3 px-3">Strain Sensitivity</th>
                    <th className="pb-3 px-3">Ricci Curvature</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {warpSensors.map((s) => (
                    <tr key={s.sensor_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sensor_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{s.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{s.location}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{s.baseline_length_km.toLocaleString()} km</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{s.strain_sensitivity_h} h</td>
                      <td className="py-3 px-3 text-violet-300 font-bold">{s.curvature_tensor_ricci} R</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {s.status}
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

      {/* TAB 98: Planetary Core Geothermal Thermoelectric Direct-Conversion Ring */}
      {activeTab === "planetary_core_thermoelectric_ring" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/60 to-slate-950/80 border border-rose-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-rose-500/10 text-rose-400 border border-rose-500/20">
                  Directive 98 • Deep Moho Geothermal
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  {planetaryCoreTelemetry?.status ?? "MANTLE_THERMOELECTRIC_INDUCTION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-rose-400" />
                Planetary Core Geothermal Thermoelectric Direct-Conversion Ring
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Ultra-deep Moho discontinuity magnetohydrodynamic geothermal induction rings extracting 45.0 Terawatts of continuous mantle heat flux via direct Seebeck thermoelectric superconducting channels with 68.4% conversion efficiency.
              </p>
            </div>

            <button
              type="button"
              data-testid="harvest-planetary-core-btn"
              onClick={() => handleHarvestPlanetaryCore()}
              disabled={harvestingPlanetaryCore}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-orange-700 hover:from-rose-500 hover:to-orange-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${harvestingPlanetaryCore ? "animate-spin" : ""}`} />
              {harvestingPlanetaryCore ? "Extracting Deep Moho Heat Flux..." : "Harvest Core Energy"}
            </button>
          </div>

          {/* Receipt Banner */}
          {planetaryCoreReceipt && (
            <div
              data-testid="planetary-core-harvest-receipt"
              className="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Planetary Core Energy Harvest Receipt: {planetaryCoreReceipt.harvest_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Ring: <span className="font-mono text-rose-300 font-bold">{planetaryCoreReceipt.ring_name}</span> | Output: <span className="font-mono text-amber-300 font-bold">{planetaryCoreReceipt.thermal_output_terawatts} TW</span> | Energy: <span className="font-mono text-emerald-400 font-bold">{planetaryCoreReceipt.energy_harvested_terajoules.toLocaleString()} TJ</span> | Gradient: <span className="font-mono text-cyan-300 font-bold">{planetaryCoreReceipt.thermal_gradient_celsius_km} °C/km</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Direct Seebeck thermoelectric energy conversion sustained across {planetaryCoreReceipt.extraction_duration_hours}h cycle; mantle borehole cooling coefficient locked at {planetaryCoreReceipt.cooling_cop} COP.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30 whitespace-nowrap">
                {planetaryCoreReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Extracted Thermal Power</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">
                {planetaryCoreTelemetry?.extracted_thermal_power_terawatts ?? 45.0} TW
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Continuous Mantle Heat Flux</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Thermoelectric Efficiency</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {planetaryCoreTelemetry?.thermoelectric_efficiency_pct ?? 68.4}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Superconducting Seebeck Ratio</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Operating Moho Depth</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {planetaryCoreTelemetry?.operating_depth_km ?? 35.0} km
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Abyssal Borehole Penetration</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Baseload Grid Injection</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {planetaryCoreTelemetry?.baseload_grid_injection_terawatts ?? 30.78} TW
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Global Supergrid Delivery</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Flame className="w-4 h-4 text-rose-400" />
              Superconducting Moho Boundary Thermoelectric Rings
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Ring ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Geographic Trench</th>
                    <th className="pb-3 px-3">Depth</th>
                    <th className="pb-3 px-3">Thermal Output</th>
                    <th className="pb-3 px-3">Operating Temp</th>
                    <th className="pb-3 px-3">Seebeck Coefficient</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {planetaryCoreRings.map((r) => (
                    <tr key={r.ring_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{r.ring_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{r.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{r.location}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{r.depth_km} km</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{r.thermal_output_terawatts} TW</td>
                      <td className="py-3 px-3 text-rose-400 font-bold">{r.operating_temp_celsius} °C</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{r.seebeck_coefficient_uv_k} μV/K</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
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

      {/* TAB 99: Kardashev Energy Forward Futures & Basel V Inter-Stellar Exchange (K-EX) */}
      {activeTab === "kardashev_energy_futures_exchange" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">
                  Directive 99 • Basel V Energy Futures
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  {kexSummary?.status ?? "BASEL_V_ENERGY_DERIVATIVES_TRADING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-amber-400" />
                Kardashev Energy Forward Futures &amp; Basel V Inter-Stellar Exchange (K-EX)
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Sovereign multi-planetary spot, forward, and options clearinghouse underwriting petawatt-hour energy derivative contracts under the Basel V Treaty with 152.8% circumsolar flux collateral coverage.
              </p>
            </div>

            <button
              type="button"
              data-testid="clear-kardashev-trade-btn"
              onClick={() => handleClearKardashevTrade()}
              disabled={clearingKexTrade}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-700 hover:from-amber-500 hover:to-yellow-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${clearingKexTrade ? "animate-spin" : ""}`} />
              {clearingKexTrade ? "Clearing Basel V Energy Trade..." : "Clear Kardashev Trade"}
            </button>
          </div>

          {/* Receipt Banner */}
          {kexReceipt && (
            <div
              data-testid="kardashev-trade-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Kardashev Energy Trade Clearing Receipt: {kexReceipt.trade_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Contract: <span className="font-mono text-amber-300 font-bold">{kexReceipt.symbol} ({kexReceipt.contract_name})</span> | Contracts: <span className="font-mono text-cyan-300 font-bold">{kexReceipt.contracts_cleared.toLocaleString()}</span> | Energy: <span className="font-mono text-amber-400 font-bold">{kexReceipt.cleared_pwh} PWh</span> | Settlement: <span className="font-mono text-emerald-400 font-bold">${kexReceipt.settlement_usd.toLocaleString()}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Trade cleared under Basel V Accord against {kexReceipt.counterparty}; margin collateral locked at ${kexReceipt.margin_locked_usd.toLocaleString()} USD.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {kexReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Total Open Interest</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                ${((kexSummary?.total_open_interest_usd ?? 64500000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Basel V Sovereign Derivatives</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Notional Energy Cleared</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {(kexSummary?.notional_energy_underwritten_petawatt_hours ?? 1420.0).toLocaleString()} PWh
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Circumsolar Underwritten Forward</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Sol Flux Collateral Ratio</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {kexSummary?.sol_flux_beaming_collateral_ratio_pct ?? 152.8}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Dyson Beaming Reserve Margin</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Systemic Clearing Liquidity</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">
                ${((kexSummary?.systemic_clearing_liquidity_usd ?? 42000000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Tier-1 Multi-Planetary Vault</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Scale className="w-4 h-4 text-amber-400" />
              Basel V Inter-Stellar Kardashev Energy Futures Order Book
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Contract ID</th>
                    <th className="pb-3 px-3">Symbol</th>
                    <th className="pb-3 px-3">Contract Description</th>
                    <th className="pb-3 px-3">Issuer Syndicate</th>
                    <th className="pb-3 px-3">Notional (PWh)</th>
                    <th className="pb-3 px-3">Price / MWh</th>
                    <th className="pb-3 px-3">Settlement Type</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {kexContracts.map((c) => (
                    <tr key={c.contract_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.contract_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.symbol}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{c.issuer}</td>
                      <td className="py-3 px-3 text-amber-400 font-bold">{c.notional_petawatt_hours.toLocaleString()} PWh</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${c.price_per_mwh_usd.toFixed(2)}</td>
                      <td className="py-3 px-3 text-slate-400 font-mono text-[10px]">{c.settlement_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
"""

content = content[:pos] + JSX_PANELS + content[pos:]
print("Added Phase XXXIII JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXIII successfully!")
