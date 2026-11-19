import sys
from pathlib import Path

studio_path = Path("sage-web/src/components/GlobalScaleSyndicateStudio.tsx")
content = studio_path.read_text(encoding="utf-8")

# 1. Interfaces
old_ifaces = """// Directive 115: Galactic Dark Matter Halo Gravitational Potential Securitization DAO
interface DarkMatterHaloDAOSummary {
  dao_id: string;
  total_underwritten_halo_mass_m_sun: number;
  virial_velocity_dispersion_km_s: number;
  total_securitized_capital_quadrillion_usd: number;
  gravitational_repo_yield_apy: number;
  active_halo_tranches: number;
  last_issuance_timestamp: string;
}

interface DarkMatterHaloTranche {
  tranche_id: string;
  tranche_name: string;
  securitized_quadrillion_usd: number;
  density_profile_rho0_msun_kpc3: number;
  yield_apy: number;
  jurisdiction: string;
  status: string;
}

interface DarkMatterHaloAuctionReceipt {
  auction_id: string;
  tranche_id: string;
  allocated_capital_quadrillion_usd: number;
  cleared_yield_apy: number;
  resulting_securitized_total_quadrillion_usd: number;
  status: string;
  timestamp: string;
}"""

new_ifaces = old_ifaces + """

// Directive 116: Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric
interface QuantumFoamFabricTelemetry {
  fabric_id: string;
  planck_length_meters: number;
  quantum_foam_density_g_cm3: number;
  foam_topological_genus_rate_hz: number;
  entanglement_bandwidth_qbits_sec: number;
  throat_diameter_planck_units: number;
  active_micro_wormhole_nodes: number;
  last_coherence_sync: string;
}

interface QuantumFoamWormholeNode {
  node_id: string;
  node_name: string;
  topological_genus: number;
  throat_stability_pct: number;
  flux_throughput_yotta_qbits: number;
  status: string;
}

interface QuantumFoamStabilizeReceipt {
  event_id: string;
  node_id: string;
  target_flux_yotta_qbits: number;
  flux_stabilization_planck: number;
  throat_stability_pct: number;
  status: string;
  timestamp: string;
}

// Directive 117: Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield
interface TachyonAntiEntropyStatus {
  shield_id: string;
  pt_symmetry_breaking_threshold_gev: number;
  negative_entropy_rate_j_k_sec: number;
  tachyon_condensate_density_gev_m3: number;
  decoherence_damping_factor_pct: number;
  active_shield_sectors: number;
  last_quench_timestamp: string;
}

interface TachyonShieldSector {
  sector_id: string;
  sector_name: string;
  condensate_pressure_gpa: number;
  entropy_suppression_pct: number;
  non_unitary_quench_rate_mhz: number;
  status: string;
}

interface TachyonEntropyQuenchReceipt {
  event_id: string;
  sector_id: string;
  quench_mode: string;
  delta_entropy_j_k: number;
  decoherence_quenched_pct: number;
  status: string;
  timestamp: string;
}

// Directive 118: Hubble Expansion Constant Accelerated Metric Clearinghouse & Deceleration DAO
interface UniversalExpansionSummary {
  clearinghouse_id: string;
  hubble_constant_km_s_mpc: number;
  dark_energy_equation_of_state_w: number;
  cosmological_constant_lambda_m2: number;
  total_securitized_expansion_capital_quadrillion_usd: number;
  expansion_repo_yield_apy: number;
  active_derivative_tranches: number;
  last_settlement_timestamp: string;
}

interface UniversalExpansionTranche {
  tranche_id: string;
  tranche_name: string;
  securitized_quadrillion_usd: number;
  horizon_volume_gpc3: number;
  yield_apy: number;
  jurisdiction: string;
  status: string;
}

interface UniversalExpansionAuctionReceipt {
  auction_id: string;
  tranche_id: string;
  allocated_capital_quadrillion_usd: number;
  cleared_yield_apy: number;
  resulting_securitized_total_quadrillion_usd: number;
  status: string;
  timestamp: string;
}"""

if old_ifaces not in content:
    print("ERROR: old_ifaces not found")
    sys.exit(1)
content = content.replace(old_ifaces, new_ifaces, 1)

# 2. activeTab union
old_union = """    | "cosmic_string_gravitational_lens_grid"
    | "closed_timelike_curve_firewall"
    | "dark_matter_halo_securitization_dao"
  >("cti");"""

