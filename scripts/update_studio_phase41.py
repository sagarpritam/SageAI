import sys
from pathlib import Path

studio_path = Path("sage-web/src/components/GlobalScaleSyndicateStudio.tsx")
content = studio_path.read_text(encoding="utf-8")

# 1. Interfaces
old_ifaces = """interface UniversalExpansionAuctionReceipt {
  auction_id: string;
  tranche_id: string;
  allocated_capital_quadrillion_usd: number;
  cleared_yield_apy: number;
  resulting_securitized_total_quadrillion_usd: number;
  status: string;
  timestamp: string;
}"""

new_ifaces = old_ifaces + """

// Directive 119: Anyonic Surface-Code Non-Abelian Braid Quantum Memory Substrate
interface TopologicalQuantumMemoryTelemetry {
  substrate_id: string;
  logical_qubit_capacity: number;
  surface_code_distance: number;
  non_abelian_braid_error_rate: number;
  coherence_half_life_hours: number;
  anyon_fusion_fidelity_pct: number;
  active_memory_banks: number;
  last_braid_cycle: string;
}

interface TopologicalMemoryBank {
  bank_id: string;
  bank_name: string;
  logical_qubits: number;
  anyon_pairs_braided: number;
  thermal_quench_kelvin: number;
  status: string;
}

interface TopologicalBraidReceipt {
  operation_id: string;
  bank_id: string;
  qubits_braided: number;
  braid_sequence: string;
  fidelity_achieved_pct: number;
  status: string;
  timestamp: string;
}

// Directive 120: QED Strong-Field Vacuum Polarization & Birefringence Stealth Cloak
interface VacuumBirefringencePosture {
  cloak_id: string;
  critical_schwinger_field_tesla: number;
  vacuum_birefringence_delta_n: number;
  radar_cross_section_attenuation_db: number;
  gamma_absorption_polarization_pct: number;
  active_cloak_nodes: number;
  last_polarization_cycle: string;
}

interface VacuumCloakNode {
  node_id: string;
  node_name: string;
  magnetic_field_tesla: number;
  optical_depth_warping: number;
  attenuation_db: number;
  status: string;
}

interface VacuumBirefringenceModulationReceipt {
  event_id: string;
  node_id: string;
  target_field_tesla: number;
  delta_n_achieved: number;
  attenuation_achieved_db: number;
  status: string;
  timestamp: string;
}

// Directive 121: Relic Big Bang Cosmic Neutrino Background (CNB) Relativistic Velocity Arbitrage DEX
interface CosmicNeutrinoDEXSummary {
  dex_id: string;
  relic_neutrino_temp_kelvin: number;
  neutrino_number_density_per_cm3: number;
  relativistic_velocity_dispersion_ratio: number;
  total_dex_liquidity_quadrillion_usd: number;
  dex_swap_fee_apy: number;
  active_arbitrage_pools: number;
  last_arbitrage_epoch: string;
}

interface CosmicNeutrinoPool {
  pool_id: string;
  pool_name: string;
  tvl_quadrillion_usd: number;
  flavor_ratio_nu_e_mu_tau: string;
  swap_fee_apy: number;
  cleared_daily_volume_quadrillion_usd: number;
  status: string;
}

interface CosmicNeutrinoArbitrageReceipt {
  tx_id: string;
  pool_id: string;
  arbitrage_volume_quadrillion_usd: number;
  cleared_apy: number;
  resulting_dex_liquidity_quadrillion_usd: number;
  status: string;
  timestamp: string;
}"""

if old_ifaces not in content:
    print("ERROR: old_ifaces not found")
    sys.exit(1)
content = content.replace(old_ifaces, new_ifaces, 1)

# 2. activeTab union
old_union = """    | "quantum_foam_wormhole_fabric"
    | "tachyon_condensate_anti_entropy_shield"
    | "universal_expansion_rate_perpetual_clearinghouse"
  >("cti");"""

