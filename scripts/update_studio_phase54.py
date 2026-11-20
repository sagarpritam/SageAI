import os

file_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update ActiveTab type
old_type_marker = '    | "penrose_process_energy_arbitrage_dao"'
new_type_entries = """    | "penrose_process_energy_arbitrage_dao"
    | "berry_geometric_phase_holonomic_bus"
    | "wheeler_delayed_choice_eraser_sentinel"
    | "hawking_radiation_evaporation_dao\""""

if old_type_marker not in content:
    raise ValueError(f"Marker '{old_type_marker}' not found in studio file!")

content = content.replace(old_type_marker, new_type_entries, 1)

# 2. Add Interfaces
interfaces_code = """
// ==========================================
// PHASE LIV INTERFACES (Directives 158-160)
// ==========================================

export interface BerryHolonomicTelemetry {
  bus_id: string;
  holonomic_connection: string;
  optical_bus_throughput_pbps: number;
  geometric_gate_fidelity_percent: number;
  dynamical_phase_suppression_db: number;
  status: string;
  active_holonomic_channels: number;
}

export interface BerryHolonomicChannel {
  channel_id: string;
  holonomic_manifold: string;
  solid_angle_steradians: number;
  geometric_phase_radians: number;
  optical_channel_throughput_pbps: number;
  status: string;
}

export interface BerryHolonomicGateReceipt {
  synthesis_id: string;
  channel_id: string;
  solid_angle_sr: number;
  geometric_phase_rad: number;
  gate_fidelity_pct: number;
  optical_throughput_pbps: number;
  timestamp: string;
  status: string;
}

export interface WheelerEraserPosture {
  sentinel_id: string;
  eraser_architecture: string;
  which_way_erasure_fidelity_percent: number;
  sidechannel_leakage_rejection_db: number;
  status: string;
  active_eraser_sectors: number;
}

export interface WheelerEraserSector {
  sector_id: string;
  eraser_sector: string;
  optical_delay_nanoseconds: number;
  erasure_fidelity_percent: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface WheelerEraserReceipt {
  erasure_id: string;
  sector_id: string;
  optical_delay_ns: number;
  erasure_fidelity_pct: number;
  rejection_db: number;
  timestamp: string;
  status: string;
}

export interface HawkingEvaporationSummary {
  dao_id: string;
  evaporation_rate_equation: string;
  hawking_temperature_regime: string;
  total_staked_evaporation_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_evaporation_vaults: number;
}

export interface HawkingEvaporationVault {
  vault_id: string;
  evaporation_vault: string;
  staked_capital_quadrillion_usd: number;
  hawking_temperature_nanokelvin: number;
  accrued_evaporation_yield_apy: number;
  status: string;
}

export interface HawkingEvaporationStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_evaporation_yield_apy: number;
  hawking_luminosity_watts: number;
  timestamp: string;
  status: string;
}
"""

receipt_marker = "export interface PenroseProcessStakeReceipt {"
end_of_penrose_interface = content.find("}", content.find(receipt_marker)) + 1
content = content[:end_of_penrose_interface] + "\n" + interfaces_code + content[end_of_penrose_interface:]

# 3. Add States
states_code = """
  // Phase LIV States: Berry Holonomic Gate Bus (Tab 158)
  const [berryTelemetry] = useState<BerryHolonomicTelemetry | null>(null);
  const [berryChannels] = useState<BerryHolonomicChannel[]>([]);
  const [synthesizingBerryGate, setSynthesizingBerryGate] = useState<boolean>(false);
  const [berryReceipt, setBerryReceipt] = useState<BerryHolonomicGateReceipt | null>(null);

  // Phase LIV States: Wheeler Delayed-Choice Eraser Sentinel (Tab 159)
  const [wheelerPosture] = useState<WheelerEraserPosture | null>(null);
  const [wheelerSectors] = useState<WheelerEraserSector[]>([]);
  const [erasingWhichWay, setErasingWhichWay] = useState<boolean>(false);
  const [wheelerReceipt, setWheelerReceipt] = useState<WheelerEraserReceipt | null>(null);

  // Phase LIV States: Hawking Evaporation Arbitrage DAO (Tab 160)
  const [hawkingEvapSummary] = useState<HawkingEvaporationSummary | null>(null);
  const [hawkingEvapVaults] = useState<HawkingEvaporationVault[]>([]);
  const [stakingHawkingEvap, setStakingHawkingEvap] = useState<boolean>(false);
  const [hawkingEvapReceipt, setHawkingEvapReceipt] = useState<HawkingEvaporationStakeReceipt | null>(null);
"""