new_union = """    | "cosmic_string_gravitational_lens_grid"
    | "closed_timelike_curve_firewall"
    | "dark_matter_halo_securitization_dao"
    | "quantum_foam_wormhole_fabric"
    | "tachyon_condensate_anti_entropy_shield"
    | "universal_expansion_rate_perpetual_clearinghouse"
  >("cti");"""

if old_union not in content:
    print("ERROR: old_union not found")
    sys.exit(1)
content = content.replace(old_union, new_union, 1)

# 3. State variables
old_states = """  // Tab 115: Dark Matter Halo DAO States
  const [dmhSummary, setDmhSummary] = useState<DarkMatterHaloDAOSummary | null>(null);
  const [dmhTranches, setDmhTranches] = useState<DarkMatterHaloTranche[]>([]);
  const [auctioningDmhNotes, setAuctioningDmhNotes] = useState<boolean>(false);
  const [dmhReceipt, setDmhReceipt] = useState<DarkMatterHaloAuctionReceipt | null>(null);"""

new_states = old_states + """

  // Tab 116: Quantum Foam Fabric States
  const [foamTelemetry, setFoamTelemetry] = useState<QuantumFoamFabricTelemetry | null>(null);
  const [foamNodes, setFoamNodes] = useState<QuantumFoamWormholeNode[]>([]);
  const [stabilizingThroat, setStabilizingThroat] = useState<boolean>(false);
  const [throatReceipt, setThroatReceipt] = useState<QuantumFoamStabilizeReceipt | null>(null);

  // Tab 117: Tachyon Anti-Entropy Shield States
  const [tachyonStatus, setTachyonStatus] = useState<TachyonAntiEntropyStatus | null>(null);
  const [tachyonSectors, setTachyonSectors] = useState<TachyonShieldSector[]>([]);
  const [quenchingDecoherence, setQuenchingDecoherence] = useState<boolean>(false);
  const [tachyonReceipt, setTachyonReceipt] = useState<TachyonEntropyQuenchReceipt | null>(null);

  // Tab 118: Universal Expansion Clearinghouse States
  const [expansionSummary, setExpansionSummary] = useState<UniversalExpansionSummary | null>(null);
  const [expansionTranches, setExpansionTranches] = useState<UniversalExpansionTranche[]>([]);
  const [auctioningExpansion, setAuctioningExpansion] = useState<boolean>(false);
  const [expansionReceipt, setExpansionReceipt] = useState<UniversalExpansionAuctionReceipt | null>(null);"""

if old_states not in content:
    print("ERROR: old_states not found")
    sys.exit(1)
content = content.replace(old_states, new_states, 1)

# 4. Destructuring in fetchCbdcLiquidity
old_destruct = """        cslTelRes, cslNodRes,
        ctcStatRes, ctcHorRes,
        dmhSumRes, dmhTrnRes,
      ] = await Promise.all(["""

new_destruct = """        cslTelRes, cslNodRes,
        ctcStatRes, ctcHorRes,
        dmhSumRes, dmhTrnRes,
        qffTelRes, qffNodRes,
        taeStatRes, taeSecRes,
        uecSumRes, uecTrnRes,
      ] = await Promise.all(["""

if old_destruct not in content:
    print("ERROR: old_destruct not found")
    sys.exit(1)
content = content.replace(old_destruct, new_destruct, 1)

# 5. Fetch calls in fetchCbdcLiquidity
old_fetches = """        fetch("/api/finance/dark-matter-halo-dao/summary"),
        fetch("/api/finance/dark-matter-halo-dao/tranches"),
      ]);"""

new_fetches = """        fetch("/api/finance/dark-matter-halo-dao/summary"),
        fetch("/api/finance/dark-matter-halo-dao/tranches"),
        fetch("/api/infrastructure/quantum-foam-fabric/telemetry"),
        fetch("/api/infrastructure/quantum-foam-fabric/nodes"),
        fetch("/api/security/tachyon-anti-entropy-shield/status"),
        fetch("/api/security/tachyon-anti-entropy-shield/sectors"),
        fetch("/api/finance/universal-expansion-clearinghouse/summary"),
        fetch("/api/finance/universal-expansion-clearinghouse/tranches"),
      ]);"""

if old_fetches not in content:
    print("ERROR: old_fetches not found")
    sys.exit(1)
content = content.replace(old_fetches, new_fetches, 1)

# 6. Response processing
old_processing = """      if (dmhTrnRes && dmhTrnRes.ok) {
        const data: DarkMatterHaloTranche[] = await dmhTrnRes.json();
        setDmhTranches(data);
      }"""

