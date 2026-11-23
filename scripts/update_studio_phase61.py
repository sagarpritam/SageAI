import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "laughlin_quasiparticle_bus"
    | "goldstone_wilczek_baryon_sentinel"
    | "mock_modular_black_hole_dao"
  >("cti");"""

new_tab_state = """    | "laughlin_quasiparticle_bus"
    | "goldstone_wilczek_baryon_sentinel"
    | "mock_modular_black_hole_dao"
    | "moore_read_pfaffian_bus"
    | "tknn_chern_sentinel"
    | "osv_topological_string_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface MockModularStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_mock_modular_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface MockModularStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_mock_modular_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXI: Moore-Read Pfaffian Interconnect Bus (Tab 179)
export interface MooreReadTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  filling_factor_nu: string;
  fractional_charge_e_star: number;
  optical_bus_throughput_pbps: number;
  majorana_braiding_fidelity: number;
  neutral_fermion_edge_dissipation_nw: number;
  active_pfaffian_channels: number;
  timestamp: string;
}

export interface MooreReadChannel {
  channel_id: string;
  channel_name: string;
  fractional_charge_e: number;
  majorana_phase_rad: number;
  channel_throughput_pbps: number;
  non_abelian_coherence_ratio: number;
  status: string;
}

export interface MooreReadReceipt {
  modulation_id: string;
  channel_id: string;
  majorana_phase_rad: number;
  fractional_charge_e: number;
  majorana_braiding_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXI: TKNN Chern Sentinel (Tab 180)
export interface TknnPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  first_chern_number_c1: number;
  chern_invariant_stability: number;
  sidechannel_leakage_rejection_db: number;
  active_chern_sectors: number;
  timestamp: string;
}

export interface TknnSector {
  sector_id: string;
  sector_name: string;
  first_chern_number: number;
  chern_flux_rad: number;
  berry_curvature_integral: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface TknnReceipt {
  clamp_id: string;
  sector_id: string;
  chern_flux_rad: number;
  effective_rejection_db: number;
  chern_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXI: OSV Topological String DAO (Tab 181)
export interface OsvSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_osv_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  topological_string_convergence_percent: number;
  active_osv_vaults: number;
  timestamp: string;
}

export interface OsvVault {
  vault_id: string;
  vault_name: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  topological_string_convergence: number;
  status: string;
}

export interface OsvReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_osv_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LX States: Mock Modular Form DAO (Tab 178)
  const [mockModularSummary] = useState<MockModularSummary | null>(null);
  const [mockModularVaults] = useState<MockModularVault[]>([]);
  const [stakingMockModular, setStakingMockModular] = useState<boolean>(false);
  const [mockModularReceipt, setMockModularReceipt] = useState<MockModularStakeReceipt | null>(null);"""

new_states = """  // Phase LX States: Mock Modular Form DAO (Tab 178)
  const [mockModularSummary] = useState<MockModularSummary | null>(null);
  const [mockModularVaults] = useState<MockModularVault[]>([]);
  const [stakingMockModular, setStakingMockModular] = useState<boolean>(false);
  const [mockModularReceipt, setMockModularReceipt] = useState<MockModularStakeReceipt | null>(null);

  // Phase LXI States: Moore-Read Pfaffian Interconnect Bus (Tab 179)
  const [mooreReadTelemetry] = useState<MooreReadTelemetry | null>(null);
  const [mooreReadChannels] = useState<MooreReadChannel[]>([]);
  const [modulatingMooreRead, setModulatingMooreRead] = useState<boolean>(false);
  const [mooreReadReceipt, setMooreReadReceipt] = useState<MooreReadReceipt | null>(null);

  // Phase LXI States: TKNN Chern Sentinel (Tab 180)
  const [tknnPosture] = useState<TknnPosture | null>(null);
  const [tknnSectors] = useState<TknnSector[]>([]);
  const [clampingTknnChern, setClampingTknnChern] = useState<boolean>(false);
  const [tknnReceipt, setTknnReceipt] = useState<TknnReceipt | null>(null);

