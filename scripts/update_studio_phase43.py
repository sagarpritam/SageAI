import os

studio_path = r"sage-web\src\components\GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
interfaces_code = """
// Directive 125: Cosmic Axion String-Wall Network Topological Ingress & Domain Wall Resonator
export interface AxionStringBackboneTelemetry {
  backbone_id: string;
  domain_wall_number_n_dw: number;
  topological_tension_gev2: number;
  network_throughput_petabits_per_sec: number;
  topological_coherence_pct: number;
  active_resonators: number;
  last_harmonic_resonance_epoch: string;
}

export interface AxionStringResonator {
  resonator_id: string;
  resonator_name: string;
  string_curvature_radius_au: number;
  domain_wall_surface_tension_mev3: number;
  resonant_frequency_ghz: number;
  channel_capacity_tbps: number;
  status: string;
}

export interface AxionStringResonanceReceipt {
  resonance_id: string;
  resonator_id: string;
  tuned_frequency_ghz: number;
  q_factor_achieved: number;
  status: string;
  timestamp: string;
}

// Directive 126: Scale-Invariant Georgi Unparticle Missing-Energy Zero-Day Cryptographic Sentinel
export interface UnparticleSentinelPosture {
  sentinel_id: string;
  scaling_dimension_d_u: number;
  sidechannel_leakage_rejection_db: number;
  sentinel_audit_fidelity_pct: number;
  active_detection_sectors: number;
  last_conformal_quench_epoch: string;
}

export interface UnparticleDetectionSector {
  sector_id: string;
  sector_name: string;
  operator_conformal_spin: number;
  propagator_phase_angle_rad: number;
  missing_energy_flux_gev: number;
  quench_latency_picoseconds: number;
  status: string;
}

export interface UnparticleQuenchReceipt {
  quench_id: string;
  sector_id: string;
  attenuation_rejection_db: number;
  status: string;
  timestamp: string;
}

// Directive 127: Neutron Star Crust Nuclear Pasta Ultra-Dense Compaction Yield DAO
export interface NuclearPastaDaoSummary {
  dao_id: string;
  nuclear_saturation_density_g_cm3: number;
  crustal_shear_modulus_erg_cm3: number;
  total_staked_compaction_capital_quadrillion_usd: number;
  compaction_yield_apy: number;
  active_pasta_phases: number;
  last_compaction_rebalance_epoch: string;
}

export interface NuclearPastaPhaseVault {
  phase_id: string;
  phase_name: string;
  baryon_density_fm3: number;
  proton_fraction_y_p: number;
  staked_capital_quadrillion_usd: number;
  phase_yield_apy: number;
  shear_resilience_rating: string;
  status: string;
}

export interface NuclearPastaStakeReceipt {
  stake_id: string;
  phase_id: string;
  staked_volume_quadrillion_usd: number;
  yield_locked_apy: number;
  status: string;
  timestamp: string;
}
"""

marker_interfaces = "interface PbhEvaporationHedgeReceipt {"
end_of_interface = content.find("}", content.find(marker_interfaces)) + 1
content = content[:end_of_interface] + "\n" + interfaces_code + content[end_of_interface:]

# 2. activeTab Union
active_tab_marker = '| "primordial_black_hole_evaporation_clearinghouse"'
new_active_tabs = """    | "primordial_black_hole_evaporation_clearinghouse"
    | "axion_string_network_telecom_backbone"
    | "unparticle_scale_invariance_sentinel"
    | "neutron_star_crust_nuclear_pasta_yield_dao\""""
content = content.replace(active_tab_marker, new_active_tabs, 1)