new_processing = old_processing + """
      if (qffTelRes && qffTelRes.ok) {
        const data: QuantumFoamFabricTelemetry = await qffTelRes.json();
        setFoamTelemetry(data);
      }
      if (qffNodRes && qffNodRes.ok) {
        const data: QuantumFoamWormholeNode[] = await qffNodRes.json();
        setFoamNodes(data);
      }
      if (taeStatRes && taeStatRes.ok) {
        const data: TachyonAntiEntropyStatus = await taeStatRes.json();
        setTachyonStatus(data);
      }
      if (taeSecRes && taeSecRes.ok) {
        const data: TachyonShieldSector[] = await taeSecRes.json();
        setTachyonSectors(data);
      }
      if (uecSumRes && uecSumRes.ok) {
        const data: UniversalExpansionSummary = await uecSumRes.json();
        setExpansionSummary(data);
      }
      if (uecTrnRes && uecTrnRes.ok) {
        const data: UniversalExpansionTranche[] = await uecTrnRes.json();
        setExpansionTranches(data);
      }"""

if old_processing not in content:
    print("ERROR: old_processing not found")
    sys.exit(1)
content = content.replace(old_processing, new_processing, 1)

# 7. Action handlers
old_handlers = """  // Action: Auction Dark Matter Halo Notes
  const handleAuctionDmhNotes = async (trancheId: string = "DMH-CORE-NFW-01", capitalQuadrillion: number = 5.0) => {
    setAuctioningDmhNotes(true);
    try {
      const res = await fetch("/api/finance/dark-matter-halo-dao/auction", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: DarkMatterHaloAuctionReceipt = await res.json();
        setDmhReceipt(data);
      }
    } catch (err) {
      console.error("Dark matter halo auction failed", err);
    } finally {
      setAuctioningDmhNotes(false);
    }
  };"""

