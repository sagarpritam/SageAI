import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "kitaev_honeycomb_bus"
    | "axion_wilczek_sentinel"
    | "vafa_witten_partition_dao"
  >("cti");"""

new_tab_state = """    | "kitaev_honeycomb_bus"
    | "axion_wilczek_sentinel"
    | "vafa_witten_partition_dao"
    | "haag_kastler_net_bus"
    | "seiberg_witten_monopole_sentinel"
    | "nekrasov_instanton_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface VafaWittenReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_vafa_witten_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface VafaWittenReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_vafa_witten_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXIII: Haag-Kastler Axiomatic AQFT Net Bus (Tab 185)
export interface HaagTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  microcausality_fidelity: number;
  causal_split_gap_gev: number;
  superluminal_dissipation_nw: number;
  active_haag_channels: number;
  timestamp: string;
}

export interface HaagChannel {
  channel_id: string;
  channel_name: string;
  diamond_volume_m3: number;
  algebra_type: string;
  channel_throughput_pbps: number;
  split_property_ratio: number;
  status: string;
}

export interface HaagReceipt {
  modulation_id: string;
  channel_id: string;
  diamond_volume_m3: number;
  microcausality_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXIII: Seiberg-Witten Monopole Sentinel (Tab 186)
export interface SeibergWittenPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  sidechannel_leakage_rejection_db: number;
  sw_invariant_stability: number;
  spinc_charge_c: number;
  active_sw_sectors: number;
  timestamp: string;
}

export interface SeibergWittenSector {
  sector_id: string;
  sector_name: string;
  spinc_flux_rad: number;
  monopole_charge: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface SeibergWittenReceipt {
  clamp_id: string;
  sector_id: string;
  spinc_flux_rad: number;
  effective_rejection_db: number;
  sw_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXIII: Nekrasov Instanton Partition Function DAO (Tab 187)
export interface NekrasovSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_nekrasov_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  prepotential_convergence_percent: number;
  active_nekrasov_vaults: number;
  timestamp: string;
}

export interface NekrasovVault {
  vault_id: string;
  vault_name: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  prepotential_convergence: number;
  status: string;
}

export interface NekrasovReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_nekrasov_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LXII States: Vafa-Witten S-Duality DAO (Tab 184)
  const [vafaWittenSummary] = useState<VafaWittenSummary | null>(null);
  const [vafaWittenVaults] = useState<VafaWittenVault[]>([]);
  const [stakingVafaWitten, setStakingVafaWitten] = useState<boolean>(false);
  const [vafaWittenReceipt, setVafaWittenReceipt] = useState<VafaWittenReceipt | null>(null);"""

new_states = """  // Phase LXII States: Vafa-Witten S-Duality DAO (Tab 184)
  const [vafaWittenSummary] = useState<VafaWittenSummary | null>(null);
  const [vafaWittenVaults] = useState<VafaWittenVault[]>([]);
  const [stakingVafaWitten, setStakingVafaWitten] = useState<boolean>(false);
  const [vafaWittenReceipt, setVafaWittenReceipt] = useState<VafaWittenReceipt | null>(null);

  // Phase LXIII States: Haag-Kastler Net Bus (Tab 185)
  const [haagTelemetry] = useState<HaagTelemetry | null>(null);
  const [haagChannels] = useState<HaagChannel[]>([]);
  const [modulatingHaag, setModulatingHaag] = useState<boolean>(false);
  const [haagReceipt, setHaagReceipt] = useState<HaagReceipt | null>(null);

  // Phase LXIII States: Seiberg-Witten Sentinel (Tab 186)
  const [swPosture] = useState<SeibergWittenPosture | null>(null);
  const [swSectors] = useState<SeibergWittenSector[]>([]);
  const [clampingSw, setClampingSw] = useState<boolean>(false);
  const [swReceipt, setSwReceipt] = useState<SeibergWittenReceipt | null>(null);

