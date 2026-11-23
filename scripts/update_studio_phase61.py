import re

file_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add interfaces before export default function GlobalScaleSyndicateStudio
interfaces = '''
// Phase LXVII / Directives 179-181: Derived Morita Bus, APS Boundary Sentinel, Drinfeld Center DAO
export interface DerivedMoritaTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  shifted_symplectic_degree: number;
  morita_equivalence_fidelity: number;
  artin_stack_cohomology_depth: number;
  active_derived_channels: number;
  timestamp: string;
}

export interface DerivedMoritaChannel {
  channel_id: string;
  shifted_form: string;
  ainfinity_algebra: string;
  wall_crossing_factor: number;
  throughput_pbps: number;
  status: string;
}

export interface DerivedMoritaModulationReceipt {
  modulation_id: string;
  channel_id: string;
  morita_bias_rad: number;
  morita_fidelity: number;
  status: string;
  timestamp: string;
}

export interface ApsBoundaryPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  eta_invariant_rejection_db: number;
  spectral_boundary_stability: number;
  heat_kernel_dimension: number;
  active_boundary_sectors: number;
  timestamp: string;
}

export interface ApsBoundarySector {
  sector_id: string;
  boundary_condition: string;
  eta_invariant_val: number;
  spectral_flow: number;
  rejection_db: number;
  status: string;
}

export interface ApsBoundaryClampReceipt {
  clamp_id: string;
  sector_id: string;
  spectral_cutoff_rad: number;
  effective_rejection_db: number;
  boundary_stability: number;
  status: string;
  timestamp: string;
}

export interface DrinfeldCenterSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_drinfeld_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  s_matrix_unitarity_percent: number;
  active_drinfeld_vaults: number;
  timestamp: string;
}

export interface DrinfeldCenterVault {
  vault_id: string;
  category_type: string;
  staked_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  quantum_dimension_phase: string;
  status: string;
}

export interface DrinfeldCenterStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_drinfeld_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}
'''

target_interfaces = 'export default function GlobalScaleSyndicateStudio() {'
assert target_interfaces in content, "target_interfaces not found"
content = content.replace(target_interfaces, interfaces + "\n" + target_interfaces, 1)

# 2. Add activeTab union types
target_union = '| "langlands_geometric_automorphic_dao"'
replacement_union = '''| "langlands_geometric_automorphic_dao"
    | "derived_morita_symplectic_bus"
    | "aps_eta_boundary_sentinel"
    | "drinfeld_center_category_dao"'''
assert target_union in content, "target_union not found"
content = content.replace(target_union, replacement_union, 1)

# 3. Add states
states = '''  // Directives 179-181: Derived Morita Bus, APS Boundary Sentinel, Drinfeld Center DAO
  const [moritaTelemetry] = useState<DerivedMoritaTelemetry | null>(null);
  const [moritaChannels] = useState<DerivedMoritaChannel[]>([]);
  const [modulatingMorita, setModulatingMorita] = useState<boolean>(false);
  const [moritaReceipt, setMoritaReceipt] = useState<DerivedMoritaModulationReceipt | null>(null);

  const [apsBoundaryPosture] = useState<ApsBoundaryPosture | null>(null);
  const [apsBoundarySectors] = useState<ApsBoundarySector[]>([]);
  const [clampingApsBoundary, setClampingApsBoundary] = useState<boolean>(false);
  const [apsBoundaryReceipt, setApsBoundaryReceipt] = useState<ApsBoundaryClampReceipt | null>(null);

  const [drinfeldSummary] = useState<DrinfeldCenterSummary | null>(null);
  const [drinfeldVaults] = useState<DrinfeldCenterVault[]>([]);
  const [stakingDrinfeld, setStakingDrinfeld] = useState<boolean>(false);
  const [drinfeldReceipt, setDrinfeldReceipt] = useState<DrinfeldCenterStakeReceipt | null>(null);'''

target_states = '// Global Loading State\n  const [loading, setLoading] = useState<boolean>(true);'
assert target_states in content, "target_states not found"
content = content.replace(target_states, states + "\n\n  " + target_states, 1)