# 3. State Declarations
states_code = """
  // Tab 125: Axion String Backbone States
  const [asbTelemetry, setAsbTelemetry] = useState<AxionStringBackboneTelemetry | null>(null);
  const [asbResonators, setAsbResonators] = useState<AxionStringResonator[]>([]);
  const [resonatingWall, setResonatingWall] = useState<boolean>(false);
  const [resonanceReceipt, setResonanceReceipt] = useState<AxionStringResonanceReceipt | null>(null);

  // Tab 126: Unparticle Sentinel States
  const [usiPosture, setUsiPosture] = useState<UnparticleSentinelPosture | null>(null);
  const [usiSectors, setUsiSectors] = useState<UnparticleDetectionSector[]>([]);
  const [quenchingUnparticle, setQuenchingUnparticle] = useState<boolean>(false);
  const [unparticleReceipt, setUnparticleReceipt] = useState<UnparticleQuenchReceipt | null>(null);

  // Tab 127: Nuclear Pasta DAO States
  const [pastaSummary, setPastaSummary] = useState<NuclearPastaDaoSummary | null>(null);
  const [pastaPhases, setPastaPhases] = useState<NuclearPastaPhaseVault[]>([]);
  const [stakingPasta, setStakingPasta] = useState<boolean>(false);
  const [pastaReceipt, setPastaReceipt] = useState<NuclearPastaStakeReceipt | null>(null);
"""
states_marker = "const [pbhReceipt, setPbhReceipt] = useState<PbhEvaporationHedgeReceipt | null>(null);"
content = content.replace(states_marker, states_marker + "\n" + states_code, 1)

# 4. Fetch logic in fetchCbdcLiquidity
fetch_destructure_marker = "pbhSumRes, pbhTrRes"
if fetch_destructure_marker in content:
    content = content.replace(
        fetch_destructure_marker,
        "pbhSumRes, pbhTrRes, asbTelRes, asbResRes, usiPostRes, usiSecRes, pastaSumRes, pastaPhRes"
    )
    fetch_calls_marker = 'fetch("/api/finance/pbh-evaporation-clearinghouse/tranches"),'
    new_fetch_calls = """fetch("/api/finance/pbh-evaporation-clearinghouse/tranches"),
        fetch("/api/infrastructure/axion-string-backbone/telemetry"),
        fetch("/api/infrastructure/axion-string-backbone/resonators"),
        fetch("/api/security/unparticle-sentinel/posture"),
        fetch("/api/security/unparticle-sentinel/sectors"),
        fetch("/api/finance/nuclear-pasta-dao/summary"),
        fetch("/api/finance/nuclear-pasta-dao/phases"),"""
    content = content.replace(fetch_calls_marker, new_fetch_calls, 1)

    fetch_setters_marker = "if (pbhTrRes.ok) setPbhTranches(await pbhTrRes.json());"
    new_setters = """if (pbhTrRes.ok) setPbhTranches(await pbhTrRes.json());
      if (asbTelRes.ok) setAsbTelemetry(await asbTelRes.json());
      if (asbResRes.ok) setAsbResonators(await asbResRes.json());
      if (usiPostRes.ok) setUsiPosture(await usiPostRes.json());
      if (usiSecRes.ok) setUsiSectors(await usiSecRes.json());
      if (pastaSumRes.ok) setPastaSummary(await pastaSumRes.json());
      if (pastaPhRes.ok) setPastaPhases(await pastaPhRes.json());"""
    content = content.replace(fetch_setters_marker, new_setters, 1)

