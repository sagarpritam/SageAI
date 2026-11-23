import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "moore_tate_k_theory_bus"
    | "atiyah_patodi_singer_eta_sentinel"
    | "grothendieck_serre_torsor_dao"
  >("cti");"""

new_tab_state = """    | "moore_tate_k_theory_bus"
    | "atiyah_patodi_singer_eta_sentinel"
    | "grothendieck_serre_torsor_dao"
    | "motives_voevodsky_slice_bus"
    | "connes_ncg_spectral_triple_sentinel"
    | "langlands_geometric_automorphic_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface GrothendieckSerreReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_torsor_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface GrothendieckSerreReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_torsor_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXVI: Voevodsky Motivic Homotopy Slice Filtration Bus (Tab 194)
export interface VoevodskySliceTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  milnor_conjecture_obstruction: number;
  motivic_homotopy_fidelity: number;
  slice_filtration_height: number;
  active_slice_channels: number;
  timestamp: string;
}

export interface VoevodskySliceChannel {
  channel_id: string;
  motivic_spectrum: string;
  slice_degree: number;
  hopkins_morel_weight: number;
  throughput_pbps: number;
  status: string;
}

export interface VoevodskySliceReceipt {
  modulation_id: string;
  channel_id: string;
  slice_weight_bias_rad: number;
  motivic_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXVI: Connes Noncommutative Geometry Spectral Triple Sentinel (Tab 195)
export interface ConnesPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  dixmier_trace_rejection_db: number;
  cyclic_cohomology_stability: number;
  hilbert_space_dimension: number;
  active_spectral_sectors: number;
  timestamp: string;
}

export interface ConnesSector {
  sector_id: string;
  algebra_representation: string;
  dixmier_trace_integral: number;
  spectral_dimension: number;
  rejection_db: number;
  status: string;
}

export interface ConnesReceipt {
  clamp_id: string;
  sector_id: string;
  dirac_cutoff_rad: number;
  effective_rejection_db: number;
  cyclic_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXVI: Geometric Langlands Automorphic Hecke Eigensheaf DAO (Tab 196)
export interface GeometricLanglandsSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_langlands_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  hecke_eigensheaf_convergence_percent: number;
  active_langlands_vaults: number;
  timestamp: string;
}

export interface GeometricLanglandsVault {
  vault_id: string;
  functor_type: string;
  staked_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  hecke_eigen_phase: string;
  status: string;
}

