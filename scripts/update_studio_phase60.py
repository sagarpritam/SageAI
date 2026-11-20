import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "lieb_schultz_mattis_spinon_bus"
    | "jackiw_rebbi_soliton_sentinel"
    | "sen_entropy_microstate_dao"
  >("cti");"""

new_tab_state = """    | "lieb_schultz_mattis_spinon_bus"
    | "jackiw_rebbi_soliton_sentinel"
    | "sen_entropy_microstate_dao"
    | "laughlin_quasiparticle_bus"
    | "goldstone_wilczek_baryon_sentinel"
    | "mock_modular_black_hole_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Tab buttons in navigation bar
old_tab_buttons = """        <button
          type="button"
          data-testid="sen-entropy-tab"
          onClick={() => setActiveTab("sen_entropy_microstate_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sen_entropy_microstate_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Sen Entropy DAO
        </button>"""

new_tab_buttons = """        <button
          type="button"
          data-testid="sen-entropy-tab"
          onClick={() => setActiveTab("sen_entropy_microstate_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sen_entropy_microstate_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Sen Entropy DAO
        </button>

        <button
          type="button"
          data-testid="laughlin-anyonic-bus-tab"
          onClick={() => setActiveTab("laughlin_quasiparticle_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "laughlin_quasiparticle_bus"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Laughlin Quasiparticle Bus
        </button>

        <button
          type="button"
          data-testid="goldstone-wilczek-tab"
          onClick={() => setActiveTab("goldstone_wilczek_baryon_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "goldstone_wilczek_baryon_sentinel"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-rose-400" />
          Goldstone-Wilczek Sentinel
        </button>

        <button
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

if old_tab_buttons not in content:
    print("Error: old_tab_buttons not found")
    exit(1)

content = content.replace(old_tab_buttons, new_tab_buttons)

# 3. Interfaces
old_interfaces_target = """export interface SenEntropyStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_entropy_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface SenEntropyStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_entropy_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LX: Laughlin Quasiparticle Anyonic Bus (Tab 176)
export interface LaughlinQuasiparticleTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  filling_factor_nu: string;
  fractional_charge_e_star: number;
  optical_bus_throughput_pbps: number;
  anyon_braiding_fidelity: number;
  thermal_hall_dissipation_nw: number;
  active_laughlin_channels: number;
}

export interface LaughlinQuasiparticleChannel {
  channel_id: string;
  channel_name: string;
  fractional_charge_e: number;
  braiding_phase_rad: number;
  channel_throughput_pbps: number;
  thermal_conductance_ratio: number;
  status: string;
}

export interface LaughlinQuasiparticleModulationReceipt {
  modulation_id: string;
  channel_id: string;
  braiding_phase_rad: number;
  fractional_charge_e: number;
  braiding_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LX: Goldstone-Wilczek Fractional Baryon Sentinel (Tab 177)
export interface GoldstoneWilczekPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  baryon_number_conservation_fidelity: number;
  sidechannel_leakage_rejection_db: number;
  active_baryon_sectors: number;
}