new_union = """    | "quantum_foam_wormhole_fabric"
    | "tachyon_condensate_anti_entropy_shield"
    | "universal_expansion_rate_perpetual_clearinghouse"
    | "topological_quantum_memory_array"
    | "vacuum_birefringence_stealth_cloak"
    | "cosmic_neutrino_background_liquidity_dex"
  >("cti");"""

if old_union not in content:
    print("ERROR: old_union not found")
    sys.exit(1)
content = content.replace(old_union, new_union, 1)

# 3. State variables
old_states = """  // Tab 118: Universal Expansion Clearinghouse States
  const [expansionSummary, setExpansionSummary] = useState<UniversalExpansionSummary | null>(null);
  const [expansionTranches, setExpansionTranches] = useState<UniversalExpansionTranche[]>([]);
  const [auctioningExpansion, setAuctioningExpansion] = useState<boolean>(false);
  const [expansionReceipt, setExpansionReceipt] = useState<UniversalExpansionAuctionReceipt | null>(null);"""

new_states = old_states + """

  // Tab 119: Topological Quantum Memory States
  const [tqmTelemetry, setTqmTelemetry] = useState<TopologicalQuantumMemoryTelemetry | null>(null);
  const [tqmBanks, setTqmBanks] = useState<TopologicalMemoryBank[]>([]);
  const [braidingQubits, setBraidingQubits] = useState<boolean>(false);
  const [braidReceipt, setBraidReceipt] = useState<TopologicalBraidReceipt | null>(null);

  // Tab 120: Vacuum Birefringence Cloak States
  const [cloakPosture, setCloakPosture] = useState<VacuumBirefringencePosture | null>(null);
  const [cloakNodes, setCloakNodes] = useState<VacuumCloakNode[]>([]);
  const [modulatingCloak, setModulatingCloak] = useState<boolean>(false);
  const [cloakReceipt, setCloakReceipt] = useState<VacuumBirefringenceModulationReceipt | null>(null);

  // Tab 121: Cosmic Neutrino DEX States
  const [cnbSummary, setCnbSummary] = useState<CosmicNeutrinoDEXSummary | null>(null);
  const [cnbPools, setCnbPools] = useState<CosmicNeutrinoPool[]>([]);
  const [settlingArbitrage, setSettlingArbitrage] = useState<boolean>(false);
  const [cnbReceipt, setCnbReceipt] = useState<CosmicNeutrinoArbitrageReceipt | null>(null);"""

if old_states not in content:
    print("ERROR: old_states not found")
    sys.exit(1)
content = content.replace(old_states, new_states, 1)

# 4. Destructuring in fetchCbdcLiquidity
old_destruct = """        qffTelRes, qffNodRes,
        taeStatRes, taeSecRes,
        uecSumRes, uecTrnRes,
      ] = await Promise.all(["""

new_destruct = """        qffTelRes, qffNodRes,
        taeStatRes, taeSecRes,
        uecSumRes, uecTrnRes,
        tqmTelRes, tqmBnkRes,
        vbcStatRes, vbcNodRes,
        cnbSumRes, cnbPolRes,
      ] = await Promise.all(["""

if old_destruct not in content:
    print("ERROR: old_destruct not found")
    sys.exit(1)
content = content.replace(old_destruct, new_destruct, 1)

# 5. Fetch calls in fetchCbdcLiquidity
old_fetches = """        fetch("/api/finance/universal-expansion-clearinghouse/summary"),
        fetch("/api/finance/universal-expansion-clearinghouse/tranches"),
      ]);"""

new_fetches = """        fetch("/api/finance/universal-expansion-clearinghouse/summary"),
        fetch("/api/finance/universal-expansion-clearinghouse/tranches"),
        fetch("/api/infrastructure/topological-quantum-memory/telemetry"),
        fetch("/api/infrastructure/topological-quantum-memory/banks"),
        fetch("/api/security/vacuum-birefringence-cloak/status"),
        fetch("/api/security/vacuum-birefringence-cloak/nodes"),
        fetch("/api/finance/cosmic-neutrino-dex/summary"),
        fetch("/api/finance/cosmic-neutrino-dex/pools"),
      ]);"""

