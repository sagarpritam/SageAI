import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "spinor_bose_condensate_magnon_bus"
    | "axion_string_witten_effect_sentinel"
    | "modave_black_hole_attractor_dao"
  >("cti");"""

new_tab_state = """    | "spinor_bose_condensate_magnon_bus"
    | "axion_string_witten_effect_sentinel"
    | "modave_black_hole_attractor_dao"
    | "lieb_schultz_mattis_spinon_bus"
    | "jackiw_rebbi_soliton_sentinel"
    | "sen_entropy_microstate_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Tab buttons in navigation bar
old_tab_buttons = """        <button
          type="button"
          data-testid="modave-attractor-tab"
          onClick={() => setActiveTab("modave_black_hole_attractor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "modave_black_hole_attractor_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          Modave Attractor DAO
        </button>"""

new_tab_buttons = """        <button
          type="button"
          data-testid="modave-attractor-tab"
          onClick={() => setActiveTab("modave_black_hole_attractor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "modave_black_hole_attractor_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          Modave Attractor DAO
        </button>

        <button
          type="button"
          data-testid="lsm-spinon-tab"
          onClick={() => setActiveTab("lieb_schultz_mattis_spinon_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "lieb_schultz_mattis_spinon_bus"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          LSM Spinon Bus
        </button>

        <button
          type="button"
          data-testid="jackiw-rebbi-tab"
          onClick={() => setActiveTab("jackiw_rebbi_soliton_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "jackiw_rebbi_soliton_sentinel"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-cyan-400" />
          Jackiw-Rebbi Sentinel
        </button>

        <button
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

if old_tab_buttons not in content:
    print("Error: old_tab_buttons not found")
    exit(1)

content = content.replace(old_tab_buttons, new_tab_buttons)

# 3. Interfaces
old_interfaces_target = """export interface ModaveAttractorStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_attractor_yield_apy: number;
  central_charge_modulus: number;
  timestamp: string;
  status: string;
}"""

new_interfaces = """export interface ModaveAttractorStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_attractor_yield_apy: number;
  central_charge_modulus: number;
  timestamp: string;
  status: string;
}

// Phase LIX: LSM Spinon Interconnect Bus (Tab 173)
export interface LSMSpinonTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  spinon_fermi_velocity_m_s: number;
  topological_luttinger_parameter_k: number;
  spin_charge_separation_fidelity: number;
  fractional_excitation_fidelity: number;
  active_spinon_channels: number;
}

export interface LSMSpinonChannel {
  channel_id: string;
  channel_name: string;
  spin_quantum_number: number;
  spinon_momentum_k_rad: number;
  fermi_velocity_m_s: number;
  channel_throughput_pbps: number;
  luttinger_parameter_k: number;
  status: string;
}

export interface LSMSpinonModulationReceipt {
  modulation_id: string;
  channel_id: string;
  spinon_momentum_k_rad: number;
  adjusted_fermi_velocity_m_s: number;
  excitation_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LIX: Jackiw-Rebbi Soliton Sentinel (Tab 174)
export interface JackiwRebbiPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  spectral_asymmetry_index_eta: number;
  fractional_charge_e: number;
  fermion_zero_mode_fidelity: number;
  sidechannel_leakage_rejection_db: number;
  active_soliton_sectors: number;
}

