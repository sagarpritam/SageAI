import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces before export default function
INTERFACES = """// Directive 107: Galactic Core Supermassive Black Hole Penrose Process HyperGrid
interface GalacticHypergridTelemetry {
  grid_id: string;
  core_target: string;
  penrose_extraction_efficiency_pct: number;
  spin_parameter_a: number;
  total_power_harvested_exawatts: number;
  magnetic_reconnection_ring_stability_pct: number;
  active_subgrid_nodes: number;
  last_modulation_timestamp: string;
}

interface GalacticHypergridNode {
  node_id: string;
  node_name: string;
  distance_rs: number;
  flux_exawatts: number;
  plasma_beta: number;
  status: string;
}

interface GalacticPowerDispatchReceipt {
  dispatch_id: string;
  node_id: string;
  target_arm: string;
  modulated_power_exawatts: number;
  penrose_efficiency_pct: number;
  status: string;
  timestamp: string;
}

// Directive 108: Tachyonic Sterile Neutrino Galactic Causal Perimeter
interface TachyonicPerimeterPosture {
  perimeter_id: string;
  causal_consistency_index_pct: number;
  superluminal_detection_latency_ps: number;
  active_detector_arrays: number;
  monitored_ctc_hotspots: number;
  chronoclasm_dampening_readiness_pct: number;
  last_incident_timestamp: string;
}

interface TachyonicDetectorArray {
  array_id: string;
  array_name: string;
  sector: string;
  sterile_neutrino_flux_gev: number;
  causal_drift_femtosec: number;
  status: string;
}

interface CausalAnomalySuppressionReceipt {
  event_id: string;
  array_id: string;
  anomaly_type: string;
  dampening_energy_terajoules: number;
  residual_drift_femtosec: number;
  status: string;
  timestamp: string;
}

// Directive 109: Trans-Galactic Sovereign Wealth Fund & Multiverse Hedge Arbitrage
interface TransGalacticWealthSummary {
  fund_id: string;
  aum_quadrillion_usd: number;
  sovereign_governance: string;
  relativistic_arbitrage_yield_apy: number;
  time_dilation_hedging_ratio: number;
  multiverse_synthetic_reserves_pct: number;
  active_sovereign_tranches: number;
  last_rebalance_timestamp: string;
}

interface TransGalacticTranche {
  tranche_id: string;
  tranche_name: string;
  allocation_quadrillion_usd: number;
  relativistic_beta: number;
  yield_apy: number;
  jurisdiction: string;
  status: string;
}

interface TransGalacticRebalanceReceipt {
  rebalance_id: string;
  target_tranche_id: string;
  rebalance_capital_quadrillion_usd: number;
  target_arbitrage_yield_apy: number;
  resulting_aum_quadrillion_usd: number;
  status: string;
  timestamp: string;
}

"""

anchor_interfaces = "interface EntropyRetirementReceipt {"
pos_interfaces = content.find(anchor_interfaces)
if pos_interfaces == -1:
    raise ValueError("Could not find EntropyRetirementReceipt anchor")
# Find end of EntropyRetirementReceipt
end_of_entropy_receipt = content.find("}", pos_interfaces) + 1
content = content[:end_of_entropy_receipt] + "\n\n" + INTERFACES + content[end_of_entropy_receipt:]
print("Added Phase XXXVII interfaces.")

# 2. Update activeTab union
OLD_UNION = """    | "matrioshka_brain_computation_mesh"
    | "galactic_arm_qkd_repeater_constellation"
    | "interstellar_carbon_credit_dao"
  >("cti");"""

NEW_UNION = """    | "matrioshka_brain_computation_mesh"
    | "galactic_arm_qkd_repeater_constellation"
    | "interstellar_carbon_credit_dao"
    | "kardashev_type3_galactic_megagrid"
    | "tachyonic_neutrino_perimeter_shield"
    | "trans_galactic_sovereign_wealth_fund"
  >("cti");"""

if OLD_UNION in content:
    content = content.replace(OLD_UNION, NEW_UNION)
    print("Updated activeTab union.")
else:
    raise ValueError("Could not find activeTab union anchor")