if old_fetches not in content:
    print("ERROR: old_fetches not found")
    sys.exit(1)
content = content.replace(old_fetches, new_fetches, 1)

# 6. Response processing
old_processing = """      if (uecTrnRes && uecTrnRes.ok) {
        const data: UniversalExpansionTranche[] = await uecTrnRes.json();
        setExpansionTranches(data);
      }"""

new_processing = old_processing + """
      if (tqmTelRes && tqmTelRes.ok) {
        const data: TopologicalQuantumMemoryTelemetry = await tqmTelRes.json();
        setTqmTelemetry(data);
      }
      if (tqmBnkRes && tqmBnkRes.ok) {
        const data: TopologicalMemoryBank[] = await tqmBnkRes.json();
        setTqmBanks(data);
      }
      if (vbcStatRes && vbcStatRes.ok) {
        const data: VacuumBirefringencePosture = await vbcStatRes.json();
        setCloakPosture(data);
      }
      if (vbcNodRes && vbcNodRes.ok) {
        const data: VacuumCloakNode[] = await vbcNodRes.json();
        setCloakNodes(data);
      }
      if (cnbSumRes && cnbSumRes.ok) {
        const data: CosmicNeutrinoDEXSummary = await cnbSumRes.json();
        setCnbSummary(data);
      }
      if (cnbPolRes && cnbPolRes.ok) {
        const data: CosmicNeutrinoPool[] = await cnbPolRes.json();
        setCnbPools(data);
      }"""

if old_processing not in content:
    print("ERROR: old_processing not found")
    sys.exit(1)
content = content.replace(old_processing, new_processing, 1)

# 7. Action handlers
old_handlers = """  // Action: Auction Universal Expansion Derivatives
  const handleAuctionExpansionDerivatives = async (trancheId: string = "UEPC-TRANCHE-HUBBLE-01", capitalQuadrillion: number = 15.0) => {
    setAuctioningExpansion(true);
    try {
      const res = await fetch("/api/finance/universal-expansion-clearinghouse/auction", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: UniversalExpansionAuctionReceipt = await res.json();
        setExpansionReceipt(data);
      }
    } catch (err) {
      console.error("Universal expansion auction failed", err);
    } finally {
      setAuctioningExpansion(false);
    }
  };"""

new_handlers = old_handlers + """

  // Action: Braid Topological Qubits
  const handleBraidTopologicalQubits = async (bankId: string = "TQMA-BANK-ALPHA", qubits: number = 600000, seq: string = "SIGMA_1_SIGMA_2_INV_FIBONACCI") => {
    setBraidingQubits(true);
    try {
      const res = await fetch("/api/infrastructure/topological-quantum-memory/braid", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ bank_id: bankId, qubits_to_braid: qubits, braid_sequence: seq }),
      });
      if (res.ok) {
        const data: TopologicalBraidReceipt = await res.json();
        setBraidReceipt(data);
      }
    } catch (err) {
      console.error("Topological qubit braiding failed", err);
    } finally {
      setBraidingQubits(false);
    }
  };

  // Action: Modulate Vacuum Polarization Cloak
  const handleModulateVacuumPolarization = async (nodeId: string = "VBCL-NODE-PRIME", fieldTesla: number = 2.75e9, deltaN: number = 4.35e-10) => {
    setModulatingCloak(true);
    try {
      const res = await fetch("/api/security/vacuum-birefringence-cloak/modulate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_field_tesla: fieldTesla, delta_n: deltaN }),
      });
      if (res.ok) {
        const data: VacuumBirefringenceModulationReceipt = await res.json();
        setCloakReceipt(data);
      }
    } catch (err) {
      console.error("Vacuum birefringence modulation failed", err);
    } finally {
      setModulatingCloak(false);
    }
  };

  // Action: Settle Cosmic Neutrino Arbitrage
  const handleSettleCnbArbitrage = async (poolId: string = "CNBD-POOL-PRIMORDIAL-01", volumeQuadrillion: number = 12.0) => {
    setSettlingArbitrage(true);
    try {
      const res = await fetch("/api/finance/cosmic-neutrino-dex/arbitrage", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pool_id: poolId, arbitrage_volume_quadrillion_usd: volumeQuadrillion }),
      });
      if (res.ok) {
        const data: CosmicNeutrinoArbitrageReceipt = await res.json();
        setCnbReceipt(data);
      }
    } catch (err) {
      console.error("Cosmic neutrino arbitrage failed", err);
    } finally {
      setSettlingArbitrage(false);
    }
  };"""