export interface JackiwRebbiSector {
  sector_id: string;
  sector_name: string;
  fractional_charge_e: number;
  soliton_displacement_nm: number;
  spectral_index_eta: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface JackiwRebbiClampReceipt {
  clamp_id: string;
  sector_id: string;
  soliton_displacement_nm: number;
  effective_rejection_db: number;
  fermion_parity_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LIX: Sen Entropy Function DAO (Tab 175)
export interface SenEntropySummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_entropy_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  attractor_entropy_index: number;
  active_entropy_vaults: number;
}

export interface SenEntropyVault {
  vault_id: string;
  vault_name: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  attractor_depth: number;
  status: string;
}

export interface SenEntropyStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_entropy_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 4. State declarations
old_states_target = """  // Phase LVIII States: Modave Black Hole Attractor DAO (Tab 172)
  const [modaveSummary] = useState<ModaveAttractorSummary | null>(null);
  const [modaveVaults] = useState<ModaveAttractorVault[]>([]);
  const [stakingModaveAttractor, setStakingModaveAttractor] = useState<boolean>(false);
  const [modaveReceipt, setModaveReceipt] = useState<ModaveAttractorStakeReceipt | null>(null);"""

new_states = """  // Phase LVIII States: Modave Black Hole Attractor DAO (Tab 172)
  const [modaveSummary] = useState<ModaveAttractorSummary | null>(null);
  const [modaveVaults] = useState<ModaveAttractorVault[]>([]);
  const [stakingModaveAttractor, setStakingModaveAttractor] = useState<boolean>(false);
  const [modaveReceipt, setModaveReceipt] = useState<ModaveAttractorStakeReceipt | null>(null);

  // Phase LIX States: LSM Spinon Bus (Tab 173)
  const [lsmSpinonTelemetry] = useState<LSMSpinonTelemetry | null>(null);
  const [lsmSpinonChannels] = useState<LSMSpinonChannel[]>([]);
  const [modulatingLsmSpinon, setModulatingLsmSpinon] = useState<boolean>(false);
  const [lsmSpinonReceipt, setLsmSpinonReceipt] = useState<LSMSpinonModulationReceipt | null>(null);

  // Phase LIX States: Jackiw-Rebbi Soliton Sentinel (Tab 174)
  const [jackiwPosture] = useState<JackiwRebbiPosture | null>(null);
  const [jackiwSectors] = useState<JackiwRebbiSector[]>([]);
  const [clampingJackiwSoliton, setClampingJackiwSoliton] = useState<boolean>(false);
  const [jackiwReceipt, setJackiwReceipt] = useState<JackiwRebbiClampReceipt | null>(null);

  // Phase LIX States: Sen Entropy Function DAO (Tab 175)
  const [senEntropySummary] = useState<SenEntropySummary | null>(null);
  const [senEntropyVaults] = useState<SenEntropyVault[]>([]);
  const [stakingSenEntropy, setStakingSenEntropy] = useState<boolean>(false);
  const [senEntropyReceipt, setSenEntropyReceipt] = useState<SenEntropyStakeReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 5. Handler functions
old_handlers_target = """  // Action: Stake Modave Black Hole Attractor Capital (Tab 172)
  const handleStakeModaveAttractor = async (vaultId: string = "FKS-CENTRAL-CHARGE-CORE", stakeQuadrillion: number = 85.0) => {
    setStakingModaveAttractor(true);
    try {
      const res = await fetch("/api/finance/modave-attractor-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: ModaveAttractorStakeReceipt = await res.json();
        setModaveReceipt(data);
      }
    } catch (err) {
      console.error("Modave black hole attractor staking failed", err);
    } finally {
      setStakingModaveAttractor(false);
    }
  };"""

new_handlers = """  // Action: Stake Modave Black Hole Attractor Capital (Tab 172)
  const handleStakeModaveAttractor = async (vaultId: string = "FKS-CENTRAL-CHARGE-CORE", stakeQuadrillion: number = 85.0) => {
    setStakingModaveAttractor(true);
    try {
      const res = await fetch("/api/finance/modave-attractor-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: ModaveAttractorStakeReceipt = await res.json();
        setModaveReceipt(data);
      }
    } catch (err) {
      console.error("Modave black hole attractor staking failed", err);
    } finally {
      setStakingModaveAttractor(false);
    }
  };