# 3. Add States
OLD_STATES = """  // Tab 106: Interstellar Entropy DAO States
  const [entropyDAOSummary, setEntropyDAOSummary] = useState<EntropyDAOSummary | null>(null);
  const [entropyDAOVaults, setEntropyDAOVaults] = useState<EntropySinkVault[]>([]);
  const [retiringEntropyOffset, setRetiringEntropyOffset] = useState<boolean>(false);
  const [entropyDAOReceipt, setEntropyDAOReceipt] = useState<EntropyRetirementReceipt | null>(null);"""

NEW_STATES = """  // Tab 106: Interstellar Entropy DAO States
  const [entropyDAOSummary, setEntropyDAOSummary] = useState<EntropyDAOSummary | null>(null);
  const [entropyDAOVaults, setEntropyDAOVaults] = useState<EntropySinkVault[]>([]);
  const [retiringEntropyOffset, setRetiringEntropyOffset] = useState<boolean>(false);
  const [entropyDAOReceipt, setEntropyDAOReceipt] = useState<EntropyRetirementReceipt | null>(null);

  // Tab 107: Galactic Core HyperGrid States
  const [hypergridTelemetry, setHypergridTelemetry] = useState<GalacticHypergridTelemetry | null>(null);
  const [hypergridNodes, setHypergridNodes] = useState<GalacticHypergridNode[]>([]);
  const [modulatingPower, setModulatingPower] = useState<boolean>(false);
  const [hypergridReceipt, setHypergridReceipt] = useState<GalacticPowerDispatchReceipt | null>(null);

  // Tab 108: Tachyonic Causal Perimeter States
  const [tachyonicPosture, setTachyonicPosture] = useState<TachyonicPerimeterPosture | null>(null);
  const [tachyonicDetectors, setTachyonicDetectors] = useState<TachyonicDetectorArray[]>([]);
  const [suppressingAnomaly, setSuppressingAnomaly] = useState<boolean>(false);
  const [tachyonicReceipt, setTachyonicReceipt] = useState<CausalAnomalySuppressionReceipt | null>(null);

  // Tab 109: Trans-Galactic Sovereign Wealth Fund States
  const [wealthSummary, setWealthSummary] = useState<TransGalacticWealthSummary | null>(null);
  const [wealthTranches, setWealthTranches] = useState<TransGalacticTranche[]>([]);
  const [rebalancingTranche, setRebalancingTranche] = useState<boolean>(false);
  const [wealthReceipt, setWealthReceipt] = useState<TransGalacticRebalanceReceipt | null>(null);"""

if OLD_STATES in content:
    content = content.replace(OLD_STATES, NEW_STATES)
    print("Added Phase XXXVII states.")
else:
    raise ValueError("Could not find states anchor")

# 4. Add Fetches in fetchCbdcLiquidity Promise.all
OLD_FETCHES = """        fetch("/api/security/galactic-qkd/constellations"),
        fetch("/api/finance/interstellar-entropy-dao/summary"),
        fetch("/api/finance/interstellar-entropy-dao/vaults"),
      ]);"""

NEW_FETCHES = """        fetch("/api/security/galactic-qkd/constellations"),
        fetch("/api/finance/interstellar-entropy-dao/summary"),
        fetch("/api/finance/interstellar-entropy-dao/vaults"),
        fetch("/api/infrastructure/galactic-hypergrid/telemetry"),
        fetch("/api/infrastructure/galactic-hypergrid/nodes"),
        fetch("/api/security/tachyonic-causal-perimeter/status"),
        fetch("/api/security/tachyonic-causal-perimeter/detectors"),
        fetch("/api/finance/trans-galactic-wealth-fund/summary"),
        fetch("/api/finance/trans-galactic-wealth-fund/tranches"),
      ]);"""

if OLD_FETCHES in content:
    content = content.replace(OLD_FETCHES, NEW_FETCHES)
    print("Updated Promise.all fetches.")
else:
    raise ValueError("Could not find fetch anchor")

# Update destructuring / assignment
OLD_ASSIGNMENTS = """      if (edaoVltRes && edaoVltRes.ok) {
        const data: EntropySinkVault[] = await edaoVltRes.json();
        setEntropyDAOVaults(data);
      }"""