if old_handlers not in content:
    print("ERROR: old_handlers not found")
    sys.exit(1)
content = content.replace(old_handlers, new_handlers, 1)

# 8. Tab Navigation Buttons
old_tabs = """        <button
          type="button"
          data-testid="universal-expansion-tab"
          onClick={() => setActiveTab("universal_expansion_rate_perpetual_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "universal_expansion_rate_perpetual_clearinghouse"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-indigo-400" />
          Universal Expansion Clearinghouse &amp; Deceleration DAO
        </button>"""

new_tabs = old_tabs + """

        <button
          type="button"
          data-testid="topological-memory-tab"
          onClick={() => setActiveTab("topological_quantum_memory_array")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "topological_quantum_memory_array"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          Topological Quantum Memory Array
        </button>

        <button
          type="button"
          data-testid="vacuum-cloak-tab"
          onClick={() => setActiveTab("vacuum_birefringence_stealth_cloak")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "vacuum_birefringence_stealth_cloak"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-purple-400" />
          Vacuum Birefringence Stealth Cloak
        </button>

        <button
          type="button"
          data-testid="cosmic-neutrino-dex-tab"
          onClick={() => setActiveTab("cosmic_neutrino_background_liquidity_dex")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_neutrino_background_liquidity_dex"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Cosmic Neutrino Background Arbitrage DEX
        </button>"""

if old_tabs not in content:
    print("ERROR: old_tabs not found")
    sys.exit(1)
content = content.replace(old_tabs, new_tabs, 1)

# 9. Tab Panels (Tabs 119, 120, 121)
tab118_end_anchor = """                    <tr key={t.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{t.tranche_id}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{t.tranche_name}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${t.securitized_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{t.horizon_volume_gpc3} Gpc³</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{t.yield_apy}%</td>
                      <td className="py-3 px-3 text-slate-400 font-sans">{t.jurisdiction}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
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
      )}"""