state_marker = "const [penroseReceipt, setPenroseReceipt] = useState<PenroseProcessStakeReceipt | null>(null);"
end_of_penrose_state = content.find(state_marker) + len(state_marker)
content = content[:end_of_penrose_state] + "\n" + states_code + content[end_of_penrose_state:]

# 4. Action Handlers
action_handlers_code = """
  // Action: Synthesize Berry-Pancharatnam Holonomic Quantum Gate
  const handleSynthesizeHolonomicGate = async (channelId: string = "BERRY-PHASE-ALPHA", solidAngle: number = 1.25) => {
    setSynthesizingBerryGate(true);
    try {
      const res = await fetch("/api/infrastructure/berry-holonomic/synthesize-gate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, solid_angle_sr: solidAngle }),
      });
      if (res.ok) {
        const data: BerryHolonomicGateReceipt = await res.json();
        setBerryReceipt(data);
      }
    } catch (err) {
      console.error("Berry holonomic gate synthesis failed", err);
    } finally {
      setSynthesizingBerryGate(false);
    }
  };

  // Action: Erase Which-Way Information (Wheeler Delayed-Choice)
  const handleEraseWhichWay = async (sectorId: string = "WHEELER-DELAYED-CHOICE-CORE", delayNs: number = 0.5) => {
    setErasingWhichWay(true);
    try {
      const res = await fetch("/api/security/wheeler-eraser-sentinel/erase-which-way", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, optical_delay_ns: delayNs }),
      });
      if (res.ok) {
        const data: WheelerEraserReceipt = await res.json();
        setWheelerReceipt(data);
      }
    } catch (err) {
      console.error("Wheeler which-way erasure failed", err);
    } finally {
      setErasingWhichWay(false);
    }
  };

  // Action: Stake Hawking Evaporation Arbitrage Capital
  const handleStakeHawkingEvaporation = async (vaultId: string = "HAWKING-TEMPERATURE-CORE", stakeQuadrillion: number = 65.0) => {
    setStakingHawkingEvap(true);
    try {
      const res = await fetch("/api/finance/hawking-evaporation-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: HawkingEvaporationStakeReceipt = await res.json();
        setHawkingEvapReceipt(data);
      }
    } catch (err) {
      console.error("Hawking evaporation staking failed", err);
    } finally {
      setStakingHawkingEvap(false);
    }
  };
"""

handler_marker = "const handleStakePenroseProcess ="
end_of_penrose_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_penrose_handler] + "\n" + action_handlers_code + content[end_of_penrose_handler:]