NEW_ASSIGNMENTS = """      if (edaoVltRes && edaoVltRes.ok) {
        const data: EntropySinkVault[] = await edaoVltRes.json();
        setEntropyDAOVaults(data);
      }
      if (ghTelRes && ghTelRes.ok) {
        const data: GalacticHypergridTelemetry = await ghTelRes.json();
        setHypergridTelemetry(data);
      }
      if (ghNodRes && ghNodRes.ok) {
        const data: GalacticHypergridNode[] = await ghNodRes.json();
        setHypergridNodes(data);
      }
      if (tcpStatRes && tcpStatRes.ok) {
        const data: TachyonicPerimeterPosture = await tcpStatRes.json();
        setTachyonicPosture(data);
      }
      if (tcpDetRes && tcpDetRes.ok) {
        const data: TachyonicDetectorArray[] = await tcpDetRes.json();
        setTachyonicDetectors(data);
      }
      if (tgwSumRes && tgwSumRes.ok) {
        const data: TransGalacticWealthSummary = await tgwSumRes.json();
        setWealthSummary(data);
      }
      if (tgwTrnRes && tgwTrnRes.ok) {
        const data: TransGalacticTranche[] = await tgwTrnRes.json();
        setWealthTranches(data);
      }"""

# Also check Promise.all destructuring array names:
# Let's inspect where edaoVltRes was defined in destructuring
pos_destruct = content.find("edaoVltRes")
print("Found edaoVltRes at:", pos_destruct)

# Let's check the lines around edaoVltRes
start_sub = max(0, pos_destruct - 200)
end_sub = min(len(content), pos_destruct + 200)
print("Context around edaoVltRes:")
print(content[start_sub:end_sub])

# Let's see how destructuring was done
OLD_DESTRUCT = "        edaoSumRes, edaoVltRes,"

NEW_DESTRUCT = """        edaoSumRes, edaoVltRes,
        ghTelRes, ghNodRes,
        tcpStatRes, tcpDetRes,
        tgwSumRes, tgwTrnRes,"""

if OLD_DESTRUCT in content:
    content = content.replace(OLD_DESTRUCT, NEW_DESTRUCT)
    print("Updated destructuring array.")
else:
    raise ValueError("Could not find destructuring anchor")

if OLD_ASSIGNMENTS in content:
    content = content.replace(OLD_ASSIGNMENTS, NEW_ASSIGNMENTS)
    print("Updated data setters.")
else:
    raise ValueError("Could not find data setters anchor")

# 5. Add Action Handlers
ACTION_HANDLERS = """
  // Action: Modulate Galactic Core HyperGrid Power
  const handleModulateHypergridPower = async (nodeId: string = "SGR-RING-01", targetArm: string = "Orion Spur Deep Trunk", powerExawatts: number = 5000.0) => {
    setModulatingPower(true);
    try {
      const res = await fetch("/api/infrastructure/galactic-hypergrid/modulate-power", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_arm: targetArm, modulated_power_exawatts: powerExawatts }),
      });
      if (res.ok) {
        const data: GalacticPowerDispatchReceipt = await res.json();
        setHypergridReceipt(data);
      }
    } catch (err) {
      console.error("HyperGrid power modulation failed", err);
    } finally {
      setModulatingPower(false);
    }
  };

  // Action: Suppress Tachyonic Causal Anomaly
  const handleSuppressCausalAnomaly = async (arrayId: string = "TCP-SGR-01", anomalyType: string = "Closed Timelike Curve Metric Perturbation", energyTJ: number = 840.5) => {
    setSuppressingAnomaly(true);
    try {
      const res = await fetch("/api/security/tachyonic-causal-perimeter/suppress-anomaly", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ array_id: arrayId, anomaly_type: anomalyType, dampening_energy_terajoules: energyTJ }),
      });
      if (res.ok) {
        const data: CausalAnomalySuppressionReceipt = await res.json();
        setTachyonicReceipt(data);
      }
    } catch (err) {
      console.error("Causal anomaly suppression failed", err);
    } finally {
      setSuppressingAnomaly(false);
    }
  };

  // Action: Rebalance Trans-Galactic Sovereign Wealth Tranche
  const handleRebalanceWealthTranche = async (trancheId: string = "TGWF-CORE-01", capitalQuadrillion: number = 1.25) => {
    setRebalancingTranche(true);
    try {
      const res = await fetch("/api/finance/trans-galactic-wealth-fund/rebalance", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target_tranche_id: trancheId, rebalance_capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: TransGalacticRebalanceReceipt = await res.json();
        setWealthReceipt(data);
      }
    } catch (err) {
      console.error("Trans-galactic fund rebalance failed", err);
    } finally {
      setRebalancingTranche(false);
    }
  };
"""