export interface GoldstoneWilczekSector {
  sector_id: string;
  sector_name: string;
  fractional_baryon_number_b: number;
  chiral_angle_rad: number;
  bag_radius_fm: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface GoldstoneWilczekClampReceipt {
  clamp_id: string;
  sector_id: string;
  chiral_angle_rad: number;
  effective_rejection_db: number;
  baryon_conservation_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LX: Dabholkar-Gopakumar-Murthy Mock Modular DAO (Tab 178)
export interface MockModularSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_mock_modular_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  mock_shadow_convergence_percent: number;
  active_mock_modular_vaults: number;
}

export interface MockModularVault {
  vault_id: string;
  vault_name: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  mock_shadow_convergence: number;
  status: string;
}

export interface MockModularStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_mock_modular_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 4. State declarations
old_states_target = """  // Phase LIX States: Sen Entropy Function DAO (Tab 175)
  const [senEntropySummary] = useState<SenEntropySummary | null>(null);
  const [senEntropyVaults] = useState<SenEntropyVault[]>([]);
  const [stakingSenEntropy, setStakingSenEntropy] = useState<boolean>(false);
  const [senEntropyReceipt, setSenEntropyReceipt] = useState<SenEntropyStakeReceipt | null>(null);"""

new_states = """  // Phase LIX States: Sen Entropy Function DAO (Tab 175)
  const [senEntropySummary] = useState<SenEntropySummary | null>(null);
  const [senEntropyVaults] = useState<SenEntropyVault[]>([]);
  const [stakingSenEntropy, setStakingSenEntropy] = useState<boolean>(false);
  const [senEntropyReceipt, setSenEntropyReceipt] = useState<SenEntropyStakeReceipt | null>(null);

  // Phase LX States: Laughlin Quasiparticle Bus (Tab 176)
  const [laughlinTelemetry] = useState<LaughlinQuasiparticleTelemetry | null>(null);
  const [laughlinChannels] = useState<LaughlinQuasiparticleChannel[]>([]);
  const [modulatingLaughlinAnyon, setModulatingLaughlinAnyon] = useState<boolean>(false);
  const [laughlinReceipt, setLaughlinReceipt] = useState<LaughlinQuasiparticleModulationReceipt | null>(null);

  // Phase LX States: Goldstone-Wilczek Baryon Sentinel (Tab 177)
  const [gwPosture] = useState<GoldstoneWilczekPosture | null>(null);
  const [gwSectors] = useState<GoldstoneWilczekSector[]>([]);
  const [clampingGwBaryon, setClampingGwBaryon] = useState<boolean>(false);
  const [gwReceipt, setGwReceipt] = useState<GoldstoneWilczekClampReceipt | null>(null);

  // Phase LX States: Mock Modular Form DAO (Tab 178)
  const [mockModularSummary] = useState<MockModularSummary | null>(null);
  const [mockModularVaults] = useState<MockModularVault[]>([]);
  const [stakingMockModular, setStakingMockModular] = useState<boolean>(false);
  const [mockModularReceipt, setMockModularReceipt] = useState<MockModularStakeReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 5. Handler functions
old_handlers_target = """  // Action: Stake Sen Quantum Entropy Capital (Tab 175)
  const handleStakeSenEntropy = async (vaultId: string = "SEN-ENTROPY-FUNCTION-CORE", volume: number = 50.0) => {
    setStakingSenEntropy(true);
    try {
      const res = await fetch("/api/finance/sen-entropy-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: SenEntropyStakeReceipt = await res.json();
        setSenEntropyReceipt(data);
      }
    } catch (err) {
      console.error("Sen Entropy capital stake failed", err);
    } finally {
      setStakingSenEntropy(false);
    }
  };"""

new_handlers = """  // Action: Stake Sen Quantum Entropy Capital (Tab 175)
  const handleStakeSenEntropy = async (vaultId: string = "SEN-ENTROPY-FUNCTION-CORE", volume: number = 50.0) => {
    setStakingSenEntropy(true);
    try {
      const res = await fetch("/api/finance/sen-entropy-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: SenEntropyStakeReceipt = await res.json();
        setSenEntropyReceipt(data);
      }
    } catch (err) {
      console.error("Sen Entropy capital stake failed", err);
    } finally {
      setStakingSenEntropy(false);
    }
  };