  // Action: Modulate LSM Spinon Excitation (Tab 173)
  const handleModulateLsmSpinon = async (channelId: string = "LSM-SPINON-EXCITATION-ALPHA", momentum: number = 1.5708) => {
    setModulatingLsmSpinon(true);
    try {
      const res = await fetch("/api/infrastructure/lsm-spinon-bus/modulate-spinon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, spinon_momentum_k_rad: momentum }),
      });
      if (res.ok) {
        const data: LSMSpinonModulationReceipt = await res.json();
        setLsmSpinonReceipt(data);
      }
    } catch (err) {
      console.error("LSM Spinon modulation failed", err);
    } finally {
      setModulatingLsmSpinon(false);
    }
  };

  // Action: Clamp Jackiw-Rebbi Soliton (Tab 174)
  const handleClampJackiwSoliton = async (sectorId: string = "JACKIW-REBBI-ZERO-MODE-ALPHA", displacement: number = 0.05) => {
    setClampingJackiwSoliton(true);
    try {
      const res = await fetch("/api/security/jackiw-rebbi-sentinel/clamp-soliton", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, soliton_displacement_nm: displacement }),
      });
      if (res.ok) {
        const data: JackiwRebbiClampReceipt = await res.json();
        setJackiwReceipt(data);
      }
    } catch (err) {
      console.error("Jackiw-Rebbi soliton clamp failed", err);
    } finally {
      setClampingJackiwSoliton(false);
    }
  };

  // Action: Stake Sen Quantum Entropy Capital (Tab 175)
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

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 6. Tab panels at the end of the file
old_jsx_tail = """                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-fuchsia-300 font-sans text-[11px] font-bold">{v.attractor_vault}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{v.central_charge_modulus}</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.accrued_attractor_yield_apy}%</td>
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








    </div>
  );
}"""

