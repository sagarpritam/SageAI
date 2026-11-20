import os

file_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update ActiveTab type
old_type_marker = '    | "swampland_cobordism_gravity_dao"'
new_type_entries = """    | "swampland_cobordism_gravity_dao"
    | "spinor_bose_condensate_magnon_bus"
    | "axion_string_witten_effect_sentinel"
    | "modave_black_hole_attractor_dao\""""

if old_type_marker not in content:
    raise ValueError(f"Marker '{old_type_marker}' not found in studio file!")

content = content.replace(old_type_marker, new_type_entries, 1)

# 2. Add Interfaces
interfaces_code = """
// ==========================================
// PHASE LVIII INTERFACES (Directives 170-172)
// ==========================================

export interface SpinorBecTelemetry {
  bus_id: string;
  spinor_manifold: string;
  optical_bus_throughput_pbps: number;
  spin_stiffness_nj_m: number;
  transverse_spin_fidelity_percent: number;
  status: string;
  active_magnon_channels: number;
}

export interface SpinorBecChannel {
  channel_id: string;
  magnon_mode: string;
  spin_stiffness_nj_m: number;
  magnon_dispersion_ghz: number;
  optical_channel_throughput_pbps: number;
  status: string;
}

export interface SpinorBecModulationReceipt {
  modulation_id: string;
  channel_id: string;
  spin_stiffness_nj_m: number;
  magnon_dispersion_ghz: number;
  optical_throughput_pbps: number;
  timestamp: string;
  status: string;
}

export interface WittenDyonPosture {
  sentinel_id: string;
  witten_effect_equation: string;
  confinement_manifold: string;
  sidechannel_leakage_rejection_db: number;
  dyon_charge_shielding_fidelity_percent: number;
  status: string;
  active_dyon_sectors: number;
}

export interface WittenDyonSector {
  sector_id: string;
  dyon_sector: string;
  induced_charge_e: number;
  axion_angle_rad: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface WittenDyonClampReceipt {
  clamp_id: string;
  sector_id: string;
  induced_dyon_charge_e: number;
  axion_angle_rad: number;
  rejection_db: number;
  timestamp: string;
  status: string;
}

export interface ModaveAttractorSummary {
  dao_id: string;
  attractor_formula: string;
  supergravity_regime: string;
  total_staked_attractor_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_attractor_vaults: number;
}

export interface ModaveAttractorVault {
  vault_id: string;
  attractor_vault: string;
  staked_capital_quadrillion_usd: number;
  central_charge_modulus: number;
  accrued_attractor_yield_apy: number;
  status: string;
}

export interface ModaveAttractorStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_attractor_yield_apy: number;
  central_charge_modulus: number;
  timestamp: string;
  status: string;
}
"""

receipt_marker = "export interface CobordismStakeReceipt {"
end_of_cobordism_interface = content.find("}", content.find(receipt_marker)) + 1
content = content[:end_of_cobordism_interface] + "\n" + interfaces_code + content[end_of_cobordism_interface:]

# 3. Add States
states_code = """
  // Phase LVIII States: Spinor BEC Magnon Goldstone Bus (Tab 170)
  const [spinorTelemetry] = useState<SpinorBecTelemetry | null>(null);
  const [spinorChannels] = useState<SpinorBecChannel[]>([]);
  const [modulatingSpinorMagnon, setModulatingSpinorMagnon] = useState<boolean>(false);
  const [spinorReceipt, setSpinorReceipt] = useState<SpinorBecModulationReceipt | null>(null);

  // Phase LVIII States: Axion String Witten Effect Dyon Sentinel (Tab 171)
  const [dyonPosture] = useState<WittenDyonPosture | null>(null);
  const [dyonSectors] = useState<WittenDyonSector[]>([]);
  const [clampingWittenDyon, setClampingWittenDyon] = useState<boolean>(false);
  const [dyonReceipt, setDyonReceipt] = useState<WittenDyonClampReceipt | null>(null);

  // Phase LVIII States: Modave Black Hole Attractor DAO (Tab 172)
  const [modaveSummary] = useState<ModaveAttractorSummary | null>(null);
  const [modaveVaults] = useState<ModaveAttractorVault[]>([]);
  const [stakingModaveAttractor, setStakingModaveAttractor] = useState<boolean>(false);
  const [modaveReceipt, setModaveReceipt] = useState<ModaveAttractorStakeReceipt | null>(null);
"""