  // Phase LXIII States: Nekrasov Instanton DAO (Tab 187)
  const [nekrasovSummary] = useState<NekrasovSummary | null>(null);
  const [nekrasovVaults] = useState<NekrasovVault[]>([]);
  const [stakingNekrasov, setStakingNekrasov] = useState<boolean>(false);
  const [nekrasovReceipt, setNekrasovReceipt] = useState<NekrasovReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake Vafa-Witten S-Duality Capital (Tab 184)
  const handleStakeVafaWitten = async (vaultId: string = "VAFA-WITTEN-CORE-ALPHA", volume: number = 50.0) => {
    setStakingVafaWitten(true);
    try {
      const res = await fetch("/api/finance/vafa-witten-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: VafaWittenReceipt = await res.json();
        setVafaWittenReceipt(data);
      }
    } catch (err) {
      console.error("Vafa-Witten S-Duality capital stake failed", err);
    } finally {
      setStakingVafaWitten(false);
    }
  };"""

new_handlers = """  // Action: Stake Vafa-Witten S-Duality Capital (Tab 184)
  const handleStakeVafaWitten = async (vaultId: string = "VAFA-WITTEN-CORE-ALPHA", volume: number = 50.0) => {
    setStakingVafaWitten(true);
    try {
      const res = await fetch("/api/finance/vafa-witten-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: VafaWittenReceipt = await res.json();
        setVafaWittenReceipt(data);
      }
    } catch (err) {
      console.error("Vafa-Witten S-Duality capital stake failed", err);
    } finally {
      setStakingVafaWitten(false);
    }
  };

  // Action: Modulate Haag-Kastler Channel (Tab 185)
  const handleModulateHaag = async (channelId: string = "HAAG-CAUSAL-DIAMOND-ALPHA", volume: number = 0.0125) => {
    setModulatingHaag(true);
    try {
      const res = await fetch("/api/infrastructure/haag-kastler-bus/modulate-haag", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, diamond_volume_m3: volume }),
      });
      if (res.ok) {
        const data: HaagReceipt = await res.json();
        setHaagReceipt(data);
      }
    } catch (err) {
      console.error("Haag-Kastler modulation failed", err);
    } finally {
      setModulatingHaag(false);
    }
  };

  // Action: Clamp Seiberg-Witten Monopole (Tab 186)
  const handleClampSw = async (sectorId: string = "SEIBERG-WITTEN-CORE-ALPHA", flux: number = 1.5708) => {
    setClampingSw(true);
    try {
      const res = await fetch("/api/security/seiberg-witten-sentinel/clamp-monopole", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, spinc_flux_rad: flux }),
      });
      if (res.ok) {
        const data: SeibergWittenReceipt = await res.json();
        setSwReceipt(data);
      }
    } catch (err) {
      console.error("Seiberg-Witten clamping failed", err);
    } finally {
      setClampingSw(false);
    }
  };

  // Action: Stake Nekrasov Instanton Capital (Tab 187)
  const handleStakeNekrasov = async (vaultId: string = "NEKRASOV-OMEGA-CORE-ALPHA", volume: number = 50.0) => {
    setStakingNekrasov(true);
    try {
      const res = await fetch("/api/finance/nekrasov-instanton-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: NekrasovReceipt = await res.json();
        setNekrasovReceipt(data);
      }
    } catch (err) {
      console.error("Nekrasov Instanton capital stake failed", err);
    } finally {
      setStakingNekrasov(false);
    }
  };"""

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="vafa-witten-tab"
          onClick={() => setActiveTab("vafa_witten_partition_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "vafa_witten_partition_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Vafa-Witten DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="vafa-witten-tab"
          onClick={() => setActiveTab("vafa_witten_partition_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "vafa_witten_partition_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Vafa-Witten DAO
        </button>

        <button
          type="button"
          data-testid="haag-kastler-tab"
          onClick={() => setActiveTab("haag_kastler_net_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "haag_kastler_net_bus"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Haag-Kastler Net Bus
        </button>

        <button
          type="button"
          data-testid="seiberg-witten-tab"
          onClick={() => setActiveTab("seiberg_witten_monopole_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "seiberg_witten_monopole_sentinel"
              ? "border-red-400 text-red-400 bg-red-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-red-400" />
          Seiberg-Witten Sentinel
        </button>

        <button
          type="button"
          data-testid="nekrasov-instanton-tab"
          onClick={() => setActiveTab("nekrasov_instanton_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "nekrasov_instanton_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Nekrasov Instanton DAO
        </button>"""

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 185, 186, 187)
panel_closing = """        </div>
      )}

    </div>
  );
}"""

