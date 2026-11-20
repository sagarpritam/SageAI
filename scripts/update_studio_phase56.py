import os

file_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update ActiveTab type
old_type_marker = '    | "holo_screening_entropic_gravity_dao"'
new_type_entries = """    | "holo_screening_entropic_gravity_dao"
    | "fibonacci_anyon_topological_charge_bus"
    | "kitaev_chain_majorana_parity_sentinel"
    | "ryu_takayanagi_extremal_surface_dao\""""

if old_type_marker not in content:
    raise ValueError(f"Marker '{old_type_marker}' not found in studio file!")

content = content.replace(old_type_marker, new_type_entries, 1)

# 2. Add Interfaces
interfaces_code = """
// ==========================================
// PHASE LVI INTERFACES (Directives 164-166)
// ==========================================

export interface FibonacciAnyonTelemetry {
  bus_id: string;
  fusion_algebra: string;
  optical_bus_throughput_pbps: number;
  quantum_dimension_d_tau: number;
  topological_state_fidelity_percent: number;
  status: string;
  active_fusion_channels: number;
}

export interface FibonacciAnyonChannel {
  channel_id: string;
  fusion_mode: string;
  braid_generator: string;
  quantum_dimension: number;
  optical_channel_throughput_pbps: number;
  status: string;
}

export interface FibonacciAnyonFusionReceipt {
  fusion_id: string;
  channel_id: string;
  braid_steps: number;
  quantum_dimension_d_tau: number;
  braid_fidelity_pct: number;
  optical_throughput_pbps: number;
  timestamp: string;
  status: string;
}

export interface KitaevParityPosture {
  sentinel_id: string;
  hamiltonian_model: string;
  fermion_parity_operator: string;
  sidechannel_leakage_rejection_db: number;
  topological_parity_fidelity_percent: number;
  status: string;
  active_parity_sectors: number;
}

export interface KitaevParitySector {
  sector_id: string;
  parity_sector: string;
  fermion_parity: string;
  topological_gap_mev: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface KitaevParityVerificationReceipt {
  verification_id: string;
  sector_id: string;
  test_cycles: number;
  fermion_parity: string;
  topological_gap_mev: number;
  rejection_db: number;
  timestamp: string;
  status: string;
}

export interface RtExtremalSummary {
  dao_id: string;
  holographic_entropy_formula: string;
  spacetime_geometry: string;
  total_staked_extremal_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_extremal_vaults: number;
}

export interface RtExtremalVault {
  vault_id: string;
  extremal_vault: string;
  staked_capital_quadrillion_usd: number;
  minimal_surface_area_planck_units: number;
  accrued_entanglement_yield_apy: number;
  status: string;
}

export interface RtExtremalStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_entanglement_yield_apy: number;
  minimal_surface_area_planck_units: number;
  timestamp: string;
  status: string;
}
"""

receipt_marker = "export interface HoloScreeningStakeReceipt {"
end_of_holo_interface = content.find("}", content.find(receipt_marker)) + 1
content = content[:end_of_holo_interface] + "\n" + interfaces_code + content[end_of_holo_interface:]

# 3. Add States
states_code = """
  // Phase LVI States: Fibonacci Anyon Topological Charge Bus (Tab 164)
  const [fibonacciTelemetry] = useState<FibonacciAnyonTelemetry | null>(null);
  const [fibonacciChannels] = useState<FibonacciAnyonChannel[]>([]);
  const [braidingFibonacciFusion, setBraidingFibonacciFusion] = useState<boolean>(false);
  const [fibonacciReceipt, setFibonacciReceipt] = useState<FibonacciAnyonFusionReceipt | null>(null);

  // Phase LVI States: Kitaev Chain Majorana Parity Sentinel (Tab 165)
  const [kitaevParityPosture] = useState<KitaevParityPosture | null>(null);
  const [kitaevParitySectors] = useState<KitaevParitySector[]>([]);
  const [verifyingKitaevParity, setVerifyingKitaevParity] = useState<boolean>(false);
  const [kitaevParityReceipt, setKitaevParityReceipt] = useState<KitaevParityVerificationReceipt | null>(null);

  // Phase LVI States: Ryu-Takayanagi Extremal Surface DAO (Tab 166)
  const [rtExtremalSummary] = useState<RtExtremalSummary | null>(null);
  const [rtExtremalVaults] = useState<RtExtremalVault[]>([]);
  const [stakingRtExtremal, setStakingRtExtremal] = useState<boolean>(false);
  const [rtExtremalReceipt, setRtExtremalReceipt] = useState<RtExtremalStakeReceipt | null>(null);
"""