OLD_HANDLER_ANCHOR = """  // Action: Retire Interstellar Entropy & Carbon Offsets under Basel VII Accord
  const handleRetireEntropyOffset = async (vaultId: string = "vault-orion-cloud-01", entropyPetajoules: number = 12000.0) => {
    setRetiringEntropyOffset(true);
    try {
      const res = await fetch("/api/finance/interstellar-entropy-dao/retire-offset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, entropy_petajoules: entropyPetajoules }),
      });
      if (res.ok) {
        const data: EntropyRetirementReceipt = await res.json();
        setEntropyDAOReceipt(data);
      }
    } catch (err) {
      console.error("Entropy offset retirement failed", err);
    } finally {
      setRetiringEntropyOffset(false);
    }
  };"""

if OLD_HANDLER_ANCHOR in content:
    content = content.replace(OLD_HANDLER_ANCHOR, OLD_HANDLER_ANCHOR + ACTION_HANDLERS)
    print("Added Phase XXXVII action handlers.")
else:
    raise ValueError("Could not find action handlers anchor")

# 6. Tab Navigation Buttons
OLD_TAB_BTN = """        <button
          type="button"
          data-testid="interstellar-entropy-tab"
          onClick={() => setActiveTab("interstellar_carbon_credit_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_carbon_credit_dao"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-emerald-400" />
          Kardashev Type-II Interstellar Carbon &amp; Entropy Offset DAO
        </button>"""

NEW_TAB_BTNS = """        <button
          type="button"
          data-testid="interstellar-entropy-tab"
          onClick={() => setActiveTab("interstellar_carbon_credit_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_carbon_credit_dao"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-emerald-400" />
          Kardashev Type-II Interstellar Carbon &amp; Entropy Offset DAO
        </button>

        <button
          type="button"
          data-testid="galactic-hypergrid-tab"
          onClick={() => setActiveTab("kardashev_type3_galactic_megagrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kardashev_type3_galactic_megagrid"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-amber-400" />
          Galactic Core Supermassive Black Hole Penrose HyperGrid
        </button>

        <button
          type="button"
          data-testid="tachyonic-causal-tab"
          onClick={() => setActiveTab("tachyonic_neutrino_perimeter_shield")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyonic_neutrino_perimeter_shield"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4 text-purple-400" />
          Tachyonic Sterile Neutrino Galactic Causal Perimeter
        </button>

        <button
          type="button"
          data-testid="trans-galactic-wealth-tab"
          onClick={() => setActiveTab("trans_galactic_sovereign_wealth_fund")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "trans_galactic_sovereign_wealth_fund"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-emerald-400" />
          Trans-Galactic Sovereign Wealth Fund &amp; Multiverse Arbitrage
        </button>"""

if OLD_TAB_BTN in content:
    content = content.replace(OLD_TAB_BTN, NEW_TAB_BTNS)
    print("Added Phase XXXVII tab buttons.")
else:
    raise ValueError("Could not find tab buttons anchor")

# 7. Add JSX Panels at the end
# Find end of Tab 106 panel
TAB106_END = """                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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
      )}"""