# 5. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="berry-holonomic-tab"
          onClick={() => setActiveTab("berry_geometric_phase_holonomic_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "berry_geometric_phase_holonomic_bus"
              ? "border-purple-400 text-purple-400 bg-purple-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-purple-400" />
          Berry Holonomic Bus
        </button>

        <button
          type="button"
          data-testid="wheeler-eraser-tab"
          onClick={() => setActiveTab("wheeler_delayed_choice_eraser_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wheeler_delayed_choice_eraser_sentinel"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-sky-400" />
          Wheeler Eraser Sentinel
        </button>

        <button
          type="button"
          data-testid="hawking-evaporation-tab"
          onClick={() => setActiveTab("hawking_radiation_evaporation_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hawking_radiation_evaporation_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Hawking Evaporation DAO
        </button>
"""

tab_btn_marker = 'data-testid="penrose-process-tab"'
end_of_penrose_btn = content.find("</button>", content.find(tab_btn_marker)) + 9
content = content[:end_of_penrose_btn] + "\n" + nav_buttons_code + content[end_of_penrose_btn:]

# 6. Tab Panels (Tabs 158, 159, 160)
tab_panels_code = """
      {/* TAB 158: Berry-Pancharatnam Geometric Phase Holonomic Quantum Gate Bus */}
      {activeTab === "berry_geometric_phase_holonomic_bus" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-purple-950/40 via-slate-900/60 to-slate-950/80 border border-purple-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                  Directive 158 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-purple-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-purple-400 animate-pulse" />
                  BERRY_HOLONOMIC_BUS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-purple-400" />
                Berry-Pancharatnam Geometric Phase Holonomic Quantum Gate Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Non-Abelian adiabatic holonomic quantum computation (U = P exp(i ∮ A)) optical interconnect bus operating with 4,400.0 Pbps throughput and zero dynamical phase noise.
              </p>
            </div>
            <button
              type="button"
              data-testid="synthesize-holonomic-gate-btn"
              onClick={() => handleSynthesizeHolonomicGate()}
              disabled={synthesizingBerryGate}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-500 to-indigo-600 hover:from-purple-400 hover:to-indigo-500 text-white shadow-lg shadow-purple-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {synthesizingBerryGate ? "Synthesizing Gate..." : "Synthesize Holonomic Gate"}
            </button>
          </div>

          {/* Receipt Banner */}
          {berryReceipt && (
            <div data-testid="berry-holonomic-receipt" className="p-4 rounded-xl bg-purple-950/40 border border-purple-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400" />
                <span className="text-xs font-mono text-purple-200">
                  Holonomic Gate Synthesized: <strong className="text-white">{berryReceipt.synthesis_id}</strong> | Channel: <strong className="text-white">{berryReceipt.channel_id}</strong> | Solid Angle: <strong className="text-white">{berryReceipt.solid_angle_sr} sr</strong> | Fidelity: <strong className="text-emerald-300">{berryReceipt.gate_fidelity_pct}%</strong> | Status: <strong className="text-purple-300">{berryReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-purple-400/80">{berryReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">{berryTelemetry?.bus_id || "BERRY-HOLONOMIC-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Holonomic Connection</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">Non-Abelian Wilczek-Zee</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Dynamical Suppression</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{berryTelemetry?.dynamical_phase_suppression_db || -150.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{berryTelemetry?.optical_bus_throughput_pbps || 4400.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-purple-400" />
              Berry Holonomic Channels &amp; Geometric Manifolds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Holonomic Manifold</th>
                    <th className="py-2.5 px-3">Solid Angle (sr)</th>
                    <th className="py-2.5 px-3">Geometric Phase (rad)</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(berryChannels.length > 0 ? berryChannels : [
                    { channel_id: "BERRY-PHASE-ALPHA", holonomic_manifold: "Non-Abelian Holonomic Gate Engine Chern Number C1=1", solid_angle_steradians: 1.25, geometric_phase_radians: 1.57079, optical_channel_throughput_pbps: 1100.0, status: "HOLONOMIC_CIRCUIT_LOCKED" },
                    { channel_id: "PANCHARATNAM-POLARIZATION-BETA", holonomic_manifold: "Pancharatnam Geodesic Closed-Loop State Space Path", solid_angle_steradians: 0.95, geometric_phase_radians: 1.1938, optical_channel_throughput_pbps: 1100.0, status: "GEODESIC_PHASE_STABILIZED" },
                    { channel_id: "WILCZEK-ZEE-DEGENERATE-GAMMA", holonomic_manifold: "Degenerate Eigenspace Non-Abelian Connection A_ab = <psi_a|d psi_b>", solid_angle_steradians: 1.40, geometric_phase_radians: 1.75929, optical_channel_throughput_pbps: 1100.0, status: "GAUGE_COVARIANCE_VERIFIED" },
                    { channel_id: "ADIABATIC-TRANSPORT-DELTA", holonomic_manifold: "Smooth Hamiltonian Parameter Manifold Adiabatic Transport", solid_angle_steradians: 1.10, geometric_phase_radians: 1.3823, optical_channel_throughput_pbps: 1100.0, status: "ADIABATIC_LOOP_CONVERGED" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{c.holonomic_manifold}</td>
                      <td className="py-3 px-3 text-indigo-300 font-bold">{c.solid_angle_steradians} sr</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{c.geometric_phase_radians} rad</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.optical_channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/20">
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

      {/* TAB 159: Wheeler Delayed-Choice Quantum Eraser Causal Decoupling Sentinel */}
      {activeTab === "wheeler_delayed_choice_eraser_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900/60 to-slate-950/80 border border-sky-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                  Directive 159 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-sky-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-sky-400 animate-pulse" />
                  WHEELER_ERASER_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-sky-400" />
                Wheeler Delayed-Choice Quantum Eraser Causal Decoupling Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Retrocausal path-information decoherence shielding and entangled photon pair idler routing, rejecting eavesdropping side-channels with -145.0 dB attenuation.
              </p>
            </div>
            <button
              type="button"
              data-testid="erase-which-way-btn"
              onClick={() => handleEraseWhichWay()}
              disabled={erasingWhichWay}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-500 to-cyan-600 hover:from-sky-400 hover:to-cyan-500 text-slate-950 shadow-lg shadow-sky-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Shield className="w-4 h-4 text-slate-950" />
              {erasingWhichWay ? "Erasing Path..." : "Erase Which-Way Path"}
            </button>
          </div>

          {/* Receipt Banner */}
          {wheelerReceipt && (
            <div data-testid="wheeler-eraser-receipt" className="p-4 rounded-xl bg-sky-950/40 border border-sky-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400" />
                <span className="text-xs font-mono text-sky-200">
                  Which-Way Information Erased: <strong className="text-white">{wheelerReceipt.erasure_id}</strong> | Sector: <strong className="text-white">{wheelerReceipt.sector_id}</strong> | Delay: <strong className="text-white">{wheelerReceipt.optical_delay_ns} ns</strong> | Rejection: <strong className="text-pink-300">{wheelerReceipt.rejection_db} dB</strong> | Status: <strong className="text-emerald-300">{wheelerReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-sky-400/80">{wheelerReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-sky-400 mt-1 font-mono">{wheelerPosture?.sentinel_id || "WHEELER-ERASER-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Eraser Architecture</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">Entangled Idler Retrocausal</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{wheelerPosture?.sidechannel_leakage_rejection_db || -145.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Erasure Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{wheelerPosture?.which_way_erasure_fidelity_percent || 99.99999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-sky-400" />
              Wheeler Quantum Eraser Sectors &amp; Causal Bounds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Eraser Sector</th>
                    <th className="py-2.5 px-3">Delay (ns)</th>
                    <th className="py-2.5 px-3">Erasure Fidelity</th>
                    <th className="py-2.5 px-3">Rejection (dB)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(wheelerSectors.length > 0 ? wheelerSectors : [
                    { sector_id: "WHEELER-DELAYED-CHOICE-CORE", eraser_sector: "Retrocausal Which-Way Measurement Eraser Prism", optical_delay_nanoseconds: 0.5, erasure_fidelity_percent: 99.99999, sidechannel_rejection_db: -146.5, status: "WHICH_WAY_ERASED_OPTIMAL" },
                    { sector_id: "ENTANGLED-IDLER-ROUTER", eraser_sector: "BBO Crystal SPDC Idler Photon Routing Substrate", optical_delay_nanoseconds: 0.8, erasure_fidelity_percent: 99.99998, sidechannel_rejection_db: -145.0, status: "IDLER_PATH_DECOUPLED" },
                    { sector_id: "RETROCAUSAL-INTERFERENCE-SHIELD", eraser_sector: "Quantum Eraser Coincidence Counter Filter Mask", optical_delay_nanoseconds: 1.2, erasure_fidelity_percent: 99.99999, sidechannel_rejection_db: -144.5, status: "COINCIDENCE_INTERFERENCE_RESTORED" },
                    { sector_id: "CAUSAL-DECOUPLING-BARRIER", eraser_sector: "Non-Signaling Causal Isolation Envelope", optical_delay_nanoseconds: 1.5, erasure_fidelity_percent: 99.99999, sidechannel_rejection_db: -147.0, status: "CAUSAL_SEPARATION_ENFORCED" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{s.eraser_sector}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{s.optical_delay_nanoseconds} ns</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{s.erasure_fidelity_percent}%</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{s.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/20">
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

      {/* TAB 160: Hawking Radiation Unruh Temperature Black Hole Evaporation Arbitrage DAO */}
      {activeTab === "hawking_radiation_evaporation_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/60 to-slate-950/80 border border-rose-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 160 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  HAWKING_EVAPORATION_YIELD_OPTIMAL
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-rose-400" />
                Hawking Radiation Unruh Temperature Black Hole Evaporation Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Black hole thermodynamic emission quantum evaporation yield farming (dM/dt = -ℏc⁴ / (15360π G² M²)), staking $1,100.0Q USD ($1.1 Sextillion USD) across 4 Hawking luminosity tranches at 42.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-hawking-evaporation-btn"
              onClick={() => handleStakeHawkingEvaporation()}
              disabled={stakingHawkingEvap}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-500 to-pink-600 hover:from-rose-400 hover:to-pink-500 text-white shadow-lg shadow-rose-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingHawkingEvap ? "Staking Evaporation Capital..." : "Stake Evaporation Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {hawkingEvapReceipt && (
            <div data-testid="hawking-evaporation-receipt" className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400" />
                <span className="text-xs font-mono text-rose-200">
                  Evaporation Capital Staked: <strong className="text-white">{hawkingEvapReceipt.stake_id}</strong> | Vault: <strong className="text-white">{hawkingEvapReceipt.vault_id}</strong> | Staked: <strong className="text-white">${hawkingEvapReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-yellow-300">{hawkingEvapReceipt.accrued_evaporation_yield_apy}%</strong> | Luminosity: <strong className="text-emerald-300">{hawkingEvapReceipt.hawking_luminosity_watts.toExponential(2)} W</strong> | Status: <strong className="text-rose-300">{hawkingEvapReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-rose-400/80">{hawkingEvapReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">{hawkingEvapSummary?.dao_id || "HAWKING-EVAPORATION-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Evaporation Law</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">dM/dt ~ -1/M²</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${hawkingEvapSummary?.total_staked_evaporation_capital_quadrillion_usd || 1100.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{hawkingEvapSummary?.projected_annualized_yield_percent || 42.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-rose-400" />
              Black Hole Evaporation Tranches &amp; Hawking Luminosity Pools
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Evaporation Vault</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Temperature (nK)</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(hawkingEvapVaults.length > 0 ? hawkingEvapVaults : [
                    { vault_id: "HAWKING-TEMPERATURE-CORE", evaporation_vault: "Horizon Quantum Thermal Emission Tranche", staked_capital_quadrillion_usd: 275.0, hawking_temperature_nanokelvin: 60.5, accrued_evaporation_yield_apy: 43.5, status: "HAWKING_EMISSION_ACTIVE" },
                    { vault_id: "PAGE-TIME-ENTANGLEMENT-POOL", evaporation_vault: "Page Curve Mutual Information Recovery Pool", staked_capital_quadrillion_usd: 275.0, hawking_temperature_nanokelvin: 58.2, accrued_evaporation_yield_apy: 42.0, status: "PAGE_CURVE_HARMONIZED" },
                    { vault_id: "BLACK-HOLE-MASS-EVAPORATION-DEX", evaporation_vault: "Mass-to-Energy Conversion Radiative DEX", staked_capital_quadrillion_usd: 275.0, hawking_temperature_nanokelvin: 62.0, accrued_evaporation_yield_apy: 41.0, status: "EVAPORATION_YIELD_OPTIMAL" },
                    { vault_id: "UNRUH-ACCELERATION-BOND-VAULT", evaporation_vault: "Rindler Horizon Thermality Liquidity Vault", staked_capital_quadrillion_usd: 275.0, hawking_temperature_nanokelvin: 59.8, accrued_evaporation_yield_apy: 41.5, status: "UNRUH_BOND_YIELD_LOCKED" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{v.evaporation_vault}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.hawking_temperature_nanokelvin} nK</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.accrued_evaporation_yield_apy}%</td>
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

last_tab_marker = '{activeTab === "penrose_process_energy_arbitrage_dao" && ('
end_of_last_tab = content.find("</div>\n      )}", content.find(last_tab_marker)) + len("</div>\n      )}")
content = content[:end_of_last_tab] + "\n" + tab_panels_code + content[end_of_last_tab:]

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LIV into GlobalScaleSyndicateStudio.tsx!")