# 5. Action Handlers
action_handlers_code = """
  // Action: Resonate Axion Domain Wall
  const handleResonateAxionDomainWall = async (resonatorId: string = "ASNB-RES-KIBBLE-ALPHA", frequencyGhz: number = 245.0) => {
    setResonatingWall(true);
    try {
      const res = await fetch("/api/infrastructure/axion-string-backbone/resonate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ resonator_id: resonatorId, frequency_ghz: frequencyGhz }),
      });
      if (res.ok) {
        const data: AxionStringResonanceReceipt = await res.json();
        setResonanceReceipt(data);
      }
    } catch (err) {
      console.error("Axion domain wall resonance failed", err);
    } finally {
      setResonatingWall(false);
    }
  };

  // Action: Quench Unparticle Side-Channel Leakage
  const handleQuenchUnparticleLeakage = async (sectorId: string = "USIS-SECTOR-BANKS-ZAKS-01", quenchGev: number = 0.05) => {
    setQuenchingUnparticle(true);
    try {
      const res = await fetch("/api/security/unparticle-sentinel/quench", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, quench_intensity_gev: quenchGev }),
      });
      if (res.ok) {
        const data: UnparticleQuenchReceipt = await res.json();
        setUnparticleReceipt(data);
      }
    } catch (err) {
      console.error("Unparticle leakage quench failed", err);
    } finally {
      setQuenchingUnparticle(false);
    }
  };

  // Action: Stake Nuclear Pasta Compaction Capital
  const handleStakeNuclearPastaPhase = async (phaseId: string = "NPYD-PHASE-GNOCCHI-01", stakeQuadrillion: number = 18.0) => {
    setStakingPasta(true);
    try {
      const res = await fetch("/api/finance/nuclear-pasta-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ phase_id: phaseId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: NuclearPastaStakeReceipt = await res.json();
        setPastaReceipt(data);
      }
    } catch (err) {
      console.error("Nuclear pasta capital staking failed", err);
    } finally {
      setStakingPasta(false);
    }
  };
"""
handler_marker = "const handleHedgePbhEvaporation ="
end_of_pbh_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_pbh_handler] + "\n" + action_handlers_code + content[end_of_pbh_handler:]