NEW_PANELS = """

      {/* TAB 107: Galactic Core Supermassive Black Hole Penrose Process HyperGrid */}
      {activeTab === "kardashev_type3_galactic_megagrid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 107 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  HARVESTING_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Zap className="w-5 h-5 text-amber-400" />
                Galactic Core Supermassive Black Hole Penrose Process HyperGrid
              </h2>
              <p className="text-xs text-slate-400">
                Relativistic ergosphere extraction harness tapping Sagittarius A* frame dragging at 92.4% Penrose efficiency.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="modulate-hypergrid-power-btn"
                onClick={() => handleModulateHypergridPower()}
                disabled={modulatingPower}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-700 hover:from-amber-500 hover:to-yellow-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {modulatingPower ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Zap className="w-4 h-4" />
                )}
                {modulatingPower ? "Modulating Ergosphere..." : "Modulate HyperGrid Power"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {hypergridReceipt && (
            <div className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-center justify-between text-xs font-mono text-amber-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-amber-400" />
                <span>
                  Power Modulated: {hypergridReceipt.dispatch_id} — {hypergridReceipt.target_arm} ({hypergridReceipt.modulated_power_exawatts} EW @ {hypergridReceipt.penrose_efficiency_pct}% Penrose Efficiency)
                </span>
              </div>
              <span className="text-slate-400">{hypergridReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Harvested Power</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {(hypergridTelemetry?.total_power_harvested_exawatts ?? 84500.0).toLocaleString()} EW
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Continuous Exawatt Feed</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Penrose Efficiency</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {hypergridTelemetry?.penrose_extraction_efficiency_pct ?? 92.4}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Ergosphere Spin Tap</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Kerr Spin Parameter</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                a = {hypergridTelemetry?.spin_parameter_a ?? 0.94}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Extreme Kerr Rotation</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Reconnection Stability</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">
                {hypergridTelemetry?.magnetic_reconnection_ring_stability_pct ?? 99.88}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">MHD Dynamo Confinement</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Zap className="w-4 h-4 text-amber-400" />
              Galactic Core Ergosphere Subgrid Nodes &amp; Trunk Waveguides
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Node Name</th>
                    <th className="pb-3 px-3">Distance (Rs)</th>
                    <th className="pb-3 px-3">Power Flux (EW)</th>
                    <th className="pb-3 px-3">Plasma Beta</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {hypergridNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{n.node_name}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{n.distance_rs.toFixed(2)} Rs</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{n.flux_exawatts.toLocaleString()} EW</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{n.plasma_beta}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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

      {/* TAB 108: Tachyonic Sterile Neutrino Galactic Causal Perimeter */}
      {activeTab === "tachyonic_neutrino_perimeter_shield" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-purple-950/40 via-slate-900/60 to-slate-950/80 border border-purple-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                  Directive 108 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-purple-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-purple-400 animate-pulse" />
                  PERIMETER_SECURE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <ShieldAlert className="w-5 h-5 text-purple-400" />
                Tachyonic Sterile Neutrino Galactic Causal Perimeter
              </h2>
              <p className="text-xs text-slate-400">
                Superluminal sterile neutrino sensor arrays guarding against closed timelike curve (CTC) metric tampering.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="suppress-causal-anomaly-btn"
                onClick={() => handleSuppressCausalAnomaly()}
                disabled={suppressingAnomaly}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-500 hover:to-indigo-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {suppressingAnomaly ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <ShieldAlert className="w-4 h-4" />
                )}
                {suppressingAnomaly ? "Dampening Chronoclasm..." : "Suppress Causal Anomaly"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {tachyonicReceipt && (
            <div className="p-4 rounded-xl bg-purple-500/10 border border-purple-500/30 flex items-center justify-between text-xs font-mono text-purple-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-purple-400" />
                <span>
                  Chronoclasm Dampened: {tachyonicReceipt.event_id} — {tachyonicReceipt.anomaly_type} ({tachyonicReceipt.dampening_energy_terajoules} TJ, Residual Drift: {tachyonicReceipt.residual_drift_femtosec} fs)
                </span>
              </div>
              <span className="text-slate-400">{tachyonicReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Causal Consistency</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">
                {tachyonicPosture?.causal_consistency_index_pct ?? 99.9998}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Novikov Consistency Metric</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Detection Latency</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {tachyonicPosture?.superluminal_detection_latency_ps ?? 0.014} ps
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Superluminal Phase Tap</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Monitored CTC Hotspots</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {tachyonicPosture?.monitored_ctc_hotspots ?? 12}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Kerr-Newman Horizons</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Dampening Readiness</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {tachyonicPosture?.chronoclasm_dampening_readiness_pct ?? 99.96}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Chronoclasm Counter-Wave</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <ShieldAlert className="w-4 h-4 text-purple-400" />
              Galactic Causal Perimeter Sterile Neutrino Detector Arrays
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Array ID</th>
                    <th className="pb-3 px-3">Array Name</th>
                    <th className="pb-3 px-3">Galactic Sector</th>
                    <th className="pb-3 px-3">Neutrino Flux (GeV)</th>
                    <th className="pb-3 px-3">Causal Drift (fs)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {tachyonicDetectors.map((d) => (
                    <tr key={d.array_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{d.array_id}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{d.array_name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{d.sector}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(d.sterile_neutrino_flux_gev / 1e6).toFixed(1)}M GeV</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{d.causal_drift_femtosec} fs</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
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

      {/* TAB 109: Trans-Galactic Sovereign Wealth Fund & Multiverse Hedge Arbitrage */}
      {activeTab === "trans_galactic_sovereign_wealth_fund" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 109 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  PORTFOLIO_ACCRETING
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Globe className="w-5 h-5 text-emerald-400" />
                Trans-Galactic Sovereign Wealth Fund &amp; Multiverse Hedge Arbitrage
              </h2>
              <p className="text-xs text-slate-400">
                Sovereign reserve treasury balancing cross-arm capital allocations and relativistic time-dilation hedge arbitrage.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="rebalance-wealth-tranche-btn"
                onClick={() => handleRebalanceWealthTranche()}
                disabled={rebalancingTranche}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {rebalancingTranche ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Globe className="w-4 h-4" />
                )}
                {rebalancingTranche ? "Deploying Capital..." : "Rebalance Sovereign Tranche"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {wealthReceipt && (
            <div className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-between text-xs font-mono text-emerald-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                <span>
                  Tranche Rebalanced: {wealthReceipt.rebalance_id} — {wealthReceipt.target_tranche_id} (+${wealthReceipt.rebalance_capital_quadrillion_usd}Q USD, Yield: {wealthReceipt.target_arbitrage_yield_apy}% APY, Total AUM: ${wealthReceipt.resulting_aum_quadrillion_usd}Q)
                </span>
              </div>
              <span className="text-slate-400">{wealthReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Sovereign AUM</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                ${wealthSummary?.aum_quadrillion_usd ?? 45.8}Q USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Intergalactic Reserve Assets</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Arbitrage Yield</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {wealthSummary?.relativistic_arbitrage_yield_apy ?? 14.85}% APY
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Time Dilation Accretion</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Hedge Ratio</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">
                {wealthSummary?.time_dilation_hedging_ratio ?? 1.95}x
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Lorentz Factor Protected</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Synthetic Reserves</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {wealthSummary?.multiverse_synthetic_reserves_pct ?? 38.4}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Multiverse Cross-Peg</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Globe className="w-4 h-4 text-emerald-400" />
              Trans-Galactic Sovereign Portfolio Allocation Tranches
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Tranche ID</th>
                    <th className="pb-3 px-3">Tranche Name</th>
                    <th className="pb-3 px-3">Allocation (Q USD)</th>
                    <th className="pb-3 px-3">Relativistic Beta</th>
                    <th className="pb-3 px-3">Yield (APY)</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {wealthTranches.map((t) => (
                    <tr key={t.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{t.tranche_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{t.tranche_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">${t.allocation_quadrillion_usd.toFixed(1)}Q</td>
                      <td className="py-3 px-3 text-purple-400 font-bold">{t.relativistic_beta}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{t.yield_apy}%</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{t.jurisdiction}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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

pos_tab106 = content.find(TAB106_END)
if pos_tab106 == -1:
    raise ValueError("Could not find TAB106_END anchor")

insert_pos = pos_tab106 + len(TAB106_END)
content = content[:insert_pos] + NEW_PANELS + content[insert_pos:]
print("Added Phase XXXVII JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase XXXVII!")
