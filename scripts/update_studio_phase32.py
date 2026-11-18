import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface InterplanetaryCDSReceipt {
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

NEW_INTERFACES = """interface InterplanetaryCDSReceipt {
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
}

// Directive 94: Tachyon-Horizon Quantum Entangled Interstellar Telemetry Array
interface TachyonPosture {
  array_id: string;
  status: string;
  quantum_channel_type: string;
  effective_propagation_velocity_c: number;
  entanglement_fidelity_pct: number;
  packet_loss_ratio: number;
  active_probe_beacons: number;
  deep_space_range_au: number;
  sub_planckian_jitter_as: number;
  last_telemetry_verification_timestamp: string;
}

interface TachyonNode {
  node_id: string;
  name: string;
  location: string;
  distance_au: number;
  latency_ms: number;
  fidelity_pct: number;
  throughput_tbps: number;
  status: string;
}

interface TachyonVerificationReceipt {
  success: boolean;
  verification_id: string;
  node_id: string;
  node_name: string;
  packets_verified: number;
  latency_picoseconds: number;
  fidelity_pct: number;
  phase_shift_radians: number;
  throughput_tbps: number;
  timestamp: string;
  status: string;
}

// Directive 95: Dyson Swarm Solar Collector Ring Synchronous Microwave Beaming Mesh
interface DysonTelemetry {
  swarm_id: string;
  status: string;
  swarm_architecture: string;
  orbital_perihelion_au: number;
  total_harvested_power_petawatts: number;
  beamed_microwave_frequency_ghz: number;
  rectenna_conversion_efficiency_pct: number;
  active_collector_satellites: number;
  target_planetary_rectennas: number;
  orbital_pointing_accuracy_microrad: number;
  last_energy_beam_timestamp: string;
}

interface DysonCollector {
  collector_id: string;
  name: string;
  location: string;
  power_capacity_petawatts: number;
  rectenna_target: string;
  frequency_ghz: number;
  efficiency_pct: number;
  status: string;
}

interface DysonBeamReceipt {
  success: boolean;
  beam_id: string;
  collector_id: string;
  collector_name: string;
  target_rectenna: string;
  beam_duration_seconds: number;
  power_output_petawatts: number;
  energy_transferred_terajoules: number;
  gyrotron_thermal_margin_pct: number;
  timestamp: string;
  status: string;
}

// Directive 96: Sovereign Inter-Stellar Reserve Currency (ISRC) & Algorithmic Mint Depository
interface ISRCSummary {
  mint_id: string;
  status: string;
  monetary_standard: string;
  total_circulating_isrc: number;
  circulating_valuation_usd: number;
  backing_thermal_energy_petajoules: number;
  sol_flux_beaming_reserve_gw: number;
  interplanetary_clearing_liquidity_usd: number;
  algorithmic_peg_deviation_pct: number;
  participating_central_syndicate_banks: number;
  last_minting_settlement_timestamp: string;
}

interface ISRCReserve {
  vault_id: string;
  name: string;
  location: string;
  energy_petajoules: number;
  minted_isrc: number;
  backing_asset: string;
  status: string;
}

interface ISRCReceipt {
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

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXII interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "interplanetary_bond_cds_clearinghouse"'
NEW_TABS = '| "interplanetary_bond_cds_clearinghouse"\n    | "tachyon_interstellar_telemetry_array"\n    | "dyson_swarm_microwave_beaming_mesh"\n    | "interstellar_reserve_currency_mint"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [bondCDSReceipt, setBondCDSReceipt] = useState<InterplanetaryCDSReceipt | null>(null);"
NEW_STATES = """  const [bondCDSReceipt, setBondCDSReceipt] = useState<InterplanetaryCDSReceipt | null>(null);

  // Tab 94: Tachyon Telemetry Array States
  const [tachyonPosture, setTachyonPosture] = useState<TachyonPosture | null>(null);
  const [tachyonNodes, setTachyonNodes] = useState<TachyonNode[]>([]);
  const [verifyingTachyon, setVerifyingTachyon] = useState<boolean>(false);
  const [tachyonReceipt, setTachyonReceipt] = useState<TachyonVerificationReceipt | null>(null);

  // Tab 95: Dyson Swarm Beaming States
  const [dysonTelemetry, setDysonTelemetry] = useState<DysonTelemetry | null>(null);
  const [dysonCollectors, setDysonCollectors] = useState<DysonCollector[]>([]);
  const [beamingDysonEnergy, setBeamingDysonEnergy] = useState<boolean>(false);
  const [dysonReceipt, setDysonReceipt] = useState<DysonBeamReceipt | null>(null);

  // Tab 96: Interstellar Reserve Currency (ISRC) Mint States
  const [isrcSummary, setISRCSummary] = useState<ISRCSummary | null>(null);
  const [isrcReserves, setISRCReserves] = useState<ISRCReserve[]>([]);
  const [mintingISRC, setMintingISRC] = useState<boolean>(false);
  const [isrcReceipt, setISRCReceipt] = useState<ISRCReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXII states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        bondSumRes, bondTrnRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        bondSumRes, bondTrnRes,
        tachyonPosRes, tachyonNodRes,
        dysonTelRes, dysonColRes,
        isrcSumRes, isrcResRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/finance/interplanetary-bond/summary"),
        fetch("/api/finance/interplanetary-bond/tranches"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/finance/interplanetary-bond/summary"),
        fetch("/api/finance/interplanetary-bond/tranches"),
        fetch("/api/security/tachyon-telemetry/posture"),
        fetch("/api/security/tachyon-telemetry/nodes"),
        fetch("/api/infrastructure/dyson-swarm/telemetry"),
        fetch("/api/infrastructure/dyson-swarm/collectors"),
        fetch("/api/finance/interstellar-currency/summary"),
        fetch("/api/finance/interstellar-currency/reserves"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (bondTrnRes && bondTrnRes.ok) {
        const data: BondTranche[] = await bondTrnRes.json();
        setInterplanetaryBondTranches(data);
      }"""

NEW_FETCH_SETTERS = """      if (bondTrnRes && bondTrnRes.ok) {
        const data: BondTranche[] = await bondTrnRes.json();
        setInterplanetaryBondTranches(data);
      }
      if (tachyonPosRes && tachyonPosRes.ok) {
        const data: TachyonPosture = await tachyonPosRes.json();
        setTachyonPosture(data);
      }
      if (tachyonNodRes && tachyonNodRes.ok) {
        const data: TachyonNode[] = await tachyonNodRes.json();
        setTachyonNodes(data);
      }
      if (dysonTelRes && dysonTelRes.ok) {
        const data: DysonTelemetry = await dysonTelRes.json();
        setDysonTelemetry(data);
      }
      if (dysonColRes && dysonColRes.ok) {
        const data: DysonCollector[] = await dysonColRes.json();
        setDysonCollectors(data);
      }
      if (isrcSumRes && isrcSumRes.ok) {
        const data: ISRCSummary = await isrcSumRes.json();
        setISRCSummary(data);
      }
      if (isrcResRes && isrcResRes.ok) {
        const data: ISRCReserve[] = await isrcResRes.json();
        setISRCReserves(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXII fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Issue Sovereign Inter-Planetary Credit Default Swap (CDS)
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

NEW_HANDLERS = """  // Action: Issue Sovereign Inter-Planetary Credit Default Swap (CDS)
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
  };

  // Action: Verify Tachyon-Horizon Quantum Entanglement Deep Space Link
  const handleVerifyTachyonLink = async (nodeId: string = "node-voyager-nexus-01", packets: number = 65536) => {
    setVerifyingTachyon(true);
    try {
      const res = await fetch("/api/security/tachyon-telemetry/verify-link", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, packets }),
      });
      if (res.ok) {
        const data: TachyonVerificationReceipt = await res.json();
        setTachyonReceipt(data);
      }
    } catch (err) {
      console.error("Tachyon link verification failed", err);
    } finally {
      setVerifyingTachyon(false);
    }
  };

  // Action: Beam Synchronous Microwave Solar Flux from Dyson Swarm
  const handleBeamDysonEnergy = async (collectorId: string = "swarm-ring-inner-01", durationSec: number = 3600.0) => {
    setBeamingDysonEnergy(true);
    try {
      const res = await fetch("/api/infrastructure/dyson-swarm/beam-energy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ collector_id: collectorId, duration_seconds: durationSec }),
      });
      if (res.ok) {
        const data: DysonBeamReceipt = await res.json();
        setDysonReceipt(data);
      }
    } catch (err) {
      console.error("Dyson swarm energy beaming failed", err);
    } finally {
      setBeamingDysonEnergy(false);
    }
  };

  // Action: Mint Energy-Backed Sovereign Inter-Stellar Reserve Currency (ISRC)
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

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXII handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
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

NEW_NAV = """        <button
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
        </button>

        <button
          type="button"
          data-testid="tachyon-telemetry-tab"
          onClick={() => setActiveTab("tachyon_interstellar_telemetry_array")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyon_interstellar_telemetry_array"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-violet-400" />
          Tachyon-Horizon Quantum Entangled Interstellar Telemetry
        </button>

        <button
          type="button"
          data-testid="dyson-swarm-tab"
          onClick={() => setActiveTab("dyson_swarm_microwave_beaming_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dyson_swarm_microwave_beaming_mesh"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Dyson Swarm Solar Collector Ring Microwave Beaming Mesh
        </button>

        <button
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

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXII navigation buttons.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 94: Tachyon-Horizon Quantum Entangled Interstellar Telemetry Array */}
      {activeTab === "tachyon_interstellar_telemetry_array" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/60 to-slate-950/80 border border-violet-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-violet-500/10 text-violet-400 border border-violet-500/20">
                  Directive 94 • Superluminal Telemetry
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  {tachyonPosture?.status ?? "SUPERLUMINAL_TELEMETRY_ENTANGLED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-violet-400" />
                Tachyon-Horizon Quantum Entangled Interstellar Telemetry Array
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Superluminal signaling verification array utilizing tachyonic phase-velocity non-local quantum state teleportation across deep-space probe networks with 99.9998% entanglement fidelity and 4.2 attosecond jitter.
              </p>
            </div>

            <button
              type="button"
              data-testid="verify-tachyon-link-btn"
              onClick={() => handleVerifyTachyonLink()}
              disabled={verifyingTachyon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${verifyingTachyon ? "animate-spin" : ""}`} />
              {verifyingTachyon ? "Verifying Entanglement Bell-States..." : "Verify Tachyon Link"}
            </button>
          </div>

          {/* Receipt Banner */}
          {tachyonReceipt && (
            <div
              data-testid="tachyon-verify-receipt"
              className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Tachyon Link Verification Receipt: {tachyonReceipt.verification_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Probe: <span className="font-mono text-violet-300 font-bold">{tachyonReceipt.node_name}</span> | Packets: <span className="font-mono text-cyan-300 font-bold">{tachyonReceipt.packets_verified.toLocaleString()}</span> | Latency: <span className="font-mono text-amber-300 font-bold">{tachyonReceipt.latency_picoseconds} ps</span> | Fidelity: <span className="font-mono text-emerald-400 font-bold">{tachyonReceipt.fidelity_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Non-local tachyonic state teleportation verified; zero packet loss confirmed across {tachyonReceipt.throughput_tbps} Tbps quantum channel with {tachyonReceipt.phase_shift_radians} rad phase deviation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                {tachyonReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-violet-400" /> Phase Velocity
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {(tachyonPosture?.effective_propagation_velocity_c ?? 8500).toLocaleString()} c
              </p>
              <span className="text-[10px] text-violet-400 font-mono">
                Tachyonic Superluminal Channel
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Entanglement Fidelity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {tachyonPosture?.entanglement_fidelity_pct ?? 99.9998}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Packet Loss: {tachyonPosture?.packet_loss_ratio ?? 1e-7}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-amber-400" /> Deep Space Range
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {tachyonPosture?.deep_space_range_au ?? 125.0} AU
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Interstellar Heliopause Coverage
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-emerald-400" /> Sub-Planckian Jitter
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {tachyonPosture?.sub_planckian_jitter_as ?? 4.2} as
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Probes: {tachyonPosture?.active_probe_beacons ?? 48} Active Beacons
              </span>
            </div>
          </div>

          {/* Nodes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-violet-400" />
                Tachyonic Entanglement Deep Space Probe Relays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {tachyonNodes.length} Deep Space Beacons
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Probe Beacon Name</th>
                    <th className="pb-3 px-3">Distance / Location</th>
                    <th className="pb-3 px-3">Latency</th>
                    <th className="pb-3 px-3">Fidelity</th>
                    <th className="pb-3 px-3">Throughput</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {tachyonNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{n.name}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{n.location}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{n.latency_ms} ms</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{n.fidelity_pct}%</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{n.throughput_tbps} Tbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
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

      {/* TAB 95: Dyson Swarm Solar Collector Ring Synchronous Microwave Beaming Mesh */}
      {activeTab === "dyson_swarm_microwave_beaming_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">
                  Directive 95 • Circumsolar Power Swarm
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  {dysonTelemetry?.status ?? "CIRCUMSOLAR_BEAMING_SYNCHRONIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-amber-400" />
                Dyson Swarm Solar Collector Ring Synchronous Microwave Beaming Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Circumsolar orbital swarm of 1.25M concentrated photovoltaic collectors at 0.28 AU beaming 120.0 Petawatts of clean electrical power via 140 GHz phased gyrotron beams with 94.6% rectenna conversion efficiency.
              </p>
            </div>

            <button
              type="button"
              data-testid="beam-dyson-energy-btn"
              onClick={() => handleBeamDysonEnergy()}
              disabled={beamingDysonEnergy}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-600 hover:from-amber-500 hover:to-yellow-500 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${beamingDysonEnergy ? "animate-spin" : ""}`} />
              {beamingDysonEnergy ? "Transmitting Gyrotron Solar Beam..." : "Beam Microwave Solar Flux"}
            </button>
          </div>

          {/* Receipt Banner */}
          {dysonReceipt && (
            <div
              data-testid="dyson-beam-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Dyson Microwave Energy Beaming Receipt: {dysonReceipt.beam_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Collector: <span className="font-mono text-amber-300 font-bold">{dysonReceipt.collector_name}</span> | Target: <span className="font-mono text-cyan-300 font-bold">{dysonReceipt.target_rectenna}</span> | Beamed Power: <span className="font-mono text-amber-400 font-bold">{dysonReceipt.power_output_petawatts} PW</span> | Energy Transferred: <span className="font-mono text-emerald-300 font-bold">{dysonReceipt.energy_transferred_terajoules.toLocaleString()} TJ</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Continuous 140 GHz microwave transmission lock established; gyrotron thermal margin steady at {dysonReceipt.gyrotron_thermal_margin_pct}%.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {dysonReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Harvested Power
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {dysonTelemetry?.total_harvested_power_petawatts ?? 120.0} PW
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Circumsolar Photovoltaic Swarm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Radio className="w-3.5 h-3.5 text-cyan-400" /> Beaming Frequency
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {dysonTelemetry?.beamed_microwave_frequency_ghz ?? 140.0} GHz
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Rectenna Efficiency: {dysonTelemetry?.rectenna_conversion_efficiency_pct ?? 94.6}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-emerald-400" /> Swarm Satellites
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {((dysonTelemetry?.active_collector_satellites ?? 1250000) / 1e6).toFixed(2)}M Units
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Perihelion Orbit: {dysonTelemetry?.orbital_perihelion_au ?? 0.28} AU
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-indigo-400" /> Pointing Accuracy
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {dysonTelemetry?.orbital_pointing_accuracy_microrad ?? 0.015} µrad
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Target Rectennas: {dysonTelemetry?.target_planetary_rectennas ?? 16} Planetary Stations
              </span>
            </div>
          </div>

          {/* Collectors Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-amber-400" />
                Circumsolar Photovoltaic Concentrator Swarm Arrays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {dysonCollectors.length} Orbital Collector Rings
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Collector ID</th>
                    <th className="pb-3 px-3">Swarm Ring Name</th>
                    <th className="pb-3 px-3">Circumsolar Orbit</th>
                    <th className="pb-3 px-3">Power Capacity</th>
                    <th className="pb-3 px-3">Target Rectenna</th>
                    <th className="pb-3 px-3">Efficiency</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dysonCollectors.map((c) => (
                    <tr key={c.collector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.collector_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{c.location}</td>
                      <td className="py-3 px-3 text-amber-400 font-bold">{c.power_capacity_petawatts} PW</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{c.rectenna_target}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.efficiency_pct}%</td>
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

      {/* TAB 96: Sovereign Inter-Stellar Reserve Currency (ISRC) & Algorithmic Mint Depository */}
      {activeTab === "interstellar_reserve_currency_mint" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  Directive 96 • Energy-Backed Sovereign Currency
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  {isrcSummary?.status ?? "ENERGY_BACKED_ISRC_STANDARD_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-emerald-400" />
                Sovereign Inter-Stellar Reserve Currency (ISRC) &amp; Algorithmic Mint Depository
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Energy-backed sovereign currency standard denominated in Joule-Megawatt-Hour equivalents (1 ISRC = 100 MWh of beamed circumsolar flux) backed by 208,800 PJ of energy reserves across 24 central syndicate banks.
              </p>
            </div>

            <button
              type="button"
              data-testid="mint-isrc-currency-btn"
              onClick={() => handleMintISRC()}
              disabled={mintingISRC}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${mintingISRC ? "animate-spin" : ""}`} />
              {mintingISRC ? "Minting Energy-Backed ISRC..." : "Mint Sovereign ISRC"}
            </button>
          </div>

          {/* Receipt Banner */}
          {isrcReceipt && (
            <div
              data-testid="isrc-mint-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    ISRC Energy Minting Receipt: {isrcReceipt.mint_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Depository: <span className="font-mono text-emerald-300 font-bold">{isrcReceipt.vault_name}</span> | Minted: <span className="font-mono text-emerald-400 font-bold">{isrcReceipt.minted_isrc.toLocaleString()} ISRC</span> | Energy Backing: <span className="font-mono text-cyan-300 font-bold">{isrcReceipt.energy_allocated_mwh.toLocaleString()} MWh</span> | Cleared Value: <span className="font-mono text-amber-300 font-bold">${(isrcReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Solar flux power allocation locked; cryptographic minting ledger updated under Basel IV Solar Flux Accord peg ratio ${isrcReceipt.peg_ratio} USD/ISRC.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {isrcReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Circulating ISRC
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {((isrcSummary?.total_circulating_isrc ?? 580000000) / 1e6).toFixed(1)}M ISRC
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Valuation: ${((isrcSummary?.circulating_valuation_usd ?? 29000000000) / 1e9).toFixed(1)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-amber-400" /> Backing Energy Reserve
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {(isrcSummary?.backing_thermal_energy_petajoules ?? 208800).toLocaleString()} PJ
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Sol-Flux: {(isrcSummary?.sol_flux_beaming_reserve_gw ?? 58000).toLocaleString()} GW
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-cyan-400" /> Clearing Liquidity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                ${((isrcSummary?.interplanetary_clearing_liquidity_usd ?? 12500000000) / 1e9).toFixed(1)}B
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                Peg Deviation: {((isrcSummary?.algorithmic_peg_deviation_pct ?? 0.0002) * 100).toFixed(4)}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Building className="w-3.5 h-3.5 text-indigo-400" /> Central Syndicate Banks
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {isrcSummary?.participating_central_syndicate_banks ?? 24} Central Banks
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Basel IV Solar Flux Accord
              </span>
            </div>
          </div>

          {/* Reserves Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <DollarSign className="w-4 h-4 text-emerald-400" />
                Basel IV Solar Flux Energy Reserve Depository Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {isrcReserves.length} Sovereign Depository Vaults
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Depository Vault Name</th>
                    <th className="pb-3 px-3">Orbital / Planetary Location</th>
                    <th className="pb-3 px-3">Energy Reserve</th>
                    <th className="pb-3 px-3">Minted ISRC</th>
                    <th className="pb-3 px-3">Backing Asset</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {isrcReserves.map((r) => (
                    <tr key={r.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{r.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{r.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{r.location}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{r.energy_petajoules.toLocaleString()} PJ</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{r.minted_isrc.toLocaleString()} ISRC</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{r.backing_asset}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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

content = content[:pos] + JSX_PANELS + content[pos:]
print("Added Phase XXXII JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXII successfully!")