# 6. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="axion-string-tab"
          onClick={() => setActiveTab("axion_string_network_telecom_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "axion_string_network_telecom_backbone"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          Axion String-Wall Telecom Backbone
        </button>

        <button
          type="button"
          data-testid="unparticle-sentinel-tab"
          onClick={() => setActiveTab("unparticle_scale_invariance_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "unparticle_scale_invariance_sentinel"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-indigo-400" />
          Georgi Unparticle Missing-Energy Sentinel
        </button>

        <button
          type="button"
          data-testid="nuclear-pasta-tab"
          onClick={() => setActiveTab("neutron_star_crust_nuclear_pasta_yield_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "neutron_star_crust_nuclear_pasta_yield_dao"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-yellow-400" />
          Neutron Star Nuclear Pasta Yield DAO
        </button>
"""
nav_marker = 'data-testid="pbh-evaporation-tab"'
end_of_pbh_button = content.find("</button>", content.find(nav_marker)) + 9
content = content[:end_of_pbh_button] + "\n" + nav_buttons_code + content[end_of_pbh_button:]

# 7. JSX Panels for Tabs 125, 126, 127
panels_code = """
      {/* TAB 125: Cosmic Axion String-Wall Network Topological Ingress & Domain Wall Resonator */}
      {activeTab === "axion_string_network_telecom_backbone" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 125 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  AXION_STRING_WALL_RESONANT
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-teal-400" />
                Cosmic Axion String-Wall Network Topological Ingress &amp; Domain Wall Resonator
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Topological telecom fiber architecture formed by Peccei-Quinn axion cosmic strings bounded by N_DW = 1 domain walls. Harnesses resonant Primakoff RF conversion for lossless inter-cluster data transit at 1,000 Petabits/sec.
              </p>
            </div>
            <button
              type="button"
              data-testid="resonate-axion-wall-btn"
              onClick={() => handleResonateAxionDomainWall()}
              disabled={resonatingWall}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-500 to-emerald-600 hover:from-teal-400 hover:to-emerald-500 text-slate-950 shadow-lg shadow-teal-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-slate-950" />
              {resonatingWall ? "Resonating Domain Wall..." : "Resonate Axion Domain Wall"}
            </button>
          </div>

          {/* Receipt Banner */}
          {resonanceReceipt && (
            <div data-testid="axion-string-receipt" className="p-4 rounded-xl bg-teal-950/40 border border-teal-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400" />
                <span className="text-xs font-mono text-teal-200">
                  Axion Wall Resonated: <strong className="text-white">{resonanceReceipt.resonance_id}</strong> | Resonator: <strong className="text-white">{resonanceReceipt.resonator_id}</strong> | Frequency: <strong className="text-white">{resonanceReceipt.tuned_frequency_ghz} GHz</strong> | Status: <strong className="text-teal-300">{resonanceReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-teal-400/80">{resonanceReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Backbone ID</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">{asbTelemetry?.backbone_id || "ASNB-TOPOLOGICAL-STRING-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Domain Wall Count</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">N_DW = {asbTelemetry?.domain_wall_number_n_dw || 1}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{asbTelemetry?.network_throughput_petabits_per_sec || 1000.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Topological Coherence</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{asbTelemetry?.topological_coherence_pct || 99.99996}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-teal-400" />
              Cosmic Axion String Loop &amp; Domain Wall Resonators
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Resonator ID</th>
                    <th className="py-2.5 px-3">Hub Name</th>
                    <th className="py-2.5 px-3">Curvature (AU)</th>
                    <th className="py-2.5 px-3">Tension (MeV³)</th>
                    <th className="py-2.5 px-3">Frequency (GHz)</th>
                    <th className="py-2.5 px-3">Capacity (Tbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {asbResonators.map((r) => (
                    <tr key={r.resonator_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{r.resonator_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{r.resonator_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{r.string_curvature_radius_au} AU</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{r.domain_wall_surface_tension_mev3.toExponential(1)}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{r.resonant_frequency_ghz} GHz</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{(r.channel_capacity_tbps / 1000).toFixed(0)} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/20">
                          {r.status}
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

      {/* TAB 126: Scale-Invariant Georgi Unparticle Missing-Energy Zero-Day Cryptographic Sentinel */}
      {activeTab === "unparticle_scale_invariance_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/60 to-slate-950/80 border border-indigo-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 126 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  CONFORMAL_SIDECHANNEL_SEALED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-indigo-400" />
                Scale-Invariant Georgi Unparticle Missing-Energy Zero-Day Cryptographic Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Continuous-spectrum Georgi unparticle sector auditor (scaling dimension d_U = 1.35). Monitors non-standard continuous missing-energy momentum phase space to detect and quench advanced zero-day cryptographic side-channel exfiltration.
              </p>
            </div>
            <button
              type="button"
              data-testid="quench-unparticle-btn"
              onClick={() => handleQuenchUnparticleLeakage()}
              disabled={quenchingUnparticle}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-400 hover:to-purple-500 text-white shadow-lg shadow-indigo-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {quenchingUnparticle ? "Quenching Unparticle Flux..." : "Quench Unparticle Leakage"}
            </button>
          </div>

          {/* Receipt Banner */}
          {unparticleReceipt && (
            <div data-testid="unparticle-sentinel-receipt" className="p-4 rounded-xl bg-indigo-950/40 border border-indigo-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400" />
                <span className="text-xs font-mono text-indigo-200">
                  Unparticle Leakage Quenched: <strong className="text-white">{unparticleReceipt.quench_id}</strong> | Sector: <strong className="text-white">{unparticleReceipt.sector_id}</strong> | Rejection: <strong className="text-white">{unparticleReceipt.attenuation_rejection_db} dB</strong> | Status: <strong className="text-indigo-300">{unparticleReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-indigo-400/80">{unparticleReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Scaling Dimension</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">d_U = {usiPosture?.scaling_dimension_d_u || 1.35}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Side-Channel Rejection</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{usiPosture?.sidechannel_leakage_rejection_db || -108.4} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Audit Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{usiPosture?.sentinel_audit_fidelity_pct || 99.99998}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Active Detection Sectors</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">{usiPosture?.active_detection_sectors || 4} Sectors</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-indigo-400" />
              Conformal Scale-Invariant Detection Sectors &amp; Missing-Energy Trackers
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Spin</th>
                    <th className="py-2.5 px-3">Phase Angle</th>
                    <th className="py-2.5 px-3">Energy Flux (GeV)</th>
                    <th className="py-2.5 px-3">Latency (ps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {usiSectors.map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{s.sector_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">J = {s.operator_conformal_spin}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{s.propagator_phase_angle_rad} rad</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{s.missing_energy_flux_gev} GeV</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{s.quench_latency_picoseconds} ps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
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

      {/* TAB 127: Neutron Star Crust Nuclear Pasta (Gnocchi/Spaghetti/Lasagna Phase) Ultra-Dense Compaction Yield DAO */}
      {activeTab === "neutron_star_crust_nuclear_pasta_yield_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-yellow-950/40 via-slate-900/60 to-slate-950/80 border border-yellow-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-yellow-500/10 text-yellow-400 border border-yellow-500/30">
                  Directive 127 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-yellow-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-yellow-400 animate-pulse" />
                  PASTA_PHASE_STAKE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-yellow-400" />
                Neutron Star Crust Nuclear Pasta (Gnocchi/Spaghetti/Lasagna Phase) Ultra-Dense Compaction Yield DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Decentralized compaction liquidity DAO operating at nuclear saturation densities (ρ ~ 2.8e14 g/cm³). Monetizes crustal shear modulus reserves (μ ~ 1.0e30 erg/cm³) and continuous pulsar gravitational wave strain into high-yield staking vaults.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-nuclear-pasta-btn"
              onClick={() => handleStakeNuclearPastaPhase()}
              disabled={stakingPasta}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-yellow-500 to-amber-600 hover:from-yellow-400 hover:to-amber-500 text-slate-950 shadow-lg shadow-yellow-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-slate-950" />
              {stakingPasta ? "Staking Compaction Capital..." : "Stake Nuclear Pasta Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {pastaReceipt && (
            <div data-testid="nuclear-pasta-receipt" className="p-4 rounded-xl bg-yellow-950/40 border border-yellow-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-yellow-400" />
                <span className="text-xs font-mono text-yellow-200">
                  Nuclear Pasta Staked: <strong className="text-white">{pastaReceipt.stake_id}</strong> | Phase: <strong className="text-white">{pastaReceipt.phase_id}</strong> | Staked: <strong className="text-white">${pastaReceipt.staked_volume_quadrillion_usd}Q</strong> | APY: <strong className="text-amber-300">{pastaReceipt.yield_locked_apy}%</strong> | Status: <strong className="text-emerald-400">{pastaReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-yellow-400/80">{pastaReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">${pastaSummary?.total_staked_compaction_capital_quadrillion_usd || 580.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Shear Modulus</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{pastaSummary?.crustal_shear_modulus_erg_cm3 ? pastaSummary.crustal_shear_modulus_erg_cm3.toExponential(1) : "1.0e+30"} erg/cm³</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Compaction Yield APY</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{pastaSummary?.compaction_yield_apy || 22.4}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Saturation Density</span>
              <p className="text-lg font-bold text-orange-400 mt-1 font-mono">{pastaSummary?.nuclear_saturation_density_g_cm3 ? pastaSummary.nuclear_saturation_density_g_cm3.toExponential(1) : "2.8e+14"} g/cm³</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-yellow-400" />
              Frustrated Coulomb Nuclear Pasta Geometry Staking Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Phase ID</th>
                    <th className="py-2.5 px-3">Phase Morphology</th>
                    <th className="py-2.5 px-3">Density (fm⁻³)</th>
                    <th className="py-2.5 px-3">Proton Frac (Y_p)</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Yield APY</th>
                    <th className="py-2.5 px-3">Resilience</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {pastaPhases.map((p) => (
                    <tr key={p.phase_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{p.phase_id}</td>
                      <td className="py-3 px-3 text-yellow-300 font-sans text-[11px] font-bold">{p.phase_name}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{p.baryon_density_fm3} fm⁻³</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(p.proton_fraction_y_p * 100).toFixed(0)}%</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${p.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{p.phase_yield_apy}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{p.shear_resilience_rating}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                          {p.status}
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
content_closing = "      )}\n\n\n\n    </div>\n  );\n}"
end_pos = content.rfind("      )}\n\n\n\n    </div>\n  );\n}")
if end_pos != -1:
    content = content[:end_pos + 8] + "\n" + panels_code + "\n\n    </div>\n  );\n}"
else:
    idx = content.rfind("</div>\n  );\n}")
    content = content[:idx] + "\n" + panels_code + "\n    </div>\n  );\n}"

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase XLIII into GlobalScaleSyndicateStudio.tsx!")