export interface GeometricLanglandsReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_langlands_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LXV States: Grothendieck-Serre DAO (Tab 193)
  const [torsorSummary] = useState<GrothendieckSerreSummary | null>(null);
  const [torsorVaults] = useState<GrothendieckSerreVault[]>([]);
  const [stakingTorsor, setStakingTorsor] = useState<boolean>(false);
  const [torsorReceipt, setTorsorReceipt] = useState<GrothendieckSerreReceipt | null>(null);"""

new_states = """  // Phase LXV States: Grothendieck-Serre DAO (Tab 193)
  const [torsorSummary] = useState<GrothendieckSerreSummary | null>(null);
  const [torsorVaults] = useState<GrothendieckSerreVault[]>([]);
  const [stakingTorsor, setStakingTorsor] = useState<boolean>(false);
  const [torsorReceipt, setTorsorReceipt] = useState<GrothendieckSerreReceipt | null>(null);

  // Phase LXVI States: Voevodsky Slice Bus (Tab 194)
  const [sliceTelemetry] = useState<VoevodskySliceTelemetry | null>(null);
  const [sliceChannels] = useState<VoevodskySliceChannel[]>([]);
  const [modulatingSlice, setModulatingSlice] = useState<boolean>(false);
  const [sliceReceipt, setSliceReceipt] = useState<VoevodskySliceReceipt | null>(null);

  // Phase LXVI States: Connes Spectral Sentinel (Tab 195)
  const [connesPosture] = useState<ConnesPosture | null>(null);
  const [connesSectors] = useState<ConnesSector[]>([]);
  const [clampingConnes, setClampingConnes] = useState<boolean>(false);
  const [connesReceipt, setConnesReceipt] = useState<ConnesReceipt | null>(null);

  // Phase LXVI States: Geometric Langlands DAO (Tab 196)
  const [langlandsSummary] = useState<GeometricLanglandsSummary | null>(null);
  const [langlandsVaults] = useState<GeometricLanglandsVault[]>([]);
  const [stakingLanglands, setStakingLanglands] = useState<boolean>(false);
  const [langlandsReceipt, setLanglandsReceipt] = useState<GeometricLanglandsReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake Grothendieck-Serre Torsor Capital (Tab 193)
  const handleStakeTorsor = async (vaultId: string = "GROTHENDIECK-SERRE-CORE-ALPHA", volume: number = 50.0) => {
    setStakingTorsor(true);
    try {
      const res = await fetch("/api/finance/grothendieck-serre-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: GrothendieckSerreReceipt = await res.json();
        setTorsorReceipt(data);
      }
    } catch (err) {
      console.error("Grothendieck-Serre capital stake failed", err);
    } finally {
      setStakingTorsor(false);
    }
  };"""

new_handlers = """  // Action: Stake Grothendieck-Serre Torsor Capital (Tab 193)
  const handleStakeTorsor = async (vaultId: string = "GROTHENDIECK-SERRE-CORE-ALPHA", volume: number = 50.0) => {
    setStakingTorsor(true);
    try {
      const res = await fetch("/api/finance/grothendieck-serre-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: GrothendieckSerreReceipt = await res.json();
        setTorsorReceipt(data);
      }
    } catch (err) {
      console.error("Grothendieck-Serre capital stake failed", err);
    } finally {
      setStakingTorsor(false);
    }
  };

  // Action: Modulate Voevodsky Slice Channel (Tab 194)
  const handleModulateSlice = async (channelId: string = "VOEVODSKY-SLICE-ALPHA", bias: number = 1.4142) => {
    setModulatingSlice(true);
    try {
      const res = await fetch("/api/infrastructure/voevodsky-slice-bus/modulate-slice", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, slice_weight_bias_rad: bias }),
      });
      if (res.ok) {
        const data: VoevodskySliceReceipt = await res.json();
        setSliceReceipt(data);
      }
    } catch (err) {
      console.error("Voevodsky Slice modulation failed", err);
    } finally {
      setModulatingSlice(false);
    }
  };

  // Action: Clamp Connes Spectral Sector (Tab 195)
  const handleClampConnes = async (sectorId: string = "CONNES-SPECTRAL-CORE-ALPHA", cutoff: number = 0.618) => {
    setClampingConnes(true);
    try {
      const res = await fetch("/api/security/connes-spectral-sentinel/clamp-connes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, dirac_cutoff_rad: cutoff }),
      });
      if (res.ok) {
        const data: ConnesReceipt = await res.json();
        setConnesReceipt(data);
      }
    } catch (err) {
      console.error("Connes Spectral clamping failed", err);
    } finally {
      setClampingConnes(false);
    }
  };

  // Action: Stake Geometric Langlands Capital (Tab 196)
  const handleStakeLanglands = async (vaultId: string = "LANGLANDS-AUTOMORPHIC-ALPHA", volume: number = 50.0) => {
    setStakingLanglands(true);
    try {
      const res = await fetch("/api/finance/geometric-langlands-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: GeometricLanglandsReceipt = await res.json();
        setLanglandsReceipt(data);
      }
    } catch (err) {
      console.error("Geometric Langlands capital stake failed", err);
    } finally {
      setStakingLanglands(false);
    }
  };"""

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="grothendieck-serre-tab"
          onClick={() => setActiveTab("grothendieck_serre_torsor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "grothendieck_serre_torsor_dao"
              ? "border-orange-400 text-orange-400 bg-orange-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-orange-400" />
          Grothendieck-Serre DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="grothendieck-serre-tab"
          onClick={() => setActiveTab("grothendieck_serre_torsor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "grothendieck_serre_torsor_dao"
              ? "border-orange-400 text-orange-400 bg-orange-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-orange-400" />
          Grothendieck-Serre DAO
        </button>

        <button
          type="button"
          data-testid="voevodsky-slice-tab"
          onClick={() => setActiveTab("motives_voevodsky_slice_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "motives_voevodsky_slice_bus"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-indigo-400" />
          Voevodsky Slice Bus
        </button>

        <button
          type="button"
          data-testid="connes-spectral-tab"
          onClick={() => setActiveTab("connes_ncg_spectral_triple_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "connes_ncg_spectral_triple_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Connes Spectral Sentinel
        </button>

        <button
          type="button"
          data-testid="geometric-langlands-tab"
          onClick={() => setActiveTab("langlands_geometric_automorphic_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "langlands_geometric_automorphic_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Geometric Langlands DAO
        </button>"""

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 194, 195, 196)
panel_closing = """        </div>
      )}

    </div>
  );
}"""