  // Phase LXI States: OSV Topological String DAO (Tab 181)
  const [osvSummary] = useState<OsvSummary | null>(null);
  const [osvVaults] = useState<OsvVault[]>([]);
  const [stakingOsvString, setStakingOsvString] = useState<boolean>(false);
  const [osvReceipt, setOsvReceipt] = useState<OsvReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake Mock Modular Form Capital (Tab 178)
  const handleStakeMockModular = async (vaultId: string = "DGM-MOCK-MODULAR-CORE", volume: number = 55.0) => {
    setStakingMockModular(true);
    try {
      const res = await fetch("/api/finance/mock-modular-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: MockModularStakeReceipt = await res.json();
        setMockModularReceipt(data);
      }
    } catch (err) {
      console.error("Mock Modular capital stake failed", err);
    } finally {
      setStakingMockModular(false);
    }
  };"""

new_handlers = """  // Action: Stake Mock Modular Form Capital (Tab 178)
  const handleStakeMockModular = async (vaultId: string = "DGM-MOCK-MODULAR-CORE", volume: number = 55.0) => {
    setStakingMockModular(true);
    try {
      const res = await fetch("/api/finance/mock-modular-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: MockModularStakeReceipt = await res.json();
        setMockModularReceipt(data);
      }
    } catch (err) {
      console.error("Mock Modular capital stake failed", err);
    } finally {
      setStakingMockModular(false);
    }
  };

  // Action: Modulate Moore-Read Pfaffian Channel (Tab 179)
  const handleModulateMooreRead = async (channelId: string = "PFAFFIAN-MAJORANA-ALPHA", phase: number = 0.7854) => {
    setModulatingMooreRead(true);
    try {
      const res = await fetch("/api/infrastructure/moore-read-pfaffian/modulate-pfaffian", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, majorana_phase_rad: phase }),
      });
      if (res.ok) {
        const data: MooreReadReceipt = await res.json();
        setMooreReadReceipt(data);
      }
    } catch (err) {
      console.error("Moore-Read Pfaffian modulation failed", err);
    } finally {
      setModulatingMooreRead(false);
    }
  };

  // Action: Clamp TKNN Chern Invariant (Tab 180)
  const handleClampTknnChern = async (sectorId: string = "TKNN-FIRST-CHERN-ALPHA", flux: number = 1.5708) => {
    setClampingTknnChern(true);
    try {
      const res = await fetch("/api/security/tknn-chern-sentinel/clamp-chern", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, chern_flux_rad: flux }),
      });
      if (res.ok) {
        const data: TknnReceipt = await res.json();
        setTknnReceipt(data);
      }
    } catch (err) {
      console.error("TKNN Chern clamping failed", err);
    } finally {
      setClampingTknnChern(false);
    }
  };

  // Action: Stake OSV Topological String Capital (Tab 181)
  const handleStakeOsvString = async (vaultId: string = "OSV-PARTITION-FUNCTION-CORE", volume: number = 50.0) => {
    setStakingOsvString(true);
    try {
      const res = await fetch("/api/finance/osv-topological-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: OsvReceipt = await res.json();
        setOsvReceipt(data);
      }
    } catch (err) {
      console.error("OSV Topological String capital stake failed", err);
    } finally {
      setStakingOsvString(false);
    }
  };"""

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="mock-modular-dao-tab"
          onClick={() => setActiveTab("mock_modular_black_hole_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mock_modular_black_hole_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Mock Modular DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="mock-modular-dao-tab"
          onClick={() => setActiveTab("mock_modular_black_hole_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mock_modular_black_hole_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Mock Modular DAO
        </button>

        <button
          type="button"
          data-testid="moore-read-tab"
          onClick={() => setActiveTab("moore_read_pfaffian_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "moore_read_pfaffian_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Moore-Read Pfaffian Bus
        </button>

        <button
          type="button"
          data-testid="tknn-chern-tab"
          onClick={() => setActiveTab("tknn_chern_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tknn_chern_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          TKNN Chern Sentinel
        </button>

        <button
          type="button"
          data-testid="osv-topological-tab"
          onClick={() => setActiveTab("osv_topological_string_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "osv_topological_string_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          OSV Topological DAO
        </button>"""

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 179, 180, 181)
panel_closing = """          </div>
        </div>
      )}








    </div>
  );
}"""