  // Action: Modulate Laughlin Quasiparticle Anyon (Tab 176)
  const handleModulateLaughlinAnyon = async (channelId: string = "LAUGHLIN-NU-ONE-THIRD-ALPHA", phase: number = 1.0472) => {
    setModulatingLaughlinAnyon(true);
    try {
      const res = await fetch("/api/infrastructure/laughlin-quasiparticle-bus/modulate-laughlin", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, braiding_phase_rad: phase }),
      });
      if (res.ok) {
        const data: LaughlinQuasiparticleModulationReceipt = await res.json();
        setLaughlinReceipt(data);
      }
    } catch (err) {
      console.error("Laughlin anyon modulation failed", err);
    } finally {
      setModulatingLaughlinAnyon(false);
    }
  };

  // Action: Clamp Goldstone-Wilczek Fractional Baryon (Tab 177)
  const handleClampGwBaryon = async (sectorId: string = "GOLDSTONE-WILCZEK-CORE-ALPHA", chiralAngle: number = 1.5708) => {
    setClampingGwBaryon(true);
    try {
      const res = await fetch("/api/security/goldstone-wilczek-sentinel/clamp-baryon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, chiral_angle_rad: chiralAngle }),
      });
      if (res.ok) {
        const data: GoldstoneWilczekClampReceipt = await res.json();
        setGwReceipt(data);
      }
    } catch (err) {
      console.error("Goldstone-Wilczek baryon clamp failed", err);
    } finally {
      setClampingGwBaryon(false);
    }
  };

  // Action: Stake Mock Modular Form Capital (Tab 178)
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

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 6. Tab panels at the end of the file
old_jsx_tail = """                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{v.attractor_depth}</td>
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

new_jsx_tail = """                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{v.attractor_depth}</td>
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

      {/* TAB 176: Laughlin Quasiparticle Anyonic Fractionally Charged Interconnect Bus */}
      {activeTab === "laughlin_quasiparticle_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900/40 to-blue-950/30 border border-sky-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                  Directive 176 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-sky-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-sky-400 animate-pulse" />
                  LAUGHLIN_ANYON_BUS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-sky-400" />
                Laughlin Quasiparticle Anyonic Fractionally Charged Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                nu = 1/3 Fractional Quantum Hall state, braiding abelian anyons with fractional charge e* = e/3 and fractional statistics theta = pi/3, driving optical routing at 5,600.0 Pbps throughput with zero thermal Hall dissipation.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-laughlin-anyon-btn"
              onClick={() => handleModulateLaughlinAnyon()}
              disabled={modulatingLaughlinAnyon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-500 to-blue-600 hover:from-sky-400 hover:to-blue-500 text-white shadow-lg shadow-sky-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingLaughlinAnyon ? "Modulating Anyon..." : "Modulate Laughlin Anyon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {laughlinReceipt && (
            <div data-testid="laughlin-anyonic-bus-receipt" className="p-4 rounded-xl bg-sky-950/40 border border-sky-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400" />
                <span className="text-xs font-mono text-sky-200">
                  Laughlin Anyon Modulated: <strong className="text-white">{laughlinReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{laughlinReceipt.channel_id}</strong> | Braiding Phase: <strong className="text-white">{laughlinReceipt.braiding_phase_rad} rad</strong> | Fractional Charge: <strong className="text-sky-300">{laughlinReceipt.fractional_charge_e} e</strong> | Status: <strong className="text-sky-300">{laughlinReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-sky-400/80">{laughlinReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-sky-400 mt-1 font-mono">{laughlinTelemetry?.bus_id || "LAUGHLIN-ANYON-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Filling Factor</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">nu = {laughlinTelemetry?.filling_factor_nu || "1/3"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Fractional Charge</span>
              <p className="text-lg font-bold text-emerald-300 mt-1 font-mono">e* = {laughlinTelemetry?.fractional_charge_e_star || 0.333333} e</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-sky-300 mt-1 font-mono">{laughlinTelemetry?.optical_bus_throughput_pbps || 5600.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-sky-400" />
              Laughlin Quasiparticle Channels &amp; Fractional Statistics
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Channel Name</th>
                    <th className="py-2.5 px-3">Fractional Charge</th>
                    <th className="py-2.5 px-3">Braiding Phase</th>
                    <th className="py-2.5 px-3">Throughput</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(laughlinChannels.length > 0 ? laughlinChannels : [
                    { channel_id: "LAUGHLIN-NU-ONE-THIRD-ALPHA", channel_name: "Laughlin e/3 Anyon Quasiparticle Waveguide", fractional_charge_e: 0.3333, braiding_phase_rad: 1.0472, channel_throughput_pbps: 1400.0, status: "ANYONIC_CHARGE_ROUTED" },
                    { channel_id: "FRACTIONAL-STATISTICS-BETA", channel_name: "Fractional Statistical Angle Phase Shifter", fractional_charge_e: 0.3333, braiding_phase_rad: 1.0472, channel_throughput_pbps: 1400.0, status: "STATISTICAL_ANGLE_TUNED" },
                    { channel_id: "THERMAL-HALL-ZERO-GAMMA", channel_name: "Chiral Edge Mode Dissipationless Transport", fractional_charge_e: 0.3333, braiding_phase_rad: 2.0944, channel_throughput_pbps: 1400.0, status: "DISSIPATIONLESS_EDGE_ACTIVE" },
                    { channel_id: "COMPOSITE-FERMION-DELTA", channel_name: "Composite Fermion 2-Flux Vortex Core", fractional_charge_e: 0.3333, braiding_phase_rad: 3.1416, channel_throughput_pbps: 1400.0, status: "VORTEX_CORE_PINNED" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{c.channel_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.fractional_charge_e} e</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{c.braiding_phase_rad} rad</td>
                      <td className="py-3 px-3 text-sky-300 font-bold">{c.channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/20">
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

      {/* TAB 177: Goldstone-Wilczek Fractional Baryon Number Sentinel */}
      {activeTab === "goldstone_wilczek_baryon_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/40 to-pink-950/30 border border-rose-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 177 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  GOLDSTONE_WILCZEK_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-rose-400" />
                Goldstone-Wilczek Fractional Baryon Number Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Soliton-induced baryon number fractionalization in chiral bag models (B = 1/pi * (theta - 1/2 sin 2theta)), rejecting non-perturbative skyrmionic intrusions with -158.0 dB spectral attenuation.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-goldstone-wilczek-btn"
              onClick={() => handleClampGwBaryon()}
              disabled={clampingGwBaryon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-500 to-pink-600 hover:from-rose-400 hover:to-pink-500 text-white shadow-lg shadow-rose-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingGwBaryon ? "Clamping Baryon..." : "Clamp GW Baryon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {gwReceipt && (
            <div data-testid="goldstone-wilczek-receipt" className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400" />
                <span className="text-xs font-mono text-rose-200">
                  Goldstone-Wilczek Baryon Clamped: <strong className="text-white">{gwReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{gwReceipt.sector_id}</strong> | Chiral Angle: <strong className="text-white">{gwReceipt.chiral_angle_rad} rad</strong> | Rejection: <strong className="text-rose-300">{gwReceipt.effective_rejection_db} dB</strong> | Status: <strong className="text-rose-300">{gwReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-rose-400/80">{gwReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">{gwPosture?.sentinel_id || "GOLDSTONE-WILCZEK-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Conservation Fidelity</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">{gwPosture?.baryon_number_conservation_fidelity ? (gwPosture.baryon_number_conservation_fidelity * 100).toFixed(7) : "99.9999999"}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{gwPosture?.sidechannel_leakage_rejection_db || -158.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Active Baryon Sectors</span>
              <p className="text-lg font-bold text-rose-300 mt-1 font-mono">{gwPosture?.active_baryon_sectors || 4}</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-rose-400" />
              Goldstone-Wilczek Baryon Sectors &amp; Chiral Bag Bounds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Fractional Baryon B</th>
                    <th className="py-2.5 px-3">Chiral Angle</th>
                    <th className="py-2.5 px-3">Rejection</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(gwSectors.length > 0 ? gwSectors : [
                    { sector_id: "GOLDSTONE-WILCZEK-CORE-ALPHA", sector_name: "Chiral Bag Boundary Inflow", fractional_baryon_number_b: 0.500, chiral_angle_rad: 1.5708, sidechannel_rejection_db: -158.5, status: "CHIRAL_INFLOW_SEALED" },
                    { sector_id: "SKYRMION-FRACTIONAL-BETA", sector_name: "Skyrme Field Topological Winding Boundary", fractional_baryon_number_b: 1.000, chiral_angle_rad: 3.1416, sidechannel_rejection_db: -158.0, status: "SKYRMION_WINDING_BOUND" },
                    { sector_id: "AXIAL-BARYON-ANOMALY-GAMMA", sector_name: "Non-Perturbative Chiral Condensate Bag", fractional_baryon_number_b: 0.250, chiral_angle_rad: 0.7854, sidechannel_rejection_db: -159.2, status: "CONDENSATE_ANOMALY_LOCKED" },
                    { sector_id: "SPECTRAL-FLOW-BARYON-DELTA", sector_name: "Dirac Sea Spectral Shift Invariant", fractional_baryon_number_b: 0.750, chiral_angle_rad: 2.3562, sidechannel_rejection_db: -160.0, status: "SPECTRAL_SHIFT_CONFINED" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{s.sector_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{s.fractional_baryon_number_b} B</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{s.chiral_angle_rad} rad</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{s.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/20">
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

      {/* TAB 178: Dabholkar-Gopakumar-Murthy Non-Holomorphic Mock Modular Form Arbitrage DAO */}
      {activeTab === "mock_modular_black_hole_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/40 to-purple-950/30 border border-violet-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 178 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  MOCK_MODULAR_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-violet-400" />
                Dabholkar-Gopakumar-Murthy Non-Holomorphic Mock Modular Form Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Mock modular forms, Rademacher expansions, and non-holomorphic completion mu(tau) for N=4 dyonic black hole degeneracies, deploying $1,400.0Q USD across 4 mock modular yield vaults at 54.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-mock-modular-btn"
              onClick={() => handleStakeMockModular()}
              disabled={stakingMockModular}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-500 to-purple-600 hover:from-violet-400 hover:to-purple-500 text-white shadow-lg shadow-violet-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingMockModular ? "Staking Capital..." : "Stake Mock Modular Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {mockModularReceipt && (
            <div data-testid="mock-modular-dao-receipt" className="p-4 rounded-xl bg-violet-950/40 border border-violet-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400" />
                <span className="text-xs font-mono text-violet-200">
                  Mock Modular Capital Staked: <strong className="text-white">{mockModularReceipt.stake_id}</strong> | Vault: <strong className="text-white">{mockModularReceipt.vault_id}</strong> | Volume: <strong className="text-white">${mockModularReceipt.staked_volume_quadrillion_usd}Q</strong> | Total Capital: <strong className="text-violet-300">${mockModularReceipt.total_staked_mock_modular_capital_quadrillion_usd}Q</strong> | Projected APY: <strong className="text-emerald-300">{mockModularReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-violet-300">{mockModularReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-violet-400/80">{mockModularReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">{mockModularSummary?.dao_id || "MOCK-MODULAR-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${mockModularSummary?.total_staked_mock_modular_capital_quadrillion_usd || 1400.0}Q</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Shadow Convergence</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">{mockModularSummary?.mock_shadow_convergence_percent || 99.999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{mockModularSummary?.projected_annualized_yield_percent || 54.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-violet-400" />
              Mock Modular Shadow Vaults &amp; Rademacher Series DEX
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Vault Name</th>
                    <th className="py-2.5 px-3">Allocated Capital</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3">Shadow Convergence</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(mockModularVaults.length > 0 ? mockModularVaults : [
                    { vault_id: "DGM-MOCK-MODULAR-CORE", vault_name: "Dabholkar-Gopakumar-Murthy Shadow Completion Core", allocated_capital_quadrillion_usd: 380.0, projected_yield_apy_percent: 54.0, mock_shadow_convergence: 0.99999, status: "MOCK_SHADOW_COMPLETED" },
                    { vault_id: "RADEMACHER-DYON-SERIES-POOL", vault_name: "Rademacher Contour Exact Degeneracy Pool", allocated_capital_quadrillion_usd: 350.0, projected_yield_apy_percent: 55.5, mock_shadow_convergence: 0.99998, status: "RADEMACHER_SERIES_OPTIMAL" },
                    { vault_id: "APPEL-LERCH-SUM-DEX", vault_name: "Appell-Lerch Theta Function Arbitrage DEX", allocated_capital_quadrillion_usd: 340.0, projected_yield_apy_percent: 53.8, mock_shadow_convergence: 0.99999, status: "APPELL_LERCH_SUMMED" },
                    { vault_id: "NON-HOLOMORPHIC-HORIZON-VAULT", vault_name: "Non-Holomorphic Modular Shadow Yield Vault", allocated_capital_quadrillion_usd: 330.0, projected_yield_apy_percent: 52.7, mock_shadow_convergence: 0.99997, status: "HORIZON_SHADOW_MAXIMIZED" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{v.mock_shadow_convergence}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/20">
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

if old_jsx_tail not in content:
    print("Error: old_jsx_tail not found")
    exit(1)

content = content.replace(old_jsx_tail, new_jsx_tail)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully injected Phase LX into {studio_path}!")
