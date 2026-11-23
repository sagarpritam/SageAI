import re

file_path = "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add interfaces before export default function GlobalScaleSyndicateStudio
interfaces = '''
// Phase LXVIII / Directives 200-202: Lurie Topos Bus, Kontsevich Formality Sentinel, WRT TQFT DAO
export interface LurieToposTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  homotopy_coherence_fidelity: number;
  quasicategory_dimension: number;
  active_spectral_channels: number;
  timestamp: string;
}

export interface LurieToposChannel {
  channel_id: string;
  sheaf_type: string;
  cohomology_depth: number;
  latency_fs: number;
  throughput_pbps: number;
  status: string;
}

export interface LurieToposModulationReceipt {
  modulation_id: string;
  channel_id: string;
  coherence_bias_rad: number;
  homotopy_fidelity: number;
  status: string;
  timestamp: string;
}

export interface KontsevichPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  spectral_formality_rejection_db: number;
  kontsevich_stability_fidelity: number;
  star_product_order: number;
  active_formality_sectors: number;
  timestamp: string;
}

export interface KontsevichSector {
  sector_id: string;
  quantization_type: string;
  star_product_phase: string;
  rejection_db: number;
  status: string;
}

export interface KontsevichClampReceipt {
  clamp_id: string;
  sector_id: string;
  formality_cutoff_rad: number;
  effective_rejection_db: number;
  kontsevich_stability: number;
  status: string;
  timestamp: string;
}

export interface WrtDaoSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_wrt_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  dehn_surgery_invariance_percent: number;
  active_wrt_vaults: number;
  timestamp: string;
}

export interface WrtVault {
  vault_id: string;
  category_type: string;
  staked_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  tqft_surgery_phase: string;
  status: string;
}

export interface WrtStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_wrt_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}
'''

target_interfaces = 'export default function GlobalScaleSyndicateStudio() {'
assert target_interfaces in content, "target_interfaces not found"
content = content.replace(target_interfaces, interfaces + "\n" + target_interfaces, 1)

# 2. Add activeTab union types
target_union = '| "drinfeld_center_category_dao"'
replacement_union = '''| "drinfeld_center_category_dao"
    | "lurie_topos_spectral_bus"
    | "kontsevich_formality_sentinel"
    | "wrt_tqft_quantum_dao"'''
assert target_union in content, "target_union not found"
content = content.replace(target_union, replacement_union, 1)

# 3. Add states
states = '''  // Directives 200-202: Lurie Topos Bus, Kontsevich Formality Sentinel, WRT TQFT DAO
  const [lurieTelemetry] = useState<LurieToposTelemetry | null>(null);
  const [lurieChannels] = useState<LurieToposChannel[]>([]);
  const [modulatingLurie, setModulatingLurie] = useState<boolean>(false);
  const [lurieReceipt, setLurieReceipt] = useState<LurieToposModulationReceipt | null>(null);

  const [kontsevichPosture] = useState<KontsevichPosture | null>(null);
  const [kontsevichSectors] = useState<KontsevichSector[]>([]);
  const [clampingKontsevich, setClampingKontsevich] = useState<boolean>(false);
  const [kontsevichReceipt, setKontsevichReceipt] = useState<KontsevichClampReceipt | null>(null);

  const [wrtSummary] = useState<WrtDaoSummary | null>(null);
  const [wrtVaults] = useState<WrtVault[]>([]);
  const [stakingWrt, setStakingWrt] = useState<boolean>(false);
  const [wrtReceipt, setWrtReceipt] = useState<WrtStakeReceipt | null>(null);'''

target_states = '// Global Loading State\n  const [loading, setLoading] = useState<boolean>(true);'
assert target_states in content, "target_states not found"
content = content.replace(target_states, states + "\n\n  " + target_states, 1)

# 4. Add handlers
handlers = '''  // Action: Modulate Lurie Topos Spectral Bus (Tab 200)
  const handleModulateLurie = async (channelId: string = "SPECTRAL-STACK-E-INFINITY", bias: number = 1.618) => {
    setModulatingLurie(true);
    try {
      const res = await fetch("/api/infrastructure/lurie-topos-spectral-bus/modulate-lurie", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, coherence_bias_rad: bias }),
      });
      if (res.ok) {
        const data: LurieToposModulationReceipt = await res.json();
        setLurieReceipt(data);
      }
    } catch (err) {
      console.error("Lurie topos channel modulation failed", err);
    } finally {
      setModulatingLurie(false);
    }
  };

  // Action: Clamp Kontsevich Formality Sentinel (Tab 201)
  const handleClampKontsevich = async (sectorId: string = "KONTSEVICH-FORMALITY-CORE", cutoff: number = 0.31415) => {
    setClampingKontsevich(true);
    try {
      const res = await fetch("/api/security/kontsevich-formality-sentinel/clamp-kontsevich", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, formality_cutoff_rad: cutoff }),
      });
      if (res.ok) {
        const data: KontsevichClampReceipt = await res.json();
        setKontsevichReceipt(data);
      }
    } catch (err) {
      console.error("Kontsevich formality clamp failed", err);
    } finally {
      setClampingKontsevich(false);
    }
  };

  // Action: Stake WRT 3D TQFT Capital (Tab 202)
  const handleStakeWrt = async (vaultId: string = "WRT-CHERN-SIMONS-CORE", volume: number = 50.0) => {
    setStakingWrt(true);
    try {
      const res = await fetch("/api/finance/wrt-tqft-quantum-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_amount_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: WrtStakeReceipt = await res.json();
        setWrtReceipt(data);
      }
    } catch (err) {
      console.error("WRT TQFT capital stake failed", err);
    } finally {
      setStakingWrt(false);
    }
  };'''