new_handlers = old_handlers + """

  // Action: Stabilize Quantum Foam Wormhole Throat
  const handleStabilizeFoamThroat = async (nodeId: string = "QFWF-NODE-ALPHA", flux: number = 650.0, planck: number = 1.45) => {
    setStabilizingThroat(true);
    try {
      const res = await fetch("/api/infrastructure/quantum-foam-fabric/stabilize-throat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_flux_yotta_qbits: flux, flux_stabilization_planck: planck }),
      });
      if (res.ok) {
        const data: QuantumFoamStabilizeReceipt = await res.json();
        setThroatReceipt(data);
      }
    } catch (err) {
      console.error("Quantum foam throat stabilization failed", err);
    } finally {
      setStabilizingThroat(false);
    }
  };

  // Action: Quench Tachyon Anti-Entropy Decoherence
  const handleQuenchAntiEntropy = async (sectorId: string = "TAES-SECTOR-PRIME", mode: string = "NON_HERMITIAN_PT_SYMMETRIC", delta: number = -2.5e24) => {
    setQuenchingDecoherence(true);
    try {
      const res = await fetch("/api/security/tachyon-anti-entropy-shield/quench", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, quench_mode: mode, delta_entropy_j_k: delta }),
      });
      if (res.ok) {
        const data: TachyonEntropyQuenchReceipt = await res.json();
        setTachyonReceipt(data);
      }
    } catch (err) {
      console.error("Tachyon anti-entropy quench failed", err);
    } finally {
      setQuenchingDecoherence(false);
    }
  };

  // Action: Auction Universal Expansion Derivatives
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

if old_handlers not in content:
    print("ERROR: old_handlers not found")
    sys.exit(1)
content = content.replace(old_handlers, new_handlers, 1)

# 8. Tab Navigation Buttons
old_tabs = """        <button
          type="button"
          data-testid="dark-matter-halo-tab"
          onClick={() => setActiveTab("dark_matter_halo_securitization_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dark_matter_halo_securitization_dao"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4 text-violet-400" />
          Galactic Dark Matter Halo Gravitational Potential Securitization DAO
        </button>"""

new_tabs = old_tabs + """

        <button
          type="button"
          data-testid="quantum-foam-tab"
          onClick={() => setActiveTab("quantum_foam_wormhole_fabric")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_foam_wormhole_fabric"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-teal-400" />
          Quantum Foam Spacetime Wormhole Fabric
        </button>

        <button
          type="button"
          data-testid="tachyon-shield-tab"
          onClick={() => setActiveTab("tachyon_condensate_anti_entropy_shield")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyon_condensate_anti_entropy_shield"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-amber-400" />
          Tachyon Condensate Anti-Entropy PT Shield
        </button>

        <button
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

if old_tabs not in content:
    print("ERROR: old_tabs not found")
    sys.exit(1)
content = content.replace(old_tabs, new_tabs, 1)

# 9. Tab Panels
tab115_end_anchor = """                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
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

new_panels = tab115_end_anchor + """

      {/* TAB 116: Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric */}
      {activeTab === "quantum_foam_wormhole_fabric" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 116 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  TOPOLOGY_COHERENT
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-teal-400" />
                Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Wheeler Quantum Foam micro-wormhole entanglement mesh router at Planck scale (1.616e-35 m). Dynamically stabilizes spacetime genus topology and routes super-luminal quantum entanglement flux.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="stabilize-foam-throat-btn"
                onClick={() => handleStabilizeFoamThroat()}
                disabled={stabilizingThroat}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-emerald-700 hover:from-teal-500 hover:to-emerald-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <Zap className="w-4 h-4" />
                {stabilizingThroat ? "Stabilizing Throat..." : "Stabilize Wormhole Throat"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {throatReceipt && (
            <div data-testid="quantum-foam-receipt" className="p-4 rounded-xl bg-teal-500/10 border border-teal-500/30 flex items-center justify-between text-xs font-mono text-teal-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-teal-400" />
                <span>
                  Throat Stabilized: {throatReceipt.event_id} — {throatReceipt.node_id} ({throatReceipt.target_flux_yotta_qbits} YottaQbits/s @ {throatReceipt.flux_stabilization_planck} lp, Stability: {throatReceipt.throat_stability_pct}%)
                </span>
              </div>
              <span className="text-slate-400">{throatReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Foam Density</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">
                {foamTelemetry?.quantum_foam_density_g_cm3 != null ? foamTelemetry.quantum_foam_density_g_cm3.toExponential(1) : "1.0e94"} g/cm³
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Wheeler Metric Mass</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Throat Diameter</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {foamTelemetry?.throat_diameter_planck_units ?? 1.42} ℓ_P
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Planck Scale Aperture</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Entanglement Flux</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">
                {foamTelemetry?.entanglement_bandwidth_qbits_sec != null ? foamTelemetry.entanglement_bandwidth_qbits_sec.toExponential(2) : "1.25e45"} qb/s
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Quantum Bandwidth</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Genus Rate</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {foamTelemetry?.foam_topological_genus_rate_hz != null ? foamTelemetry.foam_topological_genus_rate_hz.toExponential(2) : "4.85e43"} Hz
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Topology Inversion Rate</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Network className="w-4 h-4 text-teal-400" />
              Sub-Planckian Quantum Foam Micro-Wormhole Nodes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Node Name</th>
                    <th className="pb-3 px-3">Topological Genus</th>
                    <th className="pb-3 px-3">Throat Stability</th>
                    <th className="pb-3 px-3">Throughput (YQbits/s)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {foamNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{n.node_name}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{n.topological_genus}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{n.throat_stability_pct}%</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{n.flux_throughput_yotta_qbits} YQ</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/20">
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

      {/* TAB 117: Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield */}
      {activeTab === "tachyon_condensate_anti_entropy_shield" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 117 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  PT_SYMMETRIC_UNBROKEN
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Zap className="w-5 h-5 text-amber-400" />
                Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Non-Hermitian Parity-Time (PT) symmetric tachyon condensate field generator. Produces negative entropy (dS/dt &lt; 0) to reverse thermodynamic degradation and protect quantum computing substrates from environmental decoherence.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="quench-anti-entropy-btn"
                onClick={() => handleQuenchAntiEntropy()}
                disabled={quenchingDecoherence}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <ShieldAlert className="w-4 h-4" />
                {quenchingDecoherence ? "Quenching..." : "Quench Decoherence"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {tachyonReceipt && (
            <div data-testid="tachyon-shield-receipt" className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-center justify-between text-xs font-mono text-amber-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-amber-400" />
                <span>
                  Decoherence Quenched: {tachyonReceipt.event_id} — {tachyonReceipt.sector_id} (ΔS: {tachyonReceipt.delta_entropy_j_k.toExponential(1)} J/K @ {tachyonReceipt.decoherence_quenched_pct}% Suppression)
                </span>
              </div>
              <span className="text-slate-400">{tachyonReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">PT Threshold</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {tachyonStatus?.pt_symmetry_breaking_threshold_gev != null ? tachyonStatus.pt_symmetry_breaking_threshold_gev.toExponential(2) : "9.42e18"} GeV
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Non-Hermitian Symmetry</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Entropy Rate</span>
              <p className="text-lg font-bold text-red-400 mt-1 font-mono">
                {tachyonStatus?.negative_entropy_rate_j_k_sec != null ? tachyonStatus.negative_entropy_rate_j_k_sec.toExponential(2) : "-6.85e26"} J/K·s
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Negative Entropy Production</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Condensate Density</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">
                {tachyonStatus?.tachyon_condensate_density_gev_m3 != null ? tachyonStatus.tachyon_condensate_density_gev_m3.toExponential(2) : "4.15e22"} GeV/m³
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Tachyon Field Density</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Decoherence Damping</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {tachyonStatus?.decoherence_damping_factor_pct ?? 99.9994}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Active Suppression</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Zap className="w-4 h-4 text-amber-400" />
              Non-Hermitian PT-Symmetric Anti-Entropy Shield Sectors
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Sector ID</th>
                    <th className="pb-3 px-3">Sector Name</th>
                    <th className="pb-3 px-3">Condensate Pressure</th>
                    <th className="pb-3 px-3">Suppression Pct</th>
                    <th className="pb-3 px-3">Quench Rate (MHz)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {tachyonSectors.map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{s.sector_name}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{s.condensate_pressure_gpa.toExponential(1)} GPa</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{s.entropy_suppression_pct}%</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{s.non_unitary_quench_rate_mhz} MHz</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/20">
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

      {/* TAB 118: Hubble Expansion Constant Accelerated Metric Clearinghouse & Deceleration DAO */}
      {activeTab === "universal_expansion_rate_perpetual_clearinghouse" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/60 to-slate-950/80 border border-indigo-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 118 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  ACCELERATION_COLLATERALIZED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Globe className="w-5 h-5 text-indigo-400" />
                Hubble Expansion Constant Accelerated Metric Clearinghouse &amp; Deceleration DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Cosmological dark energy constant debt clearinghouse. Securitizes cosmic scale factor metric acceleration a(t) and Hubble expansion liquidity (H0 = 67.4 km/s/Mpc) into zero-coupon perpetual facilities.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="auction-expansion-derivatives-btn"
                onClick={() => handleAuctionExpansionDerivatives()}
                disabled={auctioningExpansion}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-600 to-purple-700 hover:from-indigo-500 hover:to-purple-600 text-white shadow-lg shadow-indigo-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <Coins className="w-4 h-4" />
                {auctioningExpansion ? "Auctioning..." : "Auction Expansion Derivatives"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {expansionReceipt && (
            <div data-testid="universal-expansion-receipt" className="p-4 rounded-xl bg-indigo-500/10 border border-indigo-500/30 flex items-center justify-between text-xs font-mono text-indigo-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-indigo-400" />
                <span>
                  Expansion Derivatives Settled: {expansionReceipt.auction_id} — {expansionReceipt.tranche_id} (+${expansionReceipt.allocated_capital_quadrillion_usd}Q USD @ {expansionReceipt.cleared_yield_apy}% APY, Total Securitized: ${expansionReceipt.resulting_securitized_total_quadrillion_usd}Q)
                </span>
              </div>
              <span className="text-slate-400">{expansionReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Hubble Constant</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">
                {expansionSummary?.hubble_constant_km_s_mpc ?? 67.4} km/s/Mpc
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Expansion Metric H₀</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Dark Energy EoS</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                w = {expansionSummary?.dark_energy_equation_of_state_w ?? -1.02}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Cosmological Quintessence</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Securitized Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                ${expansionSummary?.total_securitized_expansion_capital_quadrillion_usd ?? 340.0}Q USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Horizon Liquidity Clearing</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Repo Yield APY</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {expansionSummary?.expansion_repo_yield_apy ?? 13.85}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Metric Acceleration Swap</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Globe className="w-4 h-4 text-indigo-400" />
              Cosmological Constant Expansion Debt Tranches &amp; Facilities
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Tranche ID</th>
                    <th className="pb-3 px-3">Tranche Name</th>
                    <th className="pb-3 px-3">Securitized Capital</th>
                    <th className="pb-3 px-3">Horizon Volume</th>
                    <th className="pb-3 px-3">Yield APY</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {expansionTranches.map((t) => (
                    <tr key={t.tranche_id} className="hover:bg-slate-800/30 transition">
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

if tab115_end_anchor not in content:
    print("ERROR: tab115_end_anchor not found")
    sys.exit(1)
content = content.replace(tab115_end_anchor, new_panels, 1)

studio_path.write_text(content, encoding="utf-8")
print("SUCCESS: Updated GlobalScaleSyndicateStudio.tsx for Phase XL!")