state_marker = "const [holoReceipt, setHoloReceipt] = useState<HoloScreeningStakeReceipt | null>(null);"
end_of_holo_state = content.find(state_marker) + len(state_marker)
content = content[:end_of_holo_state] + "\n" + states_code + content[end_of_holo_state:]

# 4. Action Handlers
action_handlers_code = """
  // Action: Braid Fibonacci Anyon Fusion (Tab 164)
  const handleBraidFibonacciFusion = async (channelId: string = "FIBONACCI-FUSION-ALPHA", braidSteps: number = 12) => {
    setBraidingFibonacciFusion(true);
    try {
      const res = await fetch("/api/infrastructure/anyon-topological/braid-fusion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, braid_steps: braidSteps }),
      });
      if (res.ok) {
        const data: FibonacciAnyonFusionReceipt = await res.json();
        setFibonacciReceipt(data);
      }
    } catch (err) {
      console.error("Fibonacci anyon braiding fusion failed", err);
    } finally {
      setBraidingFibonacciFusion(false);
    }
  };

  // Action: Verify Kitaev Majorana Parity (Tab 165)
  const handleVerifyKitaevParity = async (sectorId: string = "KITAEV-CHAIN-ZERO-MODE-ALPHA", testCycles: number = 1000) => {
    setVerifyingKitaevParity(true);
    try {
      const res = await fetch("/api/security/majorana-parity-sentinel/verify-parity", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, test_cycles: testCycles }),
      });
      if (res.ok) {
        const data: KitaevParityVerificationReceipt = await res.json();
        setKitaevParityReceipt(data);
      }
    } catch (err) {
      console.error("Kitaev Majorana parity verification failed", err);
    } finally {
      setVerifyingKitaevParity(false);
    }
  };

  // Action: Stake Ryu-Takayanagi Extremal Surface Capital (Tab 166)
  const handleStakeRtExtremal = async (vaultId: string = "RYU-TAKAYANAGI-MINIMAL-SURFACE-CORE", stakeQuadrillion: number = 75.0) => {
    setStakingRtExtremal(true);
    try {
      const res = await fetch("/api/finance/ryu-takayanagi-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: RtExtremalStakeReceipt = await res.json();
        setRtExtremalReceipt(data);
      }
    } catch (err) {
      console.error("Ryu-Takayanagi extremal surface staking failed", err);
    } finally {
      setStakingRtExtremal(false);
    }
  };
"""

handler_marker = "const handleStakeHoloScreening ="
end_of_holo_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_holo_handler] + "\n" + action_handlers_code + content[end_of_holo_handler:]