target_handlers = 'const filteredLeaks = leaks.filter((leak) => {'
assert target_handlers in content, "target_handlers not found"
content = content.replace(target_handlers, handlers + "\n\n  " + target_handlers, 1)

# 5. Add tab buttons
tab_buttons = '''        <button
          type="button"
          data-testid="lurie-topos-tab"
          onClick={() => setActiveTab("lurie_topos_spectral_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "lurie_topos_spectral_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Lurie Topos Bus
        </button>

        <button
          type="button"
          data-testid="kontsevich-formality-tab"
          onClick={() => setActiveTab("kontsevich_formality_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kontsevich_formality_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Kontsevich Formality Sentinel
        </button>

        <button
          type="button"
          data-testid="wrt-tqft-tab"
          onClick={() => setActiveTab("wrt_tqft_quantum_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wrt_tqft_quantum_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          WRT TQFT DAO
        </button>'''

target_button_container = '      </div>\n\n      {/* TAB 1: Global CTI & Dark Web Panopticon */}'
assert target_button_container in content, "target_button_container not found"
content = content.replace(target_button_container, tab_buttons + "\n      </div>\n\n      {/* TAB 1: Global CTI & Dark Web Panopticon */}", 1)

# 6. Add tab panels at the end of the tabs
tab_panels = '''      {/* TAB 200: Lurie Infinity-Topos Spectral Sheaf Hypergrid Bus */}
      {activeTab === "lurie_topos_spectral_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/40 to-blue-950/30 border border-cyan-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  CTO INFRASTRUCTURE DIRECTIVE 200
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {lurieTelemetry?.bus_id ?? "LURIE-TOPOS-BUS-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Lurie Infinity-Topos Spectral Sheaf Hypergrid Bus
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Jacob Lurie Higher Topos Theory, E-infinity ring spectra, and derived mapping sheaves across stable quasicategories.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="modulate-lurie-btn"
                onClick={() => handleModulateLurie("SPECTRAL-STACK-E-INFINITY", 1.618)}
                disabled={modulatingLurie}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-cyan-600 hover:bg-cyan-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <Zap className="w-4 h-4 text-cyan-200" />
                {modulatingLurie ? "Modulating..." : "Modulate Lurie Spectral Bus"}
              </button>
            </div>
          </div>

          {lurieReceipt && (
            <div data-testid="lurie-topos-receipt" className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <div>
                  <span className="text-xs font-mono text-cyan-300 font-bold">
                    Lurie Spectral Bus Modulated: {lurieReceipt.modulation_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Channel: {lurieReceipt.channel_id} | Bias: {lurieReceipt.coherence_bias_rad} rad | Homotopy Fidelity: {lurieReceipt.homotopy_fidelity}
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                {lurieReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Optical Bus Throughput</span>
              <p className="text-xl font-bold text-white font-mono">
                {lurieTelemetry?.optical_bus_throughput_pbps ?? 7920.0} Pbps
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Homotopy Coherence</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {lurieTelemetry?.homotopy_coherence_fidelity ?? 0.9999999999}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Quasicategory Dimension</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">
                {lurieTelemetry?.quasicategory_dimension ?? 1024}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Spectral Channels</span>
              <p className="text-xl font-bold text-white font-mono">
                {lurieChannels.length > 0 ? lurieChannels.length : (lurieTelemetry?.active_spectral_channels ?? 4)} Channels
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              Lurie Spectral Sheaf Waveguide Channels
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(lurieChannels.length > 0 ? lurieChannels : [
                { channel_id: "SPECTRAL-STACK-E-INFINITY", sheaf_type: "E-INFINITY-RING-SPECTRUM", cohomology_depth: 16, latency_fs: 0.0000042, throughput_pbps: 2100.0, status: "OPERATIONAL" },
                { channel_id: "COHESIVE-HOMOTOPY-ALPHA", sheaf_type: "COHESIVE-INFINITY-GROUPOID", cohomology_depth: 16, latency_fs: 0.0000045, throughput_pbps: 1980.0, status: "OPERATIONAL" },
                { channel_id: "DERIVED-MAPPING-SHEAF-BETA", sheaf_type: "DERIVED-AFFINE-SCHEME-MAPPING", cohomology_depth: 16, latency_fs: 0.0000048, throughput_pbps: 1940.0, status: "OPERATIONAL" },
                { channel_id: "QUASICATEGORY-STABLE-GAMMA", sheaf_type: "JOYAL-QUASICATEGORY-PUSHFORWARD", cohomology_depth: 16, latency_fs: 0.0000051, throughput_pbps: 1900.0, status: "OPERATIONAL" },
              ]).map((c) => (
                <div key={c.channel_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-cyan-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-cyan-400">{c.channel_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">{c.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Sheaf Type:</span><span className="font-mono text-white text-[11px]">{c.sheaf_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Cohomology Depth:</span><span className="font-mono text-emerald-300">{c.cohomology_depth}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Latency:</span><span className="font-mono text-purple-300">{c.latency_fs} fs</span></div>
                    <div className="flex justify-between text-slate-400"><span>Throughput:</span><span className="font-mono text-yellow-300">{c.throughput_pbps} Pbps</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 201: Kontsevich Formality L-Infinity Quantization Sentinel */}
      {activeTab === "kontsevich_formality_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  CISO SECURITY DIRECTIVE 201
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {kontsevichPosture?.sentinel_id ?? "KONTSEVICH-FORMALITY-SENTINEL-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Kontsevich Formality L-Infinity Quantization Sentinel
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Maxim Kontsevich formality theorem, L-infinity quasi-isomorphisms, and star-product deformation quantization on Poisson manifolds.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="clamp-kontsevich-btn"
                onClick={() => handleClampKontsevich("KONTSEVICH-FORMALITY-CORE", 0.31415)}
                disabled={clampingKontsevich}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-emerald-600 hover:bg-emerald-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <ShieldAlert className="w-4 h-4 text-emerald-200" />
                {clampingKontsevich ? "Clamping..." : "Clamp Kontsevich Formality"}
              </button>
            </div>
          </div>

          {kontsevichReceipt && (
            <div data-testid="kontsevich-formality-receipt" className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <div>
                  <span className="text-xs font-mono text-emerald-300 font-bold">
                    Kontsevich Formality Clamped: {kontsevichReceipt.clamp_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Sector: {kontsevichReceipt.sector_id} | Cutoff: {kontsevichReceipt.formality_cutoff_rad} rad | Rejection: {kontsevichReceipt.effective_rejection_db} dB
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                {kontsevichReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Spectral Formality Rejection</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">
                {kontsevichPosture?.spectral_formality_rejection_db ?? -185.0} dB
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Kontsevich Stability</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {kontsevichPosture?.kontsevich_stability_fidelity ?? 0.9999999999}
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Star-Product Order</span>
              <p className="text-xl font-bold text-white font-mono">
                O({kontsevichPosture?.star_product_order ?? 128})
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Formality Sectors</span>
              <p className="text-xl font-bold text-white font-mono">
                {kontsevichSectors.length > 0 ? kontsevichSectors.length : (kontsevichPosture?.active_formality_sectors ?? 4)} Sectors
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Shield className="w-4 h-4 text-emerald-400" />
              Kontsevich Formality Quantization Sectors
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(kontsevichSectors.length > 0 ? kontsevichSectors : [
                { sector_id: "KONTSEVICH-FORMALITY-CORE", quantization_type: "L-INFINITY-QUASI-ISOMORPHISM", star_product_phase: "MAURER-CARTAN-SOLVED", rejection_db: -185.0, status: "ARMED" },
                { sector_id: "MAURER-CARTAN-L-INFINITY", quantization_type: "GAUGE-DEFORMATION-SUPPRESSION", star_product_phase: "CURVATURE-CANCELED", rejection_db: -183.5, status: "ARMED" },
                { sector_id: "STAR-PRODUCT-DEFORMATION", quantization_type: "NON-COMMUTATIVE-PHASE-LOCK", star_product_phase: "POISSON-BIVECTOR-STABILIZED", rejection_db: -184.2, status: "ARMED" },
                { sector_id: "POLYVECTOR-GAUGE-INVARIANT", quantization_type: "POLYDIFFERENTIAL-OPERATOR-SHIELD", star_product_phase: "GERSTENHABER-BRACKET-PRESERVED", rejection_db: -182.8, status: "ARMED" },
              ]).map((s) => (
                <div key={s.sector_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-emerald-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-emerald-400">{s.sector_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">{s.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Quantization:</span><span className="font-mono text-white text-[11px]">{s.quantization_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Star Phase:</span><span className="font-mono text-cyan-300 text-[11px]">{s.star_product_phase}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Rejection:</span><span className="font-mono text-emerald-300">{s.rejection_db} dB</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 202: Witten-Reshetikhin-Turaev 3D TQFT Quantum Invariant Yield DAO */}
      {activeTab === "wrt_tqft_quantum_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/40 to-purple-950/30 border border-violet-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  CFO FINANCE DIRECTIVE 202
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {wrtSummary?.dao_id ?? "WRT-TQFT-DAO-01"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Witten-Reshetikhin-Turaev 3D TQFT Quantum Invariant Yield DAO
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Chern-Simons SU(2)_k gauge theory, Reshetikhin-Turaev framed link surgery, and quantum group U_q(sl_2) root-of-unity yield arbitrage.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="stake-wrt-btn"
                onClick={() => handleStakeWrt("WRT-CHERN-SIMONS-CORE", 50.0)}
                disabled={stakingWrt}
                className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-violet-600 hover:bg-violet-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
              >
                <DollarSign className="w-4 h-4 text-violet-200" />
                {stakingWrt ? "Staking..." : "Stake WRT TQFT Capital"}
              </button>
            </div>
          </div>

          {wrtReceipt && (
            <div data-testid="wrt-tqft-receipt" className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400" />
                <div>
                  <span className="text-xs font-mono text-violet-300 font-bold">
                    WRT TQFT Capital Staked: {wrtReceipt.stake_id}
                  </span>
                  <p className="text-[11px] text-slate-400">
                    Vault: {wrtReceipt.vault_id} | Volume: ${wrtReceipt.staked_volume_quadrillion_usd}Q USD | Total: ${wrtReceipt.total_staked_wrt_capital_quadrillion_usd}Q USD
                  </p>
                </div>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-violet-500/20 text-violet-300 border border-violet-500/40">
                {wrtReceipt.status}
              </span>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Total Staked WRT Capital</span>
              <p className="text-xl font-bold text-white font-mono">
                ${wrtSummary?.total_staked_wrt_capital_quadrillion_usd ?? 2100.0}Q USD
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Projected Annual Yield</span>
              <p className="text-xl font-bold text-violet-400 font-mono">
                {wrtSummary?.projected_annualized_yield_percent ?? 74.5}% APY
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Dehn Surgery Invariance</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">
                {wrtSummary?.dehn_surgery_invariance_percent ?? 99.9999999}%
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active WRT Vaults</span>
              <p className="text-xl font-bold text-white font-mono">
                {wrtVaults.length > 0 ? wrtVaults.length : (wrtSummary?.active_wrt_vaults ?? 4)} Vaults
              </p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-violet-400" />
              WRT 3D TQFT Quantum Invariant Vaults
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(wrtVaults.length > 0 ? wrtVaults : [
                { vault_id: "WRT-CHERN-SIMONS-CORE", category_type: "SU2_K-MODULAR-TENSOR-CATEGORY", staked_capital_quadrillion_usd: 850.0, projected_yield_apy_percent: 75.2, tqft_surgery_phase: "MODULAR-SURGERY-LOCKED", status: "ACTIVE" },
                { vault_id: "RESHETIKHIN-TURAEV-SURGERY-POOL", category_type: "FRAMED-LINK-3-MANIFOLD-SURGERY", staked_capital_quadrillion_usd: 500.0, projected_yield_apy_percent: 74.8, tqft_surgery_phase: "FRAMED-LINK-REBALANCED", status: "ACTIVE" },
                { vault_id: "QUANTUM-GROUP-ROOT-OF-UNITY-DEX", category_type: "UQ-SL2-QUANTUM-GROUP-LIQUIDITY", staked_capital_quadrillion_usd: 450.0, projected_yield_apy_percent: 74.2, tqft_surgery_phase: "ROOT-OF-UNITY-CONVERGED", status: "ACTIVE" },
                { vault_id: "DEHN-SURGERY-MODULAR-YIELD-VAULT", category_type: "MAPPING-CLASS-GROUP-ARBITRAGE", staked_capital_quadrillion_usd: 300.0, projected_yield_apy_percent: 73.8, tqft_surgery_phase: "DEHN-TWIST-ARBITRAGED", status: "ACTIVE" },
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
                    <div className="flex justify-between text-slate-400"><span>TQFT Surgery:</span><span className="font-mono text-cyan-300">{v.tqft_surgery_phase}</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}'''

# Inject panels before final </div>\n  );\n}
target_tail = '    </div>\n  );\n}'
assert target_tail in content, "target_tail not found"
content = content.replace(target_tail, tab_panels + "\n\n" + target_tail, 1)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("GlobalScaleSyndicateStudio.tsx successfully updated for Phase LXVIII (Directives 200-202)!")