new_jsx_tail = """                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-fuchsia-300 font-sans text-[11px] font-bold">{v.attractor_vault}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{v.central_charge_modulus}</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.accrued_attractor_yield_apy}%</td>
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

      {/* TAB 173: Lieb-Schultz-Mattis Fractionalized Spinon Interconnect Bus */}
      {activeTab === "lieb_schultz_mattis_spinon_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 173 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  LSM_SPINON_BUS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-emerald-400" />
                Lieb-Schultz-Mattis Fractionalized Spinon Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                1D/2D quantum antiferromagnetic spin chains with Lieb-Schultz-Mattis topological obstructions, spinon fractional excitation modes, and optical routing operating at 5,400.0 Pbps throughput with zero spin-charge separation decoherence.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-lsm-spinon-btn"
              onClick={() => handleModulateLsmSpinon()}
              disabled={modulatingLsmSpinon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingLsmSpinon ? "Modulating Spinon..." : "Modulate LSM Spinon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {lsmSpinonReceipt && (
            <div data-testid="lsm-spinon-receipt" className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <span className="text-xs font-mono text-emerald-200">
                  Spinon Mode Modulated: <strong className="text-white">{lsmSpinonReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{lsmSpinonReceipt.channel_id}</strong> | Momentum: <strong className="text-white">{lsmSpinonReceipt.spinon_momentum_k_rad} rad</strong> | Fermi Velocity: <strong className="text-emerald-300">{lsmSpinonReceipt.adjusted_fermi_velocity_m_s} m/s</strong> | Status: <strong className="text-emerald-300">{lsmSpinonReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-emerald-400/80">{lsmSpinonReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{lsmSpinonTelemetry?.bus_id || "LSM-SPINON-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Fermi Velocity</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">{lsmSpinonTelemetry?.spinon_fermi_velocity_m_s || 1420000.0} m/s</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Spin-Charge Fidelity</span>
              <p className="text-lg font-bold text-emerald-300 mt-1 font-mono">{lsmSpinonTelemetry?.spin_charge_separation_fidelity ? (lsmSpinonTelemetry.spin_charge_separation_fidelity * 100).toFixed(6) : "99.999990"}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-teal-300 mt-1 font-mono">{lsmSpinonTelemetry?.optical_bus_throughput_pbps || 5400.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-emerald-400" />
              LSM Spinon Channels &amp; Fractionalized Excitation Modes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Channel Name</th>
                    <th className="py-2.5 px-3">Spin Quantum</th>
                    <th className="py-2.5 px-3">Momentum k</th>
                    <th className="py-2.5 px-3">Throughput</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(lsmSpinonChannels.length > 0 ? lsmSpinonChannels : [
                    { channel_id: "LSM-SPINON-EXCITATION-ALPHA", channel_name: "LSM Fractionalized Spinon Chain Mode", spin_quantum_number: 0.5, spinon_momentum_k_rad: 1.5708, channel_throughput_pbps: 1350.0, status: "FRACTIONAL_SPINON_PROPAGATING" },
                    { channel_id: "HOLON-SPINON-SEPARATION-BETA", channel_name: "Spin-Charge Separation Waveguide Mode", spin_quantum_number: 0.5, spinon_momentum_k_rad: 3.1416, channel_throughput_pbps: 1350.0, status: "SPIN_CHARGE_DECOUPLED" },
                    { channel_id: "TOPOLOGICAL-ENTANGLEMENT-GAMMA", channel_name: "Entanglement Entropy Gapless Branch", spin_quantum_number: 0.5, spinon_momentum_k_rad: 0.7854, channel_throughput_pbps: 1350.0, status: "GAPLESS_ENTANGLEMENT_BRANCH" },
                    { channel_id: "DIMERIZED-VALENCE-BOND-DELTA", channel_name: "Valence Bond Solid (VBS) Resonating Core", spin_quantum_number: 0.5, spinon_momentum_k_rad: 2.3562, channel_throughput_pbps: 1350.0, status: "RESONATING_VBS_LOCKED" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{c.channel_name}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{c.spin_quantum_number} hbar</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{c.spinon_momentum_k_rad} rad</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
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

      {/* TAB 174: Jackiw-Rebbi Soliton Fermion Fractionalization Sentinel */}
      {activeTab === "jackiw_rebbi_soliton_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/40 to-blue-950/30 border border-cyan-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 174 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  JACKIW_REBBI_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-cyan-400" />
                Jackiw-Rebbi Soliton Fermion Fractionalization Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Relativistic fermion zero mode charge fractionalization (Q = +/- 1/2 e) across soliton-antisoliton domain boundaries, rejecting quantum tunneling spoofing attacks with -156.0 dB spectral attenuation.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-jackiw-soliton-btn"
              onClick={() => handleClampJackiwSoliton()}
              disabled={clampingJackiwSoliton}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white shadow-lg shadow-cyan-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingJackiwSoliton ? "Clamping Soliton..." : "Clamp Jackiw Soliton"}
            </button>
          </div>

          {/* Receipt Banner */}
          {jackiwReceipt && (
            <div data-testid="jackiw-rebbi-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Jackiw-Rebbi Soliton Clamped: <strong className="text-white">{jackiwReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{jackiwReceipt.sector_id}</strong> | Displacement: <strong className="text-white">{jackiwReceipt.soliton_displacement_nm} nm</strong> | Rejection: <strong className="text-cyan-300">{jackiwReceipt.effective_rejection_db} dB</strong> | Status: <strong className="text-cyan-300">{jackiwReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{jackiwReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{jackiwPosture?.sentinel_id || "JACKIW-REBBI-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Fractional Charge</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{jackiwPosture?.fractional_charge_e || 0.5} e</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{jackiwPosture?.sidechannel_leakage_rejection_db || -156.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Active Soliton Sectors</span>
              <p className="text-lg font-bold text-cyan-300 mt-1 font-mono">{jackiwPosture?.active_soliton_sectors || 4}</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-cyan-400" />
              Jackiw-Rebbi Soliton Sectors &amp; Fractional Zero Modes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Fractional Charge</th>
                    <th className="py-2.5 px-3">Displacement</th>
                    <th className="py-2.5 px-3">Rejection</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(jackiwSectors.length > 0 ? jackiwSectors : [
                    { sector_id: "JACKIW-REBBI-ZERO-MODE-ALPHA", sector_name: "Dirac Fermion Midgap Zero Mode", fractional_charge_e: 0.500, soliton_displacement_nm: 0.05, sidechannel_rejection_db: -156.5, status: "MIDGAP_ZERO_MODE_SEALED" },
                    { sector_id: "SOLITON-ANTISOLITON-BOUNDARY-BETA", sector_name: "Polyacetylene Kink Domain Wall", fractional_charge_e: -0.500, soliton_displacement_nm: 0.12, sidechannel_rejection_db: -156.0, status: "DOMAIN_WALL_BOUND" },
                    { sector_id: "TOPOLOGICAL-INDEX-GAMMA", sector_name: "Atiyah-Patodi-Singer Spectral Boundary", fractional_charge_e: 0.500, soliton_displacement_nm: 0.08, sidechannel_rejection_db: -157.2, status: "SPECTRAL_ASYMMETRY_LOCKED" },
                    { sector_id: "CHIRAL-CONDENSATE-SEAL-DELTA", sector_name: "Yukawa Mass Inversion Chiral Seal", fractional_charge_e: 0.000, soliton_displacement_nm: 0.02, sidechannel_rejection_db: -158.0, status: "YUKAWA_INVERSION_CLAMPED" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{s.sector_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{s.fractional_charge_e} e</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{s.soliton_displacement_nm} nm</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{s.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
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

      {/* TAB 175: Ashoke Sen Quantum Entropy Function Extremal Microstate Arbitrage DAO */}
      {activeTab === "sen_entropy_microstate_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/40 to-yellow-950/30 border border-amber-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 175 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  SEN_ENTROPY_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                Ashoke Sen Quantum Entropy Function Extremal Microstate Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Ashoke Sen quantum entropy function on near-horizon AdS2 x S2 geometries, computing exact non-perturbative microstate indices and deploying $1,350.0Q USD across 4 entropy yield vaults at 52.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-sen-entropy-btn"
              onClick={() => handleStakeSenEntropy()}
              disabled={stakingSenEntropy}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-yellow-600 hover:from-amber-400 hover:to-yellow-500 text-white shadow-lg shadow-amber-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Coins className="w-4 h-4 text-white" />
              {stakingSenEntropy ? "Staking Capital..." : "Stake Entropy Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {senEntropyReceipt && (
            <div data-testid="sen-entropy-receipt" className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400" />
                <span className="text-xs font-mono text-amber-200">
                  Entropy Capital Staked: <strong className="text-white">{senEntropyReceipt.stake_id}</strong> | Vault: <strong className="text-white">{senEntropyReceipt.vault_id}</strong> | Volume: <strong className="text-white">${senEntropyReceipt.staked_volume_quadrillion_usd}Q</strong> | Total Capital: <strong className="text-amber-300">${senEntropyReceipt.total_staked_entropy_capital_quadrillion_usd}Q</strong> | Projected APY: <strong className="text-emerald-300">{senEntropyReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-amber-300">{senEntropyReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-amber-400/80">{senEntropyReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{senEntropySummary?.dao_id || "SEN-ENTROPY-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${senEntropySummary?.total_staked_entropy_capital_quadrillion_usd || 1350.0}Q</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Attractor Entropy Index</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">{senEntropySummary?.attractor_entropy_index || 0.99999}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{senEntropySummary?.projected_annualized_yield_percent || 52.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-amber-400" />
              Quantum Horizon Entropy Vaults &amp; Microstate Counting Pools
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Vault Name</th>
                    <th className="py-2.5 px-3">Allocated Capital</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3">Attractor Depth</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(senEntropyVaults.length > 0 ? senEntropyVaults : [
                    { vault_id: "SEN-ENTROPY-FUNCTION-CORE", vault_name: "Sen Quantum Horizon Legendre Transform Core", allocated_capital_quadrillion_usd: 360.0, projected_yield_apy_percent: 52.0, attractor_depth: 0.99999, status: "LEGENDRE_TRANSFORM_OPTIMIZED" },
                    { vault_id: "ADS2-NEAR-HORIZON-POOL", vault_name: "AdS2 x S2 Enhanced Supergravity Pool", allocated_capital_quadrillion_usd: 340.0, projected_yield_apy_percent: 53.5, attractor_depth: 0.99998, status: "ADS2_SUPERGRAVITY_ACTIVE" },
                    { vault_id: "NON-PERTURBATIVE-MICROSTATE-DEX", vault_name: "Rademacher Series Microstate Counting DEX", allocated_capital_quadrillion_usd: 330.0, projected_yield_apy_percent: 51.8, attractor_depth: 0.99999, status: "MICROSTATES_INDEXED" },
                    { vault_id: "MACROSCOPIC-ATTRACTOR-YIELD-VAULT", vault_name: "Wald Noether Charge Macroscopic Yield Vault", allocated_capital_quadrillion_usd: 320.0, projected_yield_apy_percent: 50.7, attractor_depth: 0.99997, status: "WALD_CHARGE_MAXIMIZED" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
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

if old_jsx_tail not in content:
    print("Error: old_jsx_tail not found")
    exit(1)

content = content.replace(old_jsx_tail, new_jsx_tail)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully injected Phase LIX into {studio_path}!")