new_panels = tab118_end_anchor + """

      {/* TAB 119: Anyonic Surface-Code Non-Abelian Braid Quantum Memory Substrate */}
      {activeTab === "topological_quantum_memory_array" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 119 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  BRAID_TOPOLOGY_LOCKED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-emerald-400" />
                Anyonic Surface-Code Non-Abelian Braid Quantum Memory Substrate
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Fault-tolerant Fibonacci non-Abelian anyon braided memory array with surface code distance d=31. Qubits are encoded non-locally in worldline braid knots immune to thermal perturbation and environmental noise.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="braid-topological-qubits-btn"
                onClick={() => handleBraidTopologicalQubits()}
                disabled={braidingQubits}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <Zap className="w-4 h-4" />
                {braidingQubits ? "Braiding Qubits..." : "Braid Topological Qubits"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {braidReceipt && (
            <div data-testid="topological-memory-receipt" className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-between text-xs font-mono text-emerald-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                <span>
                  Anyons Braided: {braidReceipt.operation_id} — {braidReceipt.bank_id} ({braidReceipt.qubits_braided.toLocaleString()} Qubits braided @ {braidReceipt.fidelity_achieved_pct}% Fidelity, Seq: {braidReceipt.braid_sequence})
                </span>
              </div>
              <span className="text-slate-400">{braidReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Logical Qubits</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {tqmTelemetry?.logical_qubit_capacity != null ? (tqmTelemetry.logical_qubit_capacity / 1e6).toFixed(1) : "10.0"}M
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Protected State Space</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Code Distance</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">
                d = {tqmTelemetry?.surface_code_distance ?? 31}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Surface Code Threshold</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Braid Error Rate</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">
                {tqmTelemetry?.non_abelian_braid_error_rate != null ? tqmTelemetry.non_abelian_braid_error_rate.toExponential(1) : "1.2e-12"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Infinitesimal Defect Gate</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Coherence Half-Life</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {tqmTelemetry?.coherence_half_life_hours != null ? (tqmTelemetry.coherence_half_life_hours / 1e3).toFixed(1) : "48.0"}k hrs
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Persistent Topological Memory</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-emerald-400" />
              Anyonic Surface-Code Non-Abelian Memory Banks
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Bank ID</th>
                    <th className="pb-3 px-3">Bank Name</th>
                    <th className="pb-3 px-3">Logical Qubits</th>
                    <th className="pb-3 px-3">Braided Anyon Pairs</th>
                    <th className="pb-3 px-3">Thermal Quench (K)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {tqmBanks.map((b) => (
                    <tr key={b.bank_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{b.bank_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{b.bank_name}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{(b.logical_qubits / 1e6).toFixed(2)}M</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{(b.anyon_pairs_braided / 1e6).toFixed(2)}M</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(b.thermal_quench_kelvin * 1e6).toFixed(1)} μK</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                          {b.status}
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

      {/* TAB 120: QED Strong-Field Vacuum Polarization & Birefringence Stealth Cloak */}
      {activeTab === "vacuum_birefringence_stealth_cloak" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-purple-950/40 via-slate-900/60 to-slate-950/80 border border-purple-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                  Directive 120 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-purple-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-purple-400 animate-pulse" />
                  VACUUM_POLARIZATION_LOCKED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-purple-400" />
                QED Strong-Field Vacuum Polarization &amp; Birefringence Stealth Cloak
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Heisenberg-Euler non-linear quantum electrodynamics polarization cloaking array. Induces strong-field magnetic warping (Schwinger threshold Bcrit = 4.41e9 T) to alter the vacuum refractive index and absorb all electromagnetic radar signatures.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="modulate-polarization-btn"
                onClick={() => handleModulateVacuumPolarization()}
                disabled={modulatingCloak}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-500 hover:to-indigo-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <ShieldCheck className="w-4 h-4" />
                {modulatingCloak ? "Modulating..." : "Modulate Vacuum Cloak"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {cloakReceipt && (
            <div data-testid="vacuum-cloak-receipt" className="p-4 rounded-xl bg-purple-500/10 border border-purple-500/30 flex items-center justify-between text-xs font-mono text-purple-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-purple-400" />
                <span>
                  Vacuum Polarization Modulated: {cloakReceipt.event_id} — {cloakReceipt.node_id} (Field: {cloakReceipt.target_field_tesla.toExponential(2)} T, Δn: {cloakReceipt.delta_n_achieved.toExponential(2)}, Attenuation: {cloakReceipt.attenuation_achieved_db} dB)
                </span>
              </div>
              <span className="text-slate-400">{cloakReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Schwinger Critical B</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">
                {cloakPosture?.critical_schwinger_field_tesla != null ? cloakPosture.critical_schwinger_field_tesla.toExponential(2) : "4.41e9"} T
              </p>
              <span className="text-[10px] text-slate-500 font-mono">QED Non-Linear Limit</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Birefringence Δn</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {cloakPosture?.vacuum_birefringence_delta_n != null ? cloakPosture.vacuum_birefringence_delta_n.toExponential(2) : "3.65e-10"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Refractive Index Warp</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">RCS Attenuation</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {cloakPosture?.radar_cross_section_attenuation_db ?? -98.5} dB
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Radar Suppression</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Gamma Absorption</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {cloakPosture?.gamma_absorption_polarization_pct ?? 99.9998}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">High-Energy Cloaking</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-purple-400" />
              QED Strong-Field Vacuum Polarization Cloak Nodes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Node Name</th>
                    <th className="pb-3 px-3">Magnetic Field (T)</th>
                    <th className="pb-3 px-3">Optical Depth Warping</th>
                    <th className="pb-3 px-3">Attenuation (dB)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {cloakNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{n.node_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{n.magnetic_field_tesla.toExponential(2)} T</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{n.optical_depth_warping.toExponential(1)}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{n.attenuation_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/20">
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

      {/* TAB 121: Relic Big Bang Cosmic Neutrino Background (CNB) Relativistic Velocity Arbitrage DEX */}
      {activeTab === "cosmic_neutrino_background_liquidity_dex" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/60 to-slate-950/80 border border-rose-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 121 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  RELIC_LIQUIDITY_CLEARED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-rose-400" />
                Relic Big Bang Cosmic Neutrino Background (CNB) Relativistic Velocity Arbitrage DEX
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Decentralized liquidity exchange capitalizing on the primordial relic neutrino background (T = 1.95 K, n = 336 cm⁻³). Arbitrages relativistic velocity dispersion variations across cosmic web filaments into yield facilities.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="settle-cnb-arbitrage-btn"
                onClick={() => handleSettleCnbArbitrage()}
                disabled={settlingArbitrage}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-pink-700 hover:from-rose-500 hover:to-pink-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <ArrowRightLeft className="w-4 h-4" />
                {settlingArbitrage ? "Settling Arbitrage..." : "Settle CNB Arbitrage"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {cnbReceipt && (
            <div data-testid="cosmic-neutrino-receipt" className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-center justify-between text-xs font-mono text-rose-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-rose-400" />
                <span>
                  Neutrino Arbitrage Settled: {cnbReceipt.tx_id} — {cnbReceipt.pool_id} (+${cnbReceipt.arbitrage_volume_quadrillion_usd}Q USD @ {cnbReceipt.cleared_apy}% APY, Resulting DEX TVL: ${cnbReceipt.resulting_dex_liquidity_quadrillion_usd}Q)
                </span>
              </div>
              <span className="text-slate-400">{cnbReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">CNB Temperature</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">
                {cnbSummary?.relic_neutrino_temp_kelvin ?? 1.95} K
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Primordial Relic Sea</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Neutrino Density</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">
                {cnbSummary?.neutrino_number_density_per_cm3 ?? 336.0} cm⁻³
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Cosmic Number Density</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Total DEX Liquidity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                ${cnbSummary?.total_dex_liquidity_quadrillion_usd ?? 425.0}Q USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Relic Underwriting TVL</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Swap Fee APY</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {cnbSummary?.dex_swap_fee_apy ?? 15.2}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Arbitrage Yield</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-rose-400" />
              Relic Cosmic Neutrino Background Arbitrage &amp; Velocity Dispersion Pools
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Pool ID</th>
                    <th className="pb-3 px-3">Pool Name</th>
                    <th className="pb-3 px-3">TVL ($Q)</th>
                    <th className="pb-3 px-3">Flavor Ratio (e:μ:τ)</th>
                    <th className="pb-3 px-3">Swap APY</th>
                    <th className="pb-3 px-3">Daily Vol ($Q)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {cnbPools.map((p) => (
                    <tr key={p.pool_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{p.pool_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{p.pool_name}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${p.tvl_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{p.flavor_ratio_nu_e_mu_tau}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{p.swap_fee_apy}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">${p.cleared_daily_volume_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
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
      )}"""

if tab118_end_anchor not in content:
    print("ERROR: tab118_end_anchor not found")
    sys.exit(1)
content = content.replace(tab118_end_anchor, new_panels, 1)

studio_path.write_text(content, encoding="utf-8")
print("SUCCESS: Updated GlobalScaleSyndicateStudio.tsx for Phase XLI!")