state_marker = "const [cobordismReceipt, setCobordismReceipt] = useState<CobordismStakeReceipt | null>(null);"
end_of_cobordism_state = content.find(state_marker) + len(state_marker)
content = content[:end_of_cobordism_state] + "\n" + states_code + content[end_of_cobordism_state:]

# 4. Action Handlers
action_handlers_code = """
  // Action: Modulate Spinor BEC Magnon Mode (Tab 170)
  const handleModulateSpinorMagnon = async (channelId: string = "SPINOR-FERRO-ALPHA", stiffness: number = 2.45) => {
    setModulatingSpinorMagnon(true);
    try {
      const res = await fetch("/api/infrastructure/spinor-bec-magnon/modulate-magnon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, spin_stiffness_nj_m: stiffness }),
      });
      if (res.ok) {
        const data: SpinorBecModulationReceipt = await res.json();
        setSpinorReceipt(data);
      }
    } catch (err) {
      console.error("Spinor BEC magnon modulation failed", err);
    } finally {
      setModulatingSpinorMagnon(false);
    }
  };

  // Action: Clamp Witten Dyon Charge (Tab 171)
  const handleClampWittenDyon = async (sectorId: string = "WITTEN-DYON-POLARIZATION-ALPHA", axionAngle: number = 3.14159) => {
    setClampingWittenDyon(true);
    try {
      const res = await fetch("/api/security/witten-dyon-sentinel/clamp-dyon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, axion_angle_rad: axionAngle }),
      });
      if (res.ok) {
        const data: WittenDyonClampReceipt = await res.json();
        setDyonReceipt(data);
      }
    } catch (err) {
      console.error("Witten dyon charge clamping failed", err);
    } finally {
      setClampingWittenDyon(false);
    }
  };

  // Action: Stake Modave Black Hole Attractor Capital (Tab 172)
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
"""

handler_marker = "const handleStakeCobordism ="
end_of_cobordism_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_cobordism_handler] + "\n" + action_handlers_code + content[end_of_cobordism_handler:]