# 4. Add handlers
handlers = '''  // Action: Modulate Derived Morita Channel (Tab 179)
  const handleModulateMorita = async (channelId: string = "DERIVED-MORITA-ALPHA", bias: number = 1.618) => {
    setModulatingMorita(true);
    try {
      const res = await fetch("/api/infrastructure/derived-morita-bus/modulate-morita", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, morita_bias_rad: bias }),
      });
      if (res.ok) {
        const data: DerivedMoritaModulationReceipt = await res.json();
        setMoritaReceipt(data);
      }
    } catch (err) {
      console.error("Derived Morita channel modulation failed", err);
    } finally {
      setModulatingMorita(false);
    }
  };

  // Action: Clamp APS Boundary Sentinel (Tab 180)
  const handleClampApsBoundary = async (sectorId: string = "APS-BOUNDARY-ALPHA", cutoff: number = 0.31415) => {
    setClampingApsBoundary(true);
    try {
      const res = await fetch("/api/security/aps-boundary-sentinel/clamp-boundary", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, spectral_cutoff_rad: cutoff }),
      });
      if (res.ok) {
        const data: ApsBoundaryClampReceipt = await res.json();
        setApsBoundaryReceipt(data);
      }
    } catch (err) {
      console.error("APS boundary clamp failed", err);
    } finally {
      setClampingApsBoundary(false);
    }
  };

  // Action: Stake Drinfeld Center Capital (Tab 181)
  const handleStakeDrinfeld = async (vaultId: string = "DRINFELD-CENTER-ALPHA", volume: number = 50.0) => {
    setStakingDrinfeld(true);
    try {
      const res = await fetch("/api/finance/drinfeld-center-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_amount_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: DrinfeldCenterStakeReceipt = await res.json();
        setDrinfeldReceipt(data);
      }
    } catch (err) {
      console.error("Drinfeld Center capital stake failed", err);
    } finally {
      setStakingDrinfeld(false);
    }
  };'''

target_handlers = 'const filteredLeaks = leaks.filter((leak) => {'
assert target_handlers in content, "target_handlers not found"
content = content.replace(target_handlers, handlers + "\n\n  " + target_handlers, 1)

# 5. Add tab buttons
tab_buttons = '''        <button
          type="button"
          data-testid="derived-morita-tab"
          onClick={() => setActiveTab("derived_morita_symplectic_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "derived_morita_symplectic_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Derived Morita Bus
        </button>

        <button
          type="button"
          data-testid="aps-boundary-tab"
          onClick={() => setActiveTab("aps_eta_boundary_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "aps_eta_boundary_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          APS Boundary Sentinel
        </button>

        <button
          type="button"
          data-testid="drinfeld-center-tab"
          onClick={() => setActiveTab("drinfeld_center_category_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "drinfeld_center_category_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Drinfeld Center DAO
        </button>'''

target_button_container = '      </div>\n\n      {/* TAB 1: Global CTI & Dark Web Panopticon */}'
assert target_button_container in content, "target_button_container not found"
content = content.replace(target_button_container, tab_buttons + "\n      </div>\n\n      {/* TAB 1: Global CTI & Dark Web Panopticon */}", 1)