panels_194_195_196 = """        </div>
      )}

      {/* TAB 194: Voevodsky Motivic Homotopy Slice Filtration Interconnect Bus */}
      {activeTab === "motives_voevodsky_slice_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/40 to-blue-950/30 border border-indigo-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 194 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  VOEVODSKY_SLICE_BUS_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-indigo-400" />
                Voevodsky Motivic Homotopy Slice Filtration Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Motivic spectra and slice filtration towers with algebraic cobordism MGL, routing 6,800.0 Pbps throughput with zero motivic Milnor conjecture obstruction.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-slice-btn"
              onClick={() => handleModulateSlice("VOEVODSKY-SLICE-ALPHA", 1.4142)}
              disabled={modulatingSlice}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-indigo-600 hover:bg-indigo-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Cpu className="w-4 h-4 text-white" />
              {modulatingSlice ? "Modulating..." : "Modulate Voevodsky Slice Channel"}
            </button>
          </div>

          {sliceReceipt && (
            <div data-testid="voevodsky-slice-receipt" className="p-4 rounded-xl bg-indigo-950/30 border border-indigo-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-indigo-400" />
                <span className="text-xs font-mono text-indigo-200">
                  Voevodsky Slice Modulated: <strong className="text-white">{sliceReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{sliceReceipt.channel_id}</strong> | Slice Weight: <strong className="text-indigo-300">{sliceReceipt.slice_weight_bias_rad} rad</strong> | Motivic Fidelity: <strong className="text-cyan-300">{sliceReceipt.motivic_fidelity}</strong> | Status: <strong className="text-indigo-300">{sliceReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Optical Bus Throughput</span>
              <p className="text-xl font-bold text-white font-mono">{sliceTelemetry?.optical_bus_throughput_pbps ?? 6800.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Milnor Conjecture Obstruction</span>
              <p className="text-xl font-bold text-indigo-400 font-mono">{sliceTelemetry?.milnor_conjecture_obstruction ?? 0.0}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Motivic Homotopy Fidelity</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{( (sliceTelemetry?.motivic_homotopy_fidelity ?? 0.99999999) * 100 ).toFixed(6)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Slice Channels</span>
              <p className="text-xl font-bold text-white font-mono">{sliceChannels.length > 0 ? sliceChannels.length : (sliceTelemetry?.active_slice_channels ?? 4)} Channels</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Network className="w-4 h-4 text-indigo-400" />
              Voevodsky Motivic Spectra Slice Filtration Channels
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(sliceChannels.length > 0 ? sliceChannels : [
                { channel_id: "VOEVODSKY-SLICE-ALPHA", motivic_spectrum: "SH-S-STANDARD-BASE", slice_degree: 0, hopkins_morel_weight: 1.4142, throughput_pbps: 1700.0, status: "OPERATIONAL" },
                { channel_id: "MOTIVIC-COBORDISM-BETA", motivic_spectrum: "MGL-ALGEBRAIC-COBORDISM", slice_degree: 1, hopkins_morel_weight: 2.7182, throughput_pbps: 1700.0, status: "OPERATIONAL" },
                { channel_id: "ALGEBRAIC-K-THEORY-GAMMA", motivic_spectrum: "KGL-HOMOTOPY-INVARIANT", slice_degree: 2, hopkins_morel_weight: 3.1415, throughput_pbps: 1700.0, status: "OPERATIONAL" },
                { channel_id: "BEILINSON-SOULE-DELTA", motivic_spectrum: "H-Z-MOTIVIC-EILENBERG-MACLANE", slice_degree: 3, hopkins_morel_weight: 4.6692, throughput_pbps: 1700.0, status: "OPERATIONAL" },
              ]).map((c) => (
                <div key={c.channel_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-indigo-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-indigo-400">{c.channel_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">{c.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Spectrum:</span><span className="font-mono text-white text-[11px]">{c.motivic_spectrum}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Slice Degree:</span><span className="font-mono text-indigo-300">{c.slice_degree}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Weight (a.u.):</span><span className="font-mono text-cyan-300">{c.hopkins_morel_weight}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Throughput:</span><span className="font-mono text-white">{c.throughput_pbps} Pbps</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 195: Connes Noncommutative Geometry Spectral Triple Sentinel */}
      {activeTab === "connes_ncg_spectral_triple_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 195 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  CONNES_SPECTRAL_TRIPLE_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-emerald-400" />
                Connes Noncommutative Geometry Spectral Triple Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spectral triples (A, H, D) and Dixmier trace integration, enforcing -170.0 dB deformation rejection and 99.9999999999% cyclic cohomology stability.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-connes-btn"
              onClick={() => handleClampConnes("CONNES-SPECTRAL-CORE-ALPHA", 0.618)}
              disabled={clampingConnes}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-emerald-600 hover:bg-emerald-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingConnes ? "Clamping..." : "Clamp Connes Spectral Sector"}
            </button>
          </div>

          {connesReceipt && (
            <div data-testid="connes-spectral-receipt" className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                <span className="text-xs font-mono text-emerald-200">
                  Connes Spectral Clamped: <strong className="text-white">{connesReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{connesReceipt.sector_id}</strong> | Dirac Cutoff: <strong className="text-emerald-300">{connesReceipt.dirac_cutoff_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{connesReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{connesReceipt.cyclic_stability}</strong> | Status: <strong className="text-emerald-300">{connesReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Dixmier Trace Rejection</span>
              <p className="text-xl font-bold text-red-400 font-mono">{connesPosture?.dixmier_trace_rejection_db ?? -170.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Cyclic Cohomology Stability</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{( (connesPosture?.cyclic_cohomology_stability ?? 0.999999999999) * 100 ).toFixed(8)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Hilbert Space Dimension</span>
              <p className="text-xl font-bold text-white font-mono">{connesPosture?.hilbert_space_dimension ?? 256} dim</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Spectral Sectors</span>
              <p className="text-xl font-bold text-white font-mono">{connesSectors.length > 0 ? connesSectors.length : (connesPosture?.active_spectral_sectors ?? 4)} Sectors</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Shield className="w-4 h-4 text-emerald-400" />
              Connes Noncommutative Spectral Triple Sectors
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(connesSectors.length > 0 ? connesSectors : [
                { sector_id: "CONNES-SPECTRAL-CORE-ALPHA", algebra_representation: "A-INVOLUTIVE-SMOOTH", dixmier_trace_integral: 1.0, spectral_dimension: 4, rejection_db: -170.0, status: "ARMED" },
                { sector_id: "DIXMIER-TRACE-INTEGRATION-BETA", algebra_representation: "TR-OMEGA-COMPACT-OPERATOR", dixmier_trace_integral: 0.5, spectral_dimension: 4, rejection_db: -170.5, status: "ARMED" },
                { sector_id: "CYCLIC-COHOMOLOGY-GAMMA", algebra_representation: "CONNES-CHERN-CHARACTER-HC", dixmier_trace_integral: 2.0, spectral_dimension: 4, rejection_db: -171.0, status: "ARMED" },
                { sector_id: "REAL-STRUCTURE-J-DELTA", algebra_representation: "TOMITA-TAKESAKI-MODULAR-J", dixmier_trace_integral: 0.25, spectral_dimension: 4, rejection_db: -170.2, status: "ARMED" },
              ]).map((s) => (
                <div key={s.sector_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-emerald-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-emerald-400">{s.sector_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">{s.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Algebra Rep:</span><span className="font-mono text-white text-[11px]">{s.algebra_representation}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Dixmier Integral:</span><span className="font-mono text-emerald-300">{s.dixmier_trace_integral}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Spectral Dim:</span><span className="font-mono text-cyan-300">{s.spectral_dimension}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Rejection:</span><span className="font-mono text-red-300">{s.rejection_db} dB</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 196: Geometric Langlands Automorphic Hecke Eigensheaf DAO */}
      {activeTab === "langlands_geometric_automorphic_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/40 to-purple-950/30 border border-violet-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 196 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  GEOMETRIC_LANGLANDS_ARBITRAGE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-violet-400" />
                Geometric Langlands Automorphic Hecke Eigensheaf DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Categorical equivalence D-Mod(Bun_G) to QCoh(LocSys), staking $1,700.0Q USD across 4 automorphic eigensheaf yield vaults at 66.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-langlands-btn"
              onClick={() => handleStakeLanglands("LANGLANDS-AUTOMORPHIC-ALPHA", 50.0)}
              disabled={stakingLanglands}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-violet-600 hover:bg-violet-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Zap className="w-4 h-4 text-white" />
              {stakingLanglands ? "Staking..." : "Stake Geometric Langlands Capital"}
            </button>
          </div>

          {langlandsReceipt && (
            <div data-testid="geometric-langlands-receipt" className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-violet-400" />
                <span className="text-xs font-mono text-violet-200">
                  Geometric Langlands Capital Staked: <strong className="text-white">{langlandsReceipt.stake_id}</strong> | Vault: <strong className="text-white">{langlandsReceipt.vault_id}</strong> | Volume: <strong className="text-violet-300">${langlandsReceipt.staked_volume_quadrillion_usd}Q USD</strong> | Total Staked: <strong className="text-yellow-300">${langlandsReceipt.total_staked_langlands_capital_quadrillion_usd}Q USD</strong> | APY: <strong className="text-violet-300">{langlandsReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-violet-300">{langlandsReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Total Staked Langlands Capital</span>
              <p className="text-xl font-bold text-white font-mono">${langlandsSummary?.total_staked_langlands_capital_quadrillion_usd ?? 1700.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Projected Annual Yield</span>
              <p className="text-xl font-bold text-violet-400 font-mono">{langlandsSummary?.projected_annualized_yield_percent ?? 66.0}% APY</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Hecke Eigensheaf Convergence</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{langlandsSummary?.hecke_eigensheaf_convergence_percent ?? 99.99999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Eigensheaf Vaults</span>
              <p className="text-xl font-bold text-white font-mono">{langlandsVaults.length > 0 ? langlandsVaults.length : (langlandsSummary?.active_langlands_vaults ?? 4)} Vaults</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-violet-400" />
              Geometric Langlands Automorphic Hecke Yield Vaults
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(langlandsVaults.length > 0 ? langlandsVaults : [
                { vault_id: "LANGLANDS-AUTOMORPHIC-ALPHA", functor_type: "D-MOD-BUN_G-CATEGORICAL", staked_capital_quadrillion_usd: 480.0, projected_yield_apy_percent: 66.5, hecke_eigen_phase: "EIGENSHEAF-CONVERGED", status: "ACTIVE" },
                { vault_id: "HECKE-EIGENSHEAF-POOL", functor_type: "HECKE-MODIFICATION-ALGEBRA", staked_capital_quadrillion_usd: 430.0, projected_yield_apy_percent: 65.8, hecke_eigen_phase: "HECKE-EIGEN-ALIGNED", status: "ACTIVE" },
                { vault_id: "LOCAL-SYSTEMS-LOCSYS-DEX", functor_type: "QCOH-LOCSYS-SPECTRAL-SIDE", staked_capital_quadrillion_usd: 440.0, projected_yield_apy_percent: 66.2, hecke_eigen_phase: "LOCAL-SYSTEM-SEALED", status: "ACTIVE" },
                { vault_id: "WHITTAKER-NORMALIZATION-VAULT", functor_type: "POINCARE-DUALITY-WHITTAKER", staked_capital_quadrillion_usd: 350.0, projected_yield_apy_percent: 65.5, hecke_eigen_phase: "WHITTAKER-NORMALIZED", status: "ACTIVE" },
              ]).map((v) => (
                <div key={v.vault_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-violet-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-violet-400">{v.vault_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-violet-500/10 text-violet-400 border border-violet-500/30">{v.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Functor Type:</span><span className="font-mono text-white text-[11px]">{v.functor_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Staked Capital:</span><span className="font-mono text-yellow-300">${v.staked_capital_quadrillion_usd}Q USD</span></div>
                    <div className="flex justify-between text-slate-400"><span>Projected Yield:</span><span className="font-mono text-violet-300">{v.projected_yield_apy_percent}% APY</span></div>
                    <div className="flex justify-between text-slate-400"><span>Hecke Phase:</span><span className="font-mono text-cyan-300">{v.hecke_eigen_phase}</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

    </div>
  );
}"""

if panel_closing not in content:
    print("Error: panel_closing not found")
    exit(1)

content = content.replace(panel_closing, panels_194_195_196)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXVI!")