# 5. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="spinor-bec-tab"
          onClick={() => setActiveTab("spinor_bose_condensate_magnon_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "spinor_bose_condensate_magnon_bus"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-indigo-400" />
          Spinor BEC Bus
        </button>

        <button
          type="button"
          data-testid="witten-dyon-tab"
          onClick={() => setActiveTab("axion_string_witten_effect_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "axion_string_witten_effect_sentinel"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-teal-400" />
          Witten Dyon Sentinel
        </button>

        <button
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
"""

tab_btn_marker = 'data-testid="swampland-cobordism-tab"'
end_of_cobordism_btn = content.find("</button>", content.find(tab_btn_marker)) + 9
content = content[:end_of_cobordism_btn] + "\n" + nav_buttons_code + content[end_of_cobordism_btn:]

# 6. Tab Panels (Tabs 170, 171, 172)
tab_panels_code = """
      {/* TAB 170: Spinor Bose-Einstein Condensate Magnon Goldstone Interconnect Bus */}
      {activeTab === "spinor_bose_condensate_magnon_bus" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/60 to-slate-950/80 border border-indigo-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 170 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  SPINOR_BEC_MAGNON_BUS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-indigo-400" />
                Spinor Bose-Einstein Condensate Magnon Goldstone Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spin-1 ferromagnetic BEC order parameter manifold, Goldstone magnon gapless dispersion modes, and optical interconnect bus operating at 5,200.0 Pbps throughput with zero spin dissipation.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-spinor-magnon-btn"
              onClick={() => handleModulateSpinorMagnon()}
              disabled={modulatingSpinorMagnon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-400 hover:to-purple-500 text-white shadow-lg shadow-indigo-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingSpinorMagnon ? "Modulating Magnon..." : "Modulate Spinor Magnon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {spinorReceipt && (
            <div data-testid="spinor-bec-receipt" className="p-4 rounded-xl bg-indigo-950/40 border border-indigo-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400" />
                <span className="text-xs font-mono text-indigo-200">
                  Magnon Mode Modulated: <strong className="text-white">{spinorReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{spinorReceipt.channel_id}</strong> | Stiffness: <strong className="text-white">{spinorReceipt.spin_stiffness_nj_m} nJ/m</strong> | Dispersion: <strong className="text-emerald-300">{spinorReceipt.magnon_dispersion_ghz} GHz</strong> | Throughput: <strong className="text-indigo-300">{spinorReceipt.optical_throughput_pbps} Pbps</strong> | Status: <strong className="text-indigo-300">{spinorReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-indigo-400/80">{spinorReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">{spinorTelemetry?.bus_id || "SPINOR-BEC-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Order Parameter</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">Spin-1 Ferromagnetic</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Transverse Spin Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{spinorTelemetry?.transverse_spin_fidelity_percent || 99.999999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Bus Throughput</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{spinorTelemetry?.optical_bus_throughput_pbps || 5200.0} Pbps</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-indigo-400" />
              Spinor BEC Magnon Channels &amp; Goldstone Modes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Magnon Mode</th>
                    <th className="py-2.5 px-3">Spin Stiffness (nJ/m)</th>
                    <th className="py-2.5 px-3">Dispersion (GHz)</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(spinorChannels.length > 0 ? spinorChannels : [
                    { channel_id: "SPINOR-FERRO-ALPHA", magnon_mode: "Ferromagnetic Ground State Spinor Manifold zeta=(1,0,0)", spin_stiffness_nj_m: 2.45, magnon_dispersion_ghz: 14.8, optical_channel_throughput_pbps: 1300.0, status: "FERROMAGNETIC_ORDER_LOCKED" },
                    { channel_id: "GOLDSTONE-MAGNON-BETA", magnon_mode: "Gapless Spin-Wave Goldstone Acoustic Mode omega ~ k^2", spin_stiffness_nj_m: 2.60, magnon_dispersion_ghz: 15.2, optical_channel_throughput_pbps: 1300.0, status: "MAGNON_PROPAGATING_OPTIMAL" },
                    { channel_id: "TRANSVERSE-SPIN-GAMMA", magnon_mode: "Transverse Magnetization Spin Current Loop S_perp=Sx+iSy", spin_stiffness_nj_m: 2.35, magnon_dispersion_ghz: 14.2, optical_channel_throughput_pbps: 1300.0, status: "TRANSVERSE_SPIN_COHERENT" },
                    { channel_id: "POLAR-SOLITON-DELTA", magnon_mode: "Topological Spin Vortex Domain Wall Core Soliton", spin_stiffness_nj_m: 2.50, magnon_dispersion_ghz: 14.5, optical_channel_throughput_pbps: 1300.0, status: "POLAR_CORE_PINNED" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{c.magnon_mode}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.spin_stiffness_nj_m} nJ/m</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{c.magnon_dispersion_ghz} GHz</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{c.optical_channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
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

      {/* TAB 171: Axion String Witten Effect Topological Charge Sentinel */}
      {activeTab === "axion_string_witten_effect_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 171 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  WITTEN_DYON_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-teal-400" />
                Axion String Witten Effect Topological Charge Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Fractional dyon electric charge induction (q = e (n - θ/2π)), topological axion domain wall confinement shielding, rejecting dyonic quantum intrusions with -154.0 dB attenuation.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-witten-dyon-btn"
              onClick={() => handleClampWittenDyon()}
              disabled={clampingWittenDyon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-500 to-cyan-600 hover:from-teal-400 hover:to-cyan-500 text-slate-950 shadow-lg shadow-teal-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Shield className="w-4 h-4 text-slate-950" />
              {clampingWittenDyon ? "Clamping Dyon..." : "Clamp Witten Dyon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {dyonReceipt && (
            <div data-testid="witten-dyon-receipt" className="p-4 rounded-xl bg-teal-950/40 border border-teal-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400" />
                <span className="text-xs font-mono text-teal-200">
                  Witten Dyon Clamped: <strong className="text-white">{dyonReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{dyonReceipt.sector_id}</strong> | Induced Charge: <strong className="text-emerald-300">{dyonReceipt.induced_dyon_charge_e} e</strong> | Angle: <strong className="text-white">{dyonReceipt.axion_angle_rad} rad</strong> | Rejection: <strong className="text-pink-300">{dyonReceipt.rejection_db} dB</strong> | Status: <strong className="text-teal-300">{dyonReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-teal-400/80">{dyonReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">{dyonPosture?.sentinel_id || "WITTEN-DYON-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Witten Equation</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">q = e (n - θ/2π)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{dyonPosture?.sidechannel_leakage_rejection_db || -154.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Dyon Shielding Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{dyonPosture?.dyon_charge_shielding_fidelity_percent || 99.999999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-teal-400" />
              Axion String Dyon Sectors &amp; Polarization Bounds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Dyon Sector</th>
                    <th className="py-2.5 px-3">Induced Charge (e)</th>
                    <th className="py-2.5 px-3">Axion Angle (rad)</th>
                    <th className="py-2.5 px-3">Rejection (dB)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(dyonSectors.length > 0 ? dyonSectors : [
                    { sector_id: "WITTEN-DYON-POLARIZATION-ALPHA", dyon_sector: "Fractional Dyon Polarization Node theta = pi, q = -e/2", induced_charge_e: -0.5, axion_angle_rad: 3.14159, sidechannel_rejection_db: -154.5, status: "DYON_CHARGE_CONFINED" },
                    { sector_id: "AXION-STRING-CORE-BETA", dyon_sector: "Topological Axion Vortex String Zero Mode Filter", induced_charge_e: 0.0, axion_angle_rad: 0.0, sidechannel_rejection_db: -153.8, status: "STRING_CORE_SHIELDED" },
                    { sector_id: "DOMAIN-WALL-BOUNDARY-GAMMA", dyon_sector: "Axion Domain Wall Potential Barrier Delta V = m_a^2 * f_a^2", induced_charge_e: -0.25, axion_angle_rad: 1.57079, sidechannel_rejection_db: -155.0, status: "DOMAIN_WALL_SEALED" },
                    { sector_id: "CALLAN-HARVEY-ANOMALY-DELTA", dyon_sector: "Callan-Harvey Anomaly Inflow Current Drain Boundary", induced_charge_e: 0.0, axion_angle_rad: 0.0, sidechannel_rejection_db: -154.0, status: "INFLOW_DRAIN_BALANCED" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{s.dyon_sector}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{s.induced_charge_e} e</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{s.axion_angle_rad} rad</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{s.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/20">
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

      {/* TAB 172: Ferrara-Kallosh-Strominger Modave Black Hole Attractor Mechanism Arbitrage DAO */}
      {activeTab === "modave_black_hole_attractor_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-fuchsia-950/40 via-slate-900/60 to-slate-950/80 border border-fuchsia-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-fuchsia-500/10 text-fuchsia-400 border border-fuchsia-500/30">
                  Directive 172 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-fuchsia-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-fuchsia-400 animate-pulse" />
                  MODAVE_ATTRACTOR_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-fuchsia-400" />
                Ferrara-Kallosh-Strominger Modave Black Hole Attractor Mechanism Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Supersymmetric moduli space horizon attractor stabilization (∇_i |Z|² = 0), central charge yield farming, staking $1,300.0Q USD across 4 Calabi-Yau moduli attractor vaults at 50.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-modave-attractor-btn"
              onClick={() => handleStakeModaveAttractor()}
              disabled={stakingModaveAttractor}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-fuchsia-500 to-pink-600 hover:from-fuchsia-400 hover:to-pink-500 text-white shadow-lg shadow-fuchsia-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingModaveAttractor ? "Staking Capital..." : "Stake Attractor Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {modaveReceipt && (
            <div data-testid="modave-attractor-receipt" className="p-4 rounded-xl bg-fuchsia-950/40 border border-fuchsia-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-fuchsia-400" />
                <span className="text-xs font-mono text-fuchsia-200">
                  Attractor Capital Staked: <strong className="text-white">{modaveReceipt.stake_id}</strong> | Vault: <strong className="text-white">{modaveReceipt.vault_id}</strong> | Staked: <strong className="text-white">${modaveReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-yellow-300">{modaveReceipt.accrued_attractor_yield_apy}%</strong> | Central Charge: <strong className="text-emerald-300">|Z| = {modaveReceipt.central_charge_modulus}</strong> | Status: <strong className="text-fuchsia-300">{modaveReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-fuchsia-400/80">{modaveReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-fuchsia-400 mt-1 font-mono">{modaveSummary?.dao_id || "MODAVE-ATTRACTOR-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Attractor Formula</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">∇_i |Z|² = 0 (FKS)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${modaveSummary?.total_staked_attractor_capital_quadrillion_usd || 1300.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{modaveSummary?.projected_annualized_yield_percent || 50.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-fuchsia-400" />
              Calabi-Yau Moduli Attractor Vaults &amp; Central Charge Pools
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Attractor Vault</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Central Charge |Z|</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(modaveVaults.length > 0 ? modaveVaults : [
                    { vault_id: "FKS-CENTRAL-CHARGE-CORE", attractor_vault: "Central Charge Extremal Horizon Attractor |Z_attr|^2 Tranche", staked_capital_quadrillion_usd: 325.0, central_charge_modulus: 4.85, accrued_attractor_yield_apy: 51.5, status: "ATTRACTOR_HORIZON_STABILIZED" },
                    { vault_id: "CALABI-YAU-SPECIAL-GEOMETRY-POOL", attractor_vault: "Kähler Moduli Special Geometry Prepotential F(X) Pool", staked_capital_quadrillion_usd: 325.0, central_charge_modulus: 4.50, accrued_attractor_yield_apy: 50.2, status: "SPECIAL_GEOMETRY_CONVERGED" },
                    { vault_id: "BPS-BLACK-HOLE-ENTROPY-DEX", attractor_vault: "BPS Extremal Area-Entropy S = pi * |Z|^2 Conversion DEX", staked_capital_quadrillion_usd: 325.0, central_charge_modulus: 5.10, accrued_attractor_yield_apy: 49.0, status: "BPS_ENTROPY_OPTIMAL" },
                    { vault_id: "NON-BPS-ATTRACTOR-STABILITY-VAULT", attractor_vault: "Non-BPS Zero-Temperature Attractor Branch Stability Vault", staked_capital_quadrillion_usd: 325.0, central_charge_modulus: 4.70, accrued_attractor_yield_apy: 49.8, status: "NON_BPS_BRANCH_LOCKED" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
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
"""

last_tab_marker = '{activeTab === "swampland_cobordism_gravity_dao" && ('
end_of_last_tab = content.find("</div>\n      )}", content.find(last_tab_marker)) + len("</div>\n      )}")
content = content[:end_of_last_tab] + "\n" + tab_panels_code + content[end_of_last_tab:]

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LVIII into GlobalScaleSyndicateStudio.tsx!")