# 6. Add tab panels at the end of the tabs
tab_panels = '''      {/* TAB 179: Derived Morita Symplectic A-Infinity Interconnect Bus */}
      {activeTab === "derived_morita_symplectic_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/40 to-blue-950/30 border border-cyan-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  CTO INFRASTRUCTURE DIRECTIVE 179
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {moritaTelemetry?.bus_id ?? "DERIVED-MORITA-BUS-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Derived Morita Symplectic A-Infinity Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Shifted symplectic structure (degree -1), A-infinity endomorphisms over perfect complexes, and Kontsevich-Soibelman wall-crossing invariants.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="modulate-morita-btn"
                onClick={() => handleModulateMorita("DERIVED-MORITA-ALPHA", 1.618)}
                disabled={modulatingMorita}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-cyan-600 hover:bg-cyan-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <Zap className="w-4 h-4 text-cyan-200" />
                {modulatingMorita ? "Modulating..." : "Modulate Morita A-Infinity"}
              </button>
            </div>
          </div>

          {moritaReceipt && (
            <div data-testid="derived-morita-receipt" className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <div>
                  <span className="text-xs font-mono text-cyan-300 font-bold">
                    Derived Morita Modulated: {moritaReceipt.modulation_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Channel: {moritaReceipt.channel_id} | Bias: {moritaReceipt.morita_bias_rad} rad | Fidelity: {moritaReceipt.morita_fidelity}
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                {moritaReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Optical Bus Throughput</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {moritaTelemetry?.optical_bus_throughput_pbps ?? 7100.0} Pbps
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Shifted Symplectic Degree</span>
              <p className="text-xl font-bold text-white font-mono">
                {moritaTelemetry?.shifted_symplectic_degree ?? -1}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Morita Fidelity</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">
                {moritaTelemetry?.morita_equivalence_fidelity ?? 0.99999999}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Derived Channels</span>
              <p className="text-xl font-bold text-white font-mono">
                {moritaChannels.length > 0 ? moritaChannels.length : (moritaTelemetry?.active_derived_channels ?? 4)} Channels
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              Derived Morita Symplectic Waveguide Channels
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(moritaChannels.length > 0 ? moritaChannels : [
                { channel_id: "DERIVED-MORITA-ALPHA", shifted_form: "OMEGA-SHIFTED-MINUS-ONE", ainfinity_algebra: "A-INF-END-PERFECT-COMPLEX", wall_crossing_factor: 1.618, throughput_pbps: 1775.0, status: "DERIVED_MORITA_STABILIZED" },
                { channel_id: "SHIFTED-SYMPLECTIC-BETA", shifted_form: "PANTEV-TOEN-VAQUIE-VEZZOSI", ainfinity_algebra: "DERIVED-CRITICAL-LOCUS", wall_crossing_factor: 2.7182, throughput_pbps: 1775.0, status: "OPERATIONAL" },
                { channel_id: "KONTSEVICH-SOIBELMAN-GAMMA", shifted_form: "WALL-CROSSING-STABILITY-DATA", ainfinity_algebra: "QUANTUM-DONALDSON-THOMAS", wall_crossing_factor: 3.1415, throughput_pbps: 1775.0, status: "OPERATIONAL" },
                { channel_id: "AINFINITY-INTERCONNECT-DELTA", shifted_form: "HIGHER-HOCHSCHILD-COHOMOLOGY", ainfinity_algebra: "CALABI-YAU-AINF-CATEGORY", wall_crossing_factor: 4.6692, throughput_pbps: 1775.0, status: "OPERATIONAL" },
              ]).map((ch) => (
                <div key={ch.channel_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-cyan-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-cyan-400">{ch.channel_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">{ch.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Shifted Form:</span><span className="font-mono text-white text-[11px]">{ch.shifted_form}</span></div>
                    <div className="flex justify-between text-slate-400"><span>A-Infinity:</span><span className="font-mono text-cyan-300 text-[10px]">{ch.ainfinity_algebra}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Wall-Crossing:</span><span className="font-mono text-yellow-300">{ch.wall_crossing_factor}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Throughput:</span><span className="font-mono text-emerald-300">{ch.throughput_pbps} Pbps</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 180: Atiyah-Patodi-Singer Eta-Invariant Boundary Sentinel */}
      {activeTab === "aps_eta_boundary_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  CISO SECURITY DIRECTIVE 180
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {apsBoundaryPosture?.sentinel_id ?? "APS-BOUNDARY-SENTINEL-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Atiyah-Patodi-Singer Eta-Invariant Boundary Sentinel
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Non-local spectral projection boundary conditions (Pi_+ D Pi_+ = 0), Seeley-DeWitt heat kernel expansion, and eta-invariant anomaly suppression.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="clamp-boundary-btn"
                onClick={() => handleClampApsBoundary("APS-BOUNDARY-ALPHA", 0.31415)}
                disabled={clampingApsBoundary}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-emerald-600 hover:bg-emerald-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <Shield className="w-4 h-4 text-emerald-200" />
                {clampingApsBoundary ? "Clamping..." : "Clamp APS Boundary Condition"}
              </button>
            </div>
          </div>

          {apsBoundaryReceipt && (
            <div data-testid="aps-boundary-receipt" className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <div>
                  <span className="text-xs font-mono text-emerald-300 font-bold">
                    APS Boundary Clamped: {apsBoundaryReceipt.clamp_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Sector: {apsBoundaryReceipt.sector_id} | Cutoff: {apsBoundaryReceipt.spectral_cutoff_rad} rad | Rejection: {apsBoundaryReceipt.effective_rejection_db} dB
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                {apsBoundaryReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Spectral Attenuation</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">
                {apsBoundaryPosture?.eta_invariant_rejection_db ?? -175.0} dB
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Boundary Stability</span>
              <p className="text-xl font-bold text-white font-mono">
                {apsBoundaryPosture?.spectral_boundary_stability ?? 0.999999999999}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Heat Kernel Dimension</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {apsBoundaryPosture?.heat_kernel_dimension ?? 512}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Boundary Sectors</span>
              <p className="text-xl font-bold text-white font-mono">
                {apsBoundarySectors.length > 0 ? apsBoundarySectors.length : (apsBoundaryPosture?.active_boundary_sectors ?? 4)} Sectors
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Shield className="w-4 h-4 text-emerald-400" />
              APS Boundary Spectral Projection Sectors
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(apsBoundarySectors.length > 0 ? apsBoundarySectors : [
                { sector_id: "APS-BOUNDARY-ALPHA", boundary_condition: "SPECTRAL-PROJECTION-PI-POSITIVE", eta_invariant_val: 0.31415, spectral_flow: 0, rejection_db: -175.0, status: "APS_BOUNDARY_CLAMPED" },
                { sector_id: "SPECTRAL-ASYMPTOTICS-BETA", boundary_condition: "SEELEY-DEWITT-COEFFICIENTS", eta_invariant_val: 0.58197, spectral_flow: 0, rejection_db: -175.5, status: "ARMED" },
                { sector_id: "HEAT-KERNEL-GAMMA", boundary_condition: "DIRAC-LAPLACIAN-ASYMPTOTIC-EXP", eta_invariant_val: 1.4142, spectral_flow: 0, rejection_db: -176.0, status: "ARMED" },
                { sector_id: "ETA-INVARIANT-DELTA", boundary_condition: "CHEGER-GROMOV-RHO-INVARIANT", eta_invariant_val: 0.2718, spectral_flow: 0, rejection_db: -175.2, status: "ARMED" },
              ]).map((sec) => (
                <div key={sec.sector_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-emerald-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-emerald-400">{sec.sector_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">{sec.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Condition:</span><span className="font-mono text-white text-[11px]">{sec.boundary_condition}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Eta Invariant:</span><span className="font-mono text-cyan-300">{sec.eta_invariant_val}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Spectral Flow:</span><span className="font-mono text-yellow-300">{sec.spectral_flow}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Rejection:</span><span className="font-mono text-emerald-300">{sec.rejection_db} dB</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 181: Drinfeld Center Modular Tensor Category Arbitrage DAO */}
      {activeTab === "drinfeld_center_category_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/40 to-purple-950/30 border border-violet-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  CFO FINANCE DIRECTIVE 181
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {drinfeldSummary?.dao_id ?? "DRINFELD-CENTER-DAO-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Drinfeld Center Modular Tensor Category Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Braided monoidal center Z(C), unitary modular S-matrix verification, and Verlinde formula fusion ring yield generation.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="stake-drinfeld-btn"
                onClick={() => handleStakeDrinfeld("DRINFELD-CENTER-ALPHA", 50.0)}
                disabled={stakingDrinfeld}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-violet-600 hover:bg-violet-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <DollarSign className="w-4 h-4 text-violet-200" />
                {stakingDrinfeld ? "Staking..." : "Stake Drinfeld Capital"}
              </button>
            </div>
          </div>

          {drinfeldReceipt && (
            <div data-testid="drinfeld-center-receipt" className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400" />
                <div>
                  <span className="text-xs font-mono text-violet-300 font-bold">
                    Drinfeld Center Capital Staked: {drinfeldReceipt.stake_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Vault: {drinfeldReceipt.vault_id} | Volume: ${drinfeldReceipt.staked_volume_quadrillion_usd}Q USD | Total: ${drinfeldReceipt.total_staked_drinfeld_capital_quadrillion_usd}Q USD
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-violet-500/20 text-violet-300 border border-violet-500/40">
                {drinfeldReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Total Staked Drinfeld Capital</span>
              <p className="text-xl font-bold text-white font-mono">
                ${drinfeldSummary?.total_staked_drinfeld_capital_quadrillion_usd ?? 1800.0}Q USD
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Projected Annual Yield</span>
              <p className="text-xl font-bold text-violet-400 font-mono">
                {drinfeldSummary?.projected_annualized_yield_percent ?? 67.5}% APY
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">S-Matrix Unitarity</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {drinfeldSummary?.s_matrix_unitarity_percent ?? 99.99999}%
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Drinfeld Vaults</span>
              <p className="text-xl font-bold text-white font-mono">
                {drinfeldVaults.length > 0 ? drinfeldVaults.length : (drinfeldSummary?.active_drinfeld_vaults ?? 4)} Vaults
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-violet-400" />
              Drinfeld Center Modular Tensor Arbitrage Vaults
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(drinfeldVaults.length > 0 ? drinfeldVaults : [
                { vault_id: "DRINFELD-CENTER-ALPHA", category_type: "Z_C-MODULAR-TENSOR-CENTER", staked_capital_quadrillion_usd: 750.0, projected_yield_apy_percent: 68.0, quantum_dimension_phase: "UNITARY-BRAID-ALIGNED", status: "ACTIVE" },
                { vault_id: "MODULAR-TENSOR-POOL", category_type: "VERLINDE-FUSION-RING-VAULT", staked_capital_quadrillion_usd: 400.0, projected_yield_apy_percent: 67.2, quantum_dimension_phase: "FUSION-CONVERGED", status: "ACTIVE" },
                { vault_id: "BRAIDED-EQUIVALENCE-DEX", category_type: "MONOIDAL-EQUIVALENCE-DEX", staked_capital_quadrillion_usd: 380.0, projected_yield_apy_percent: 67.8, quantum_dimension_phase: "BRAID-REBALANCED", status: "ACTIVE" },
                { vault_id: "SMATRIX-UNITARITY-VAULT", category_type: "TOPOLOGICAL-MODULAR-S-MATRIX", staked_capital_quadrillion_usd: 270.0, projected_yield_apy_percent: 66.9, quantum_dimension_phase: "UNITARITY-PRESERVED", status: "ACTIVE" },
              ]).map((v) => (
                <div key={v.vault_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-violet-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-violet-400">{v.vault_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-violet-500/10 text-violet-400 border border-violet-500/30">{v.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Category Type:</span><span className="font-mono text-white text-[11px]">{v.category_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Staked Capital:</span><span className="font-mono text-yellow-300">${v.staked_capital_quadrillion_usd}Q USD</span></div>
                    <div className="flex justify-between text-slate-400"><span>Projected Yield:</span><span className="font-mono text-violet-300">{v.projected_yield_apy_percent}% APY</span></div>
                    <div className="flex justify-between text-slate-400"><span>Quantum Phase:</span><span className="font-mono text-cyan-300">{v.quantum_dimension_phase}</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
'''

target_panels = '\n    </div>\n  );\n}'
assert target_panels in content, "target_panels not found"
content = content[:-len(target_panels)] + "\n" + tab_panels + target_panels

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LXVII / Directives 179-181 into GlobalScaleSyndicateStudio.tsx")