panels_185_186_187 = """        </div>
      )}

      {/* TAB 185: Haag-Kastler Axiomatic AQFT Net Bus */}
      {activeTab === "haag_kastler_net_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900/40 to-blue-950/30 border border-sky-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                  Directive 185 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-sky-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-sky-400 animate-pulse" />
                  HAAG_KASTLER_BUS_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-sky-400" />
                Haag-Kastler Axiomatic Algebraic Quantum Field Theory Net Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Local von Neumann observable algebras on causal diamonds with split property and microcausality, routing 6,200.0 Pbps throughput with zero superluminal leakage.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-haag-btn"
              onClick={() => handleModulateHaag()}
              disabled={modulatingHaag}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white shadow-lg shadow-sky-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingHaag ? "Modulating..." : "Modulate Haag Net"}
            </button>
          </div>

          {/* Receipt Banner */}
          {haagReceipt && (
            <div data-testid="haag-kastler-receipt" className="p-4 rounded-xl bg-sky-950/40 border border-sky-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400" />
                <span className="text-xs font-mono text-sky-200">
                  Haag-Kastler Modulated: <strong className="text-white">{haagReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{haagReceipt.channel_id}</strong> | Diamond Volume: <strong className="text-sky-300">{haagReceipt.diamond_volume_m3} m³</strong> | Microcausality: <strong className="text-emerald-300">{haagReceipt.microcausality_fidelity}</strong> | Status: <strong className="text-sky-300">{haagReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-sky-400/80">{haagReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-sky-400 mt-1 font-mono">{haagTelemetry?.bus_id || "HAAG-KASTLER-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{haagTelemetry?.optical_bus_throughput_pbps || 6200.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Causal Split Gap</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{haagTelemetry?.causal_split_gap_gev || 1.25} GeV</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Microcausality Fidelity</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-sky-400" />
              Haag-Kastler Causal Diamond Observable Algebras
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Channel Name</th>
                    <th className="py-2.5 px-3">Diamond Volume</th>
                    <th className="py-2.5 px-3">Algebra Type</th>
                    <th className="py-2.5 px-3">Throughput</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(haagChannels.length > 0 ? haagChannels : [
                    { channel_id: "HAAG-CAUSAL-DIAMOND-ALPHA", channel_name: "Double Cone Causal Diamond Waveguide", diamond_volume_m3: 0.0125, algebra_type: "TYPE_III_1_FACTOR", channel_throughput_pbps: 1550.0, split_property_ratio: 1.0, status: "MICROCAUSALITY_ENFORCED" },
                    { channel_id: "VON-NEUMANN-ALGEBRA-BETA", channel_name: "Local Observable Hyperfinite Factor", diamond_volume_m3: 0.025, algebra_type: "TYPE_III_1_FACTOR", channel_throughput_pbps: 1550.0, split_property_ratio: 1.0, status: "HAAG_DUALITY_ACTIVE" },
                    { channel_id: "SPLIT-INCLUSION-GAMMA", channel_name: "Type I Factor Product State Bridge", diamond_volume_m3: 0.0375, algebra_type: "TYPE_I_FACTOR_SPLIT", channel_throughput_pbps: 1550.0, split_property_ratio: 1.0, status: "STATISTICAL_INDEPENDENCE_SECURED" },
                    { channel_id: "BISOGNANO-WICHMANN-DELTA", channel_name: "Modular Wedge Reeh-Schlieder Channel", diamond_volume_m3: 0.05, algebra_type: "MODULAR_WEDGE_FACTOR", channel_throughput_pbps: 1550.0, split_property_ratio: 1.0, status: "MODULAR_BOOST_OPTIMAL" },
                  ]).map((ch) => (
                    <tr key={ch.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ch.channel_id}</td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{ch.channel_name}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{ch.diamond_volume_m3} m³</td>
                      <td className="py-3 px-3 text-sky-300 font-bold">{ch.algebra_type}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{ch.channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/20">
                          {ch.status}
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

      {/* TAB 186: Seiberg-Witten Monopole Invariant Sentinel */}
      {activeTab === "seiberg_witten_monopole_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-red-950/40 via-slate-900/40 to-rose-950/30 border border-red-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-red-500/10 text-red-400 border border-red-500/30">
                  Directive 186 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-red-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-red-400 animate-pulse" />
                  SEIBERG_WITTEN_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-red-400" />
                Seiberg-Witten Monopole Invariant Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spin-c Dirac spinor equations and self-dual U(1) curvature on smooth 4-manifolds, rejecting exotic homeomorphisms at -164.0 dB with 99.9999999999% SW invariant stability.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-monopole-btn"
              onClick={() => handleClampSw()}
              disabled={clampingSw}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-red-500 to-rose-600 hover:from-red-400 hover:to-rose-500 text-white shadow-lg shadow-red-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingSw ? "Clamping..." : "Clamp Seiberg-Witten Monopole"}
            </button>
          </div>

          {/* Receipt Banner */}
          {swReceipt && (
            <div data-testid="seiberg-witten-receipt" className="p-4 rounded-xl bg-red-950/40 border border-red-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-red-400" />
                <span className="text-xs font-mono text-red-200">
                  Seiberg-Witten Monopole Clamped: <strong className="text-white">{swReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{swReceipt.sector_id}</strong> | Spin-c Flux: <strong className="text-red-300">{swReceipt.spinc_flux_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{swReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{swReceipt.sw_stability}</strong> | Status: <strong className="text-red-300">{swReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-red-400/80">{swReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-red-400 mt-1 font-mono">{swPosture?.sentinel_id || "SEIBERG-WITTEN-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Spin-c Charge (c)</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">c = {swPosture?.spinc_charge_c || 1}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{swPosture?.sidechannel_leakage_rejection_db || -164.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">SW Stability</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.9999999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-red-400" />
              Seiberg-Witten Spin-c Monopole Sectors
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Spin-c Flux</th>
                    <th className="py-2.5 px-3">Monopole Charge</th>
                    <th className="py-2.5 px-3">Rejection</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(swSectors.length > 0 ? swSectors : [
                    { sector_id: "SEIBERG-WITTEN-CORE-ALPHA", sector_name: "Spin-c Monopole Moduli Space Core", spinc_flux_rad: 1.5708, monopole_charge: 1.0, sidechannel_rejection_db: -164.0, status: "MONOPOLE_EQUATION_SOLVED" },
                    { sector_id: "SPINC-DIRAC-BUNDLE-BETA", sector_name: "Positive Spinor Dirac Operator Field", spinc_flux_rad: 3.1416, monopole_charge: 1.0, sidechannel_rejection_db: -164.5, status: "DIRAC_SPINOR_LOCKED" },
                    { sector_id: "SELF-DUAL-CURVATURE-GAMMA", sector_name: "Self-Dual U(1) Curvature Shield", spinc_flux_rad: 0.7854, monopole_charge: 1.0, sidechannel_rejection_db: -165.0, status: "SELF_DUAL_CURVATURE_SEALED" },
                    { sector_id: "EXOTIC-R4-DIFFERENTIAL-DELTA", sector_name: "Exotic R4 Smooth Topology Firewall", spinc_flux_rad: 2.3562, monopole_charge: 1.0, sidechannel_rejection_db: -165.5, status: "DIFFERENTIAL_ANOMALY_BLOCKED" },
                  ]).map((sec) => (
                    <tr key={sec.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{sec.sector_id}</td>
                      <td className="py-3 px-3 text-red-300 font-sans text-[11px] font-bold">{sec.sector_name}</td>
                      <td className="py-3 px-3 text-rose-300 font-bold">{sec.spinc_flux_rad} rad</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{sec.monopole_charge}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{sec.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-red-500/10 text-red-400 border border-red-500/20">
                          {sec.status}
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

      {/* TAB 187: Nekrasov Instanton Partition Function & Omega-Background Arbitrage DAO */}
      {activeTab === "nekrasov_instanton_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/40 to-yellow-950/30 border border-amber-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 187 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  NEKRASOV_INSTANTON_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                Nekrasov Instanton Partition Function & Omega-Background Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Equivariant localization on instanton moduli spaces with Omega-deformation, staking $1,550.0Q capital with 99.99999% Seiberg-Witten prepotential limit convergence.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-nekrasov-btn"
              onClick={() => handleStakeNekrasov()}
              disabled={stakingNekrasov}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-yellow-600 hover:from-amber-400 hover:to-yellow-500 text-white shadow-lg shadow-amber-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingNekrasov ? "Staking Capital..." : "Stake Nekrasov Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {nekrasovReceipt && (
            <div data-testid="nekrasov-instanton-receipt" className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400" />
                <span className="text-xs font-mono text-amber-200">
                  Nekrasov Capital Staked: <strong className="text-white">{nekrasovReceipt.stake_id}</strong> | Vault: <strong className="text-white">{nekrasovReceipt.vault_id}</strong> | Volume: <strong className="text-white">${nekrasovReceipt.staked_volume_quadrillion_usd}Q</strong> | Total Capital: <strong className="text-amber-300">${nekrasovReceipt.total_staked_nekrasov_capital_quadrillion_usd}Q</strong> | Projected APY: <strong className="text-emerald-300">{nekrasovReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-amber-300">{nekrasovReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-amber-400/80">{nekrasovReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{nekrasovSummary?.dao_id || "NEKRASOV-INSTANTON-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${nekrasovSummary?.total_staked_nekrasov_capital_quadrillion_usd || 1550.0}Q</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Prepotential Convergence</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">{nekrasovSummary?.prepotential_convergence_percent || 99.99999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{nekrasovSummary?.projected_annualized_yield_percent || 60.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-amber-400" />
              Nekrasov Young Tableaux Sum & Prepotential DEX Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Vault Name</th>
                    <th className="py-2.5 px-3">Allocated Capital</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3">Convergence</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(nekrasovVaults.length > 0 ? nekrasovVaults : [
                    { vault_id: "NEKRASOV-OMEGA-CORE-ALPHA", vault_name: "Omega-Background Equivariant Localization Core", allocated_capital_quadrillion_usd: 500.0, projected_yield_apy_percent: 60.0, prepotential_convergence: 0.9999999, status: "STAKE_EXPANDED_NEKRASOV" },
                    { vault_id: "YOUNG-TABLEAUX-SUM-POOL", vault_name: "Colored Young Diagram Tableau Sum Pool", allocated_capital_quadrillion_usd: 380.0, projected_yield_apy_percent: 61.5, prepotential_convergence: 0.9999998, status: "YOUNG_TABLEAUX_OPTIMAL" },
                    { vault_id: "SEIBERG-WITTEN-PREPOTENTIAL-DEX", vault_name: "Seiberg-Witten Prepotential F_0 Arbitrage DEX", allocated_capital_quadrillion_usd: 350.0, projected_yield_apy_percent: 59.8, prepotential_convergence: 0.9999999, status: "PREPOTENTIAL_LIMIT_CONVERGED" },
                    { vault_id: "BLOWUP-FORMULA-VAULT", vault_name: "Nakajima-Yoshioka Blowup Formula Yield Vault", allocated_capital_quadrillion_usd: 320.0, projected_yield_apy_percent: 58.7, prepotential_convergence: 0.9999997, status: "BLOWUP_RATIO_STABLE" },
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-yellow-400 font-bold">{v.prepotential_convergence}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/20">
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

    </div>
  );
}"""

if panel_closing not in content:
    print("Error: panel_closing not found")
    exit(1)

content = content.replace(panel_closing, panels_185_186_187)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXIII!")