panels_179_180_181 = """          </div>
        </div>
      )}

      {/* TAB 179: Moore-Read Pfaffian Non-Abelian Interconnect Bus */}
      {activeTab === "moore_read_pfaffian_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/40 to-blue-950/30 border border-cyan-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 179 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  MOORE_READ_PFAFFIAN_BUS_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-cyan-400" />
                Moore-Read Pfaffian Non-Abelian Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Propagating non-abelian Majorana zero modes with fractional charge e/4 and neutral chiral fermion edge modes, routing 5,800.0 Pbps throughput with zero quasiparticle poisoning.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-moore-read-btn"
              onClick={() => handleModulateMooreRead()}
              disabled={modulatingMooreRead}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white shadow-lg shadow-cyan-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingMooreRead ? "Modulating..." : "Modulate Moore-Read Bus"}
            </button>
          </div>

          {/* Receipt Banner */}
          {mooreReadReceipt && (
            <div data-testid="moore-read-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Moore-Read Pfaffian Modulated: <strong className="text-white">{mooreReadReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{mooreReadReceipt.channel_id}</strong> | Majorana Phase: <strong className="text-cyan-300">{mooreReadReceipt.majorana_phase_rad} rad</strong> | Charge: <strong className="text-cyan-300">e/4 ({mooreReadReceipt.fractional_charge_e})</strong> | Fidelity: <strong className="text-emerald-300">{mooreReadReceipt.majorana_braiding_fidelity}</strong> | Status: <strong className="text-cyan-300">{mooreReadReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{mooreReadReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{mooreReadTelemetry?.bus_id || "MOORE-READ-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{mooreReadTelemetry?.optical_bus_throughput_pbps || 5800.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Filling Factor (nu)</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{mooreReadTelemetry?.filling_factor_nu || "5/2"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Majorana Braiding Fidelity</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              Moore-Read Pfaffian Non-Abelian Waveguide Channels
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Channel Name</th>
                    <th className="py-2.5 px-3">Fractional Charge</th>
                    <th className="py-2.5 px-3">Majorana Phase</th>
                    <th className="py-2.5 px-3">Throughput</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(mooreReadChannels.length > 0 ? mooreReadChannels : [
                    { channel_id: "PFAFFIAN-MAJORANA-ALPHA", channel_name: "Moore-Read e/4 Pfaffian Waveguide", fractional_charge_e: 0.25, majorana_phase_rad: 0.7854, channel_throughput_pbps: 1450.0, non_abelian_coherence_ratio: 1.0, status: "MAJORANA_PHASE_TUNED" },
                    { channel_id: "NEUTRAL-FERMION-EDGE-BETA", channel_name: "Neutral Chiral Majorana Fermion Edge Mode", fractional_charge_e: 0.0, majorana_phase_rad: 1.5708, channel_throughput_pbps: 1450.0, non_abelian_coherence_ratio: 1.0, status: "CHIRAL_EDGE_ACTIVE" },
                    { channel_id: "NON-ABELIAN-BRAID-GAMMA", channel_name: "Ising Anyon Braiding Matrix Interconnect", fractional_charge_e: 0.25, majorana_phase_rad: 2.3562, channel_throughput_pbps: 1450.0, non_abelian_coherence_ratio: 1.0, status: "BRAIDING_MATRIX_OPTIMAL" },
                    { channel_id: "CHG-QUARTER-VORTEX-DELTA", channel_name: "Half-Quantum Vortex e/4 Flux Core", fractional_charge_e: 0.25, majorana_phase_rad: 3.1416, channel_throughput_pbps: 1450.0, non_abelian_coherence_ratio: 1.0, status: "HALF_QUANTUM_VORTEX_PINNED" },
                  ]).map((ch) => (
                    <tr key={ch.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ch.channel_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{ch.channel_name}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{ch.fractional_charge_e === 0 ? "Neutral (0e)" : `${ch.fractional_charge_e}e`}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{ch.majorana_phase_rad} rad</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{ch.channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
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

      {/* TAB 180: Thouless-Kohmoto-Nightingale-den Nijs (TKNN) Chern Sentinel */}
      {activeTab === "tknn_chern_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 180 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  TKNN_CHERN_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-emerald-400" />
                Thouless-Kohmoto-Nightingale-den Nijs (TKNN) Chern Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Guarding quantized Hall conductance topology via First Chern Number invariants, rejecting magnetic monopolar phase-slips with -160.0 dB attenuation and 99.99999999% stability.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-tknn-chern-btn"
              onClick={() => handleClampTknnChern()}
              disabled={clampingTknnChern}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingTknnChern ? "Clamping..." : "Clamp TKNN Chern Invariant"}
            </button>
          </div>

          {/* Receipt Banner */}
          {tknnReceipt && (
            <div data-testid="tknn-chern-receipt" className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <span className="text-xs font-mono text-emerald-200">
                  TKNN Chern Invariant Clamped: <strong className="text-white">{tknnReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{tknnReceipt.sector_id}</strong> | Flux: <strong className="text-emerald-300">{tknnReceipt.chern_flux_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{tknnReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{tknnReceipt.chern_stability}</strong> | Status: <strong className="text-emerald-300">{tknnReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-emerald-400/80">{tknnReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{tknnPosture?.sentinel_id || "TKNN-CHERN-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">First Chern Number (C1)</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">{tknnPosture?.first_chern_number_c1 || 1}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{tknnPosture?.sidechannel_leakage_rejection_db || -160.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Chern Stability</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.99999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-emerald-400" />
              TKNN Quantized Conductance Sectors
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Chern Number</th>
                    <th className="py-2.5 px-3">Chern Flux</th>
                    <th className="py-2.5 px-3">Rejection</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(tknnSectors.length > 0 ? tknnSectors : [
                    { sector_id: "TKNN-FIRST-CHERN-ALPHA", sector_name: "TKNN Quantized Hall Conductance Core", first_chern_number: 1, chern_flux_rad: 1.5708, berry_curvature_integral: 6.2832, sidechannel_rejection_db: -160.0, status: "CHERN_NUMBER_QUANTIZED" },
                    { sector_id: "BERRY-CURVATURE-FLUX-BETA", sector_name: "Berry Curvature Brillouin Zone Manifold", first_chern_number: 1, chern_flux_rad: 3.1416, berry_curvature_integral: 6.2832, sidechannel_rejection_db: -160.0, status: "BERRY_FLUX_INTEGRATED" },
                    { sector_id: "DIRAC-MONOPOLE-BUNDLE-GAMMA", sector_name: "Topological U(1) Principal Fiber Bundle", first_chern_number: 1, chern_flux_rad: 0.7854, berry_curvature_integral: 6.2832, sidechannel_rejection_db: -161.5, status: "FIBER_BUNDLE_LOCKED" },
                    { sector_id: "KUBO-CONDUCTIVITY-DELTA", sector_name: "Kubo Formula Dissipationless Hall Channel", first_chern_number: 1, chern_flux_rad: 2.3562, berry_curvature_integral: 6.2832, sidechannel_rejection_db: -162.0, status: "KUBO_CHANNEL_SHIELDED" },
                  ]).map((sec) => (
                    <tr key={sec.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{sec.sector_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{sec.sector_name}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">C1 = {sec.first_chern_number}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{sec.chern_flux_rad} rad</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{sec.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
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

      {/* TAB 181: Ooguri-Strominger-Vafa (OSV) Topological String Partition Function Arbitrage DAO */}
      {activeTab === "osv_topological_string_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-fuchsia-950/40 via-slate-900/40 to-pink-950/30 border border-fuchsia-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-fuchsia-500/10 text-fuchsia-400 border border-fuchsia-500/30">
                  Directive 181 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-fuchsia-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-fuchsia-400 animate-pulse" />
                  OSV_TOPOLOGICAL_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-fuchsia-400" />
                Ooguri-Strominger-Vafa (OSV) Topological String Partition Function Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Arbitraging 4D BPS black hole microstate degeneracies via Z_BH = |Z_top|^2 topological string partition functions, staking $1,450.0Q capital with &ge; 99.999% Calabi-Yau convergence.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-osv-string-btn"
              onClick={() => handleStakeOsvString()}
              disabled={stakingOsvString}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-fuchsia-500 to-pink-600 hover:from-fuchsia-400 hover:to-pink-500 text-white shadow-lg shadow-fuchsia-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingOsvString ? "Staking Capital..." : "Stake OSV Topological Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {osvReceipt && (
            <div data-testid="osv-topological-receipt" className="p-4 rounded-xl bg-fuchsia-950/40 border border-fuchsia-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-fuchsia-400" />
                <span className="text-xs font-mono text-fuchsia-200">
                  OSV Capital Staked: <strong className="text-white">{osvReceipt.stake_id}</strong> | Vault: <strong className="text-white">{osvReceipt.vault_id}</strong> | Volume: <strong className="text-white">${osvReceipt.staked_volume_quadrillion_usd}Q</strong> | Total Capital: <strong className="text-fuchsia-300">${osvReceipt.total_staked_osv_capital_quadrillion_usd}Q</strong> | Projected APY: <strong className="text-emerald-300">{osvReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-fuchsia-300">{osvReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-fuchsia-400/80">{osvReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-fuchsia-400 mt-1 font-mono">{osvSummary?.dao_id || "OSV-TOPOLOGICAL-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${osvSummary?.total_staked_osv_capital_quadrillion_usd || 1450.0}Q</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Topological Convergence</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">{osvSummary?.topological_string_convergence_percent || 99.999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{osvSummary?.projected_annualized_yield_percent || 56.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-fuchsia-400" />
              OSV Calabi-Yau Free Energy Yield Vaults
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
                  {(osvVaults.length > 0 ? osvVaults : [
                    { vault_id: "OSV-PARTITION-FUNCTION-CORE", vault_name: "OSV Black Hole Microstate Partition Core", allocated_capital_quadrillion_usd: 450.0, projected_yield_apy_percent: 56.0, topological_string_convergence: 0.99999, status: "STAKE_EXPANDED_OSV_STRING" },
                    { vault_id: "CALABI-YAU-FREE-ENERGY-POOL", vault_name: "Calabi-Yau Threefold Topological Free Energy Pool", allocated_capital_quadrillion_usd: 360.0, projected_yield_apy_percent: 57.5, topological_string_convergence: 0.99998, status: "FREE_ENERGY_MAXIMIZED" },
                    { vault_id: "BPS-MACROSCOPIC-DEX", vault_name: "BPS Macroscopic Attractor Black Hole DEX", allocated_capital_quadrillion_usd: 330.0, projected_yield_apy_percent: 55.8, topological_string_convergence: 0.99999, status: "BPS_ENTROPY_CONVERGED" },
                    { vault_id: "NON-PERTURBATIVE-D-BRANE-VAULT", vault_name: "Non-Perturbative D-Brane Instantonic Yield Vault", allocated_capital_quadrillion_usd: 310.0, projected_yield_apy_percent: 54.7, topological_string_convergence: 0.99997, status: "D_BRANE_INSTANTON_STABLE" },
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-fuchsia-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.topological_string_convergence}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-fuchsia-500/10 text-fuchsia-400 border border-fuchsia-500/20">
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
""" + panel_closing

if panel_closing not in content:
    print("Error: panel_closing not found")
    exit(1)

content = content.replace(panel_closing, panels_179_180_181)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXI!")