# 5. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="fibonacci-anyon-tab"
          onClick={() => setActiveTab("fibonacci_anyon_topological_charge_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fibonacci_anyon_topological_charge_bus"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-violet-400" />
          Fibonacci Anyon Bus
        </button>

        <button
          type="button"
          data-testid="kitaev-parity-tab"
          onClick={() => setActiveTab("kitaev_chain_majorana_parity_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kitaev_chain_majorana_parity_sentinel"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-cyan-400" />
          Kitaev Parity Sentinel
        </button>

        <button
          type="button"
          data-testid="rt-extremal-tab"
          onClick={() => setActiveTab("ryu_takayanagi_extremal_surface_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "ryu_takayanagi_extremal_surface_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Ryu-Takayanagi DAO
        </button>
"""

tab_btn_marker = 'data-testid="holo-screening-tab"'
end_of_holo_btn = content.find("</button>", content.find(tab_btn_marker)) + 9
content = content[:end_of_holo_btn] + "\n" + nav_buttons_code + content[end_of_holo_btn:]

# 6. Tab Panels (Tabs 164, 165, 166)
tab_panels_code = """
      {/* TAB 164: Non-Abelian Fibonacci Anyon Topological Charge Quantum Bus */}
      {activeTab === "fibonacci_anyon_topological_charge_bus" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/60 to-slate-950/80 border border-violet-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 164 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  FIBONACCI_ANYON_BUS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-violet-400" />
                Non-Abelian Fibonacci Anyon Topological Charge Quantum Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Yang-Baxter braided fusion algebra (τ ⊗ τ = 1 ⊕ τ, d_τ = 1.618), topological quantum state memory, and universal quantum computation optical bus scaling to 4,800.0 Pbps with zero local decoherence.
              </p>
            </div>
            <button
              type="button"
              data-testid="braid-fibonacci-fusion-btn"
              onClick={() => handleBraidFibonacciFusion()}
              disabled={braidingFibonacciFusion}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-500 to-purple-600 hover:from-violet-400 hover:to-purple-500 text-white shadow-lg shadow-violet-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {braidingFibonacciFusion ? "Braiding Fusion..." : "Braid Anyon Fusion"}
            </button>
          </div>

          {/* Receipt Banner */}
          {fibonacciReceipt && (
            <div data-testid="fibonacci-anyon-receipt" className="p-4 rounded-xl bg-violet-950/40 border border-violet-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400" />
                <span className="text-xs font-mono text-violet-200">
                  Anyon Fusion Braided: <strong className="text-white">{fibonacciReceipt.fusion_id}</strong> | Channel: <strong className="text-white">{fibonacciReceipt.channel_id}</strong> | d_τ: <strong className="text-white">{fibonacciReceipt.quantum_dimension_d_tau}</strong> | Fidelity: <strong className="text-emerald-300">{fibonacciReceipt.braid_fidelity_pct}%</strong> | Throughput: <strong className="text-violet-300">{fibonacciReceipt.optical_throughput_pbps} Pbps</strong> | Status: <strong className="text-violet-300">{fibonacciReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-violet-400/80">{fibonacciReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">{fibonacciTelemetry?.bus_id || "FIBONACCI-ANYON-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Quantum Dimension</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">d_τ = 1.618 (Golden Ratio)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Topological State Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{fibonacciTelemetry?.topological_state_fidelity_percent || 99.999999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{fibonacciTelemetry?.optical_bus_throughput_pbps || 4800.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-violet-400" />
              Fibonacci Anyon Fusion Channels &amp; Braiding Generators
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Fusion Mode</th>
                    <th className="py-2.5 px-3">Braid Generator</th>
                    <th className="py-2.5 px-3">d_τ</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(fibonacciChannels.length > 0 ? fibonacciChannels : [
                    { channel_id: "FIBONACCI-FUSION-ALPHA", fusion_mode: "Braided Fibonacci Anyon Qubit Pair d_tau=1.618", braid_generator: "sigma_1_and_sigma_2_braid_matrices", quantum_dimension: 1.618, optical_channel_throughput_pbps: 1200.0, status: "FUSION_ALGEBRA_LOCKED" },
                    { channel_id: "YANG-BAXTER-BRAID-BETA", fusion_mode: "Yang-Baxter Braiding Operator R-Matrix Phase Gate", braid_generator: "R_tau_tau_phase_factor_exp_4pi_i_5", quantum_dimension: 1.618, optical_channel_throughput_pbps: 1200.0, status: "BRAID_OPERATOR_CONVERGED" },
                    { channel_id: "TOPOLOGICAL-MEMORY-GAMMA", fusion_mode: "Degenerate Ground State Decoherence-Free Subspace", braid_generator: "F_matrix_pentagon_identity_basis_transformation", quantum_dimension: 1.618, optical_channel_throughput_pbps: 1200.0, status: "GROUND_STATE_PINNED" },
                    { channel_id: "UNIVERSAL-GATE-DELTA", fusion_mode: "Solovay-Kitaev Braided Universal Gate Synthesis", braid_generator: "dense_SU_2_representation_in_braid_group_B3", quantum_dimension: 1.618, optical_channel_throughput_pbps: 1200.0, status: "UNIVERSAL_GATE_ACTIVE" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{c.fusion_mode}</td>
                      <td className="py-3 px-3 text-purple-300 font-mono text-[11px]">{c.braid_generator}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.quantum_dimension}</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{c.optical_channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/20">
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

      {/* TAB 165: Kitaev Chain Majorana Zero Mode Parity Sentinel */}
      {activeTab === "kitaev_chain_majorana_parity_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/60 to-slate-950/80 border border-cyan-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 165 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  MAJORANA_PARITY_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-cyan-400" />
                Kitaev Chain Majorana Zero Mode Parity Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                1D p-wave topological superconductor Kitaev chain with unpaired Majorana zero modes (P = -i γ₁ γ₂ = ±1), protecting against non-Hermitian parity-flip intrusion with -150.0 dB attenuation and 99.999999% parity fidelity.
              </p>
            </div>
            <button
              type="button"
              data-testid="verify-kitaev-parity-btn"
              onClick={() => handleVerifyKitaevParity()}
              disabled={verifyingKitaevParity}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-teal-600 hover:from-cyan-400 hover:to-teal-500 text-slate-950 shadow-lg shadow-cyan-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Shield className="w-4 h-4 text-slate-950" />
              {verifyingKitaevParity ? "Verifying Parity..." : "Verify Fermion Parity"}
            </button>
          </div>

          {/* Receipt Banner */}
          {kitaevParityReceipt && (
            <div data-testid="kitaev-parity-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Fermion Parity Verified: <strong className="text-white">{kitaevParityReceipt.verification_id}</strong> | Sector: <strong className="text-white">{kitaevParityReceipt.sector_id}</strong> | Parity: <strong className="text-emerald-300">{kitaevParityReceipt.fermion_parity}</strong> | Δ_topo: <strong className="text-white">{kitaevParityReceipt.topological_gap_mev} meV</strong> | Rejection: <strong className="text-pink-300">{kitaevParityReceipt.rejection_db} dB</strong> | Status: <strong className="text-cyan-300">{kitaevParityReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{kitaevParityReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{kitaevParityPosture?.sentinel_id || "KITAEV-PARITY-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Hamiltonian Model</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">1D p-Wave Kitaev Wire</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{kitaevParityPosture?.sidechannel_leakage_rejection_db || -150.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Parity Protection Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{kitaevParityPosture?.topological_parity_fidelity_percent || 99.999999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-cyan-400" />
              Kitaev Majorana Parity Sectors &amp; Topological Bounds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Parity Sector</th>
                    <th className="py-2.5 px-3">Fermion Parity</th>
                    <th className="py-2.5 px-3">Gap Δ (meV)</th>
                    <th className="py-2.5 px-3">Rejection (dB)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(kitaevParitySectors.length > 0 ? kitaevParitySectors : [
                    { sector_id: "KITAEV-CHAIN-ZERO-MODE-ALPHA", parity_sector: "Unpaired Majorana Boundary State gamma_1 Isolated End Mode", fermion_parity: "P = +1 (Even Ground State)", topological_gap_mev: 2.45, sidechannel_rejection_db: -150.5, status: "ZERO_MODE_ISOLATED" },
                    { sector_id: "FERMION-PARITY-CONSERVATION-BETA", parity_sector: "Non-Local Parity Conservation Measurement Barrier", fermion_parity: "P = +1 (Even Ground State)", topological_gap_mev: 2.30, sidechannel_rejection_db: -149.8, status: "PARITY_CONSERVED" },
                    { sector_id: "BRAIDED-T-JUNCTION-GAMMA", parity_sector: "Majorana Wire T-Junction Exchange Braiding Gate", fermion_parity: "P = -1 (Odd Parity Excited State)", topological_gap_mev: 2.60, sidechannel_rejection_db: -151.2, status: "TRIJUNCTION_BRAIDED" },
                    { sector_id: "QUASIPARTICLE-POISONING-FILTER-DELTA", parity_sector: "Sub-Gap Andreev Bound State Quasiparticle Poisoning Shield", fermion_parity: "P = +1 (Even Ground State)", topological_gap_mev: 2.50, sidechannel_rejection_db: -152.0, status: "POISONING_QUENCHED" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{s.parity_sector}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{s.fermion_parity}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{s.topological_gap_mev} meV</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{s.sidechannel_rejection_db} dB</td>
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

      {/* TAB 166: Ryu-Takayanagi Bulk Extremal Minimal Surface Arbitrage DAO */}
      {activeTab === "ryu_takayanagi_extremal_surface_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/60 to-slate-950/80 border border-rose-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 166 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  RYU_TAKAYANAGI_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-rose-400" />
                Ryu-Takayanagi Bulk Extremal Minimal Surface Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                AdS/CFT Ryu-Takayanagi holographic entanglement entropy formulation (S_A = Area(γ_A) / 4Gℏ), deploying $1,200.0Q USD ($1.2 Sextillion USD) across 4 bulk extremal surface vaults at 46.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-rt-extremal-btn"
              onClick={() => handleStakeRtExtremal()}
              disabled={stakingRtExtremal}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-500 to-pink-600 hover:from-rose-400 hover:to-pink-500 text-white shadow-lg shadow-rose-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingRtExtremal ? "Staking Capital..." : "Stake Extremal Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {rtExtremalReceipt && (
            <div data-testid="rt-extremal-receipt" className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400" />
                <span className="text-xs font-mono text-rose-200">
                  Extremal Capital Staked: <strong className="text-white">{rtExtremalReceipt.stake_id}</strong> | Vault: <strong className="text-white">{rtExtremalReceipt.vault_id}</strong> | Staked: <strong className="text-white">${rtExtremalReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-yellow-300">{rtExtremalReceipt.accrued_entanglement_yield_apy}%</strong> | Minimal Area: <strong className="text-emerald-300">{rtExtremalReceipt.minimal_surface_area_planck_units.toExponential(2)} ℓ_P²</strong> | Status: <strong className="text-rose-300">{rtExtremalReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-rose-400/80">{rtExtremalReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">{rtExtremalSummary?.dao_id || "RYU-TAKAYANAGI-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Holographic Formula</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">S_A = Area(γ_A) / 4Gℏ</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${rtExtremalSummary?.total_staked_extremal_capital_quadrillion_usd || 1200.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{rtExtremalSummary?.projected_annualized_yield_percent || 46.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-rose-400" />
              Ryu-Takayanagi Bulk Minimal Surface Geodesics &amp; Extremal Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Extremal Vault</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Area (ℓ_P²)</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(rtExtremalVaults.length > 0 ? rtExtremalVaults : [
                    { vault_id: "RYU-TAKAYANAGI-MINIMAL-SURFACE-CORE", extremal_vault: "AdS3/CFT2 Static Minimal Surface Geodesic gamma_A Tranche", staked_capital_quadrillion_usd: 300.0, minimal_surface_area_planck_units: 4.85e68, accrued_entanglement_yield_apy: 47.5, status: "MINIMAL_SURFACE_ARBITRAGING" },
                    { vault_id: "HRT-COVARIANT-EXTREMAL-SURFACE-POOL", extremal_vault: "Hubeny-Rangamani-Takayanagi Time-Dependent Extremal Pool", staked_capital_quadrillion_usd: 300.0, minimal_surface_area_planck_units: 4.50e68, accrued_entanglement_yield_apy: 46.2, status: "EXTREMAL_SURFACE_YIELDING" },
                    { vault_id: "ENTANGLEMENT-WEDGE-CROSS-SECTION-DEX", extremal_vault: "Subsystem Reflected Entropy Entanglement Wedge DEX", staked_capital_quadrillion_usd: 300.0, minimal_surface_area_planck_units: 4.95e68, accrued_entanglement_yield_apy: 45.0, status: "WEDGE_RECONSTRUCTION_ACTIVE" },
                    { vault_id: "BIT-THREAD-BULK-FLOW-VAULT", extremal_vault: "Freedman-Headrick Divergenceless Vector Field Thread Vault", staked_capital_quadrillion_usd: 300.0, minimal_surface_area_planck_units: 4.65e68, accrued_entanglement_yield_apy: 45.8, status: "BIT_THREAD_FLOW_OPTIMAL" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{v.extremal_vault}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.minimal_surface_area_planck_units.toExponential(2)}</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.accrued_entanglement_yield_apy}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/20">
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
"""

last_tab_marker = '{activeTab === "holo_screening_entropic_gravity_dao" && ('
end_of_last_tab = content.find("</div>\n      )}", content.find(last_tab_marker)) + len("</div>\n      )}")
content = content[:end_of_last_tab] + "\n" + tab_panels_code + content[end_of_last_tab:]

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LVI into GlobalScaleSyndicateStudio.tsx!")
