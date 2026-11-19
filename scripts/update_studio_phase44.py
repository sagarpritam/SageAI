import os

studio_path = r"sage-web\src\components\GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
interfaces_code = """
// Directive 128: Deep-Space Gravitational Wave Strain Interferometer & Laser Heterodyne Backbone
export interface GravitationalWaveTelemetry {
  interferometer_id: string;
  arm_length_km: number;
  strain_sensitivity_h_per_sqrt_hz: number;
  carrier_wavelength_nm: number;
  heterodyne_frequency_mhz: number;
  laser_phase_noise_rejection_db: number;
  inter_satellite_optical_throughput_pbps: number;
  topological_optical_coherence_percent: number;
  status: string;
  active_constellation_arms: number;
}

export interface GravitationalWaveArm {
  arm_id: string;
  constellation_pair: string;
  length_km: number;
  laser_power_w: number;
  carrier_phase_offset_rad: number;
  photodiode_shot_noise_relative: number;
  gravitational_sensor_status: string;
}

export interface GravitationalWaveTuneReceipt {
  tuning_id: string;
  arm_id: string;
  carrier_phase_offset_rad: number;
  phase_noise_rejection_db: number;
  optical_coherence_percent: number;
  status: string;
  timestamp: string;
}

// Directive 129: Non-Abelian Anyon Topological Braid Zero-Knowledge Sentinel
export interface NonAbelianBraidPosture {
  sentinel_id: string;
  quantum_hall_filling_factor: string;
  anyon_statistics: string;
  topological_gap_kelvin: number;
  decoherence_suppression_factor: number;
  eavesdropping_rejection_db: number;
  braid_unitary_fidelity_percent: number;
  status: string;
  active_majorana_clusters: number;
}

export interface NonAbelianMajoranaCluster {
  cluster_id: string;
  heterostructure: string;
  majorana_zero_modes: number;
  braid_generator: string;
  topological_qubits: number;
  parity_readout_status: string;
}

export interface NonAbelianBraidWeaveReceipt {
  weave_id: string;
  cluster_id: string;
  braid_cycles: number;
  topological_invariance_fidelity_percent: number;
  decoherence_leakage_db: number;
  status: string;
  timestamp: string;
}

// Directive 130: Cosmic Baryon Asymmetry Leptogenesis & Primordial Inflationary Yield DAO
export interface BaryonAsymmetryDaoSummary {
  dao_id: string;
  baryon_to_photon_ratio_eta_b: number;
  tensor_to_scalar_ratio_r: number;
  inflationary_energy_scale_gev: number;
  sakharov_conditions_verified: boolean;
  electroweak_sphaleron_rate_per_sec: number;
  total_staked_inflationary_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_baryogenesis_vaults: number;
}

export interface BaryonAsymmetryVault {
  vault_id: string;
  mechanism: string;
  mass_scale_gev: number;
  cp_violation_epsilon: number;
  staked_capital_quadrillion_usd: number;
  apy_percent: number;
  status: string;
}

export interface BaryonAsymmetryStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  vault_total_staked_quadrillion_usd: number;
  accrued_inflationary_yield_apy: number;
  status: string;
  timestamp: string;
}
"""

marker_interfaces = "interface NuclearPastaStakeReceipt {"
end_of_interface = content.find("}", content.find(marker_interfaces)) + 1
content = content[:end_of_interface] + "\n" + interfaces_code + content[end_of_interface:]

# 2. activeTab Union
active_tab_marker = '| "neutron_star_crust_nuclear_pasta_yield_dao"'
new_active_tabs = """    | "neutron_star_crust_nuclear_pasta_yield_dao"
    | "gravitational_wave_strain_interferometer"
    | "non_abelian_anyon_braid_sentinel"
    | "baryon_asymmetry_inflationary_yield_dao\""""
content = content.replace(active_tab_marker, new_active_tabs, 1)

# 3. State Declarations
states_code = """
  // Tab 128: Gravitational Wave Interferometer States
  const [gwiTelemetry, setGwiTelemetry] = useState<GravitationalWaveTelemetry | null>(null);
  const [gwiArms, setGwiArms] = useState<GravitationalWaveArm[]>([]);
  const [tuningGwiArm, setTuningGwiArm] = useState<boolean>(false);
  const [gwiReceipt, setGwiReceipt] = useState<GravitationalWaveTuneReceipt | null>(null);

  // Tab 129: Non-Abelian Braid Sentinel States
  const [nabPosture, setNabPosture] = useState<NonAbelianBraidPosture | null>(null);
  const [nabClusters, setNabClusters] = useState<NonAbelianMajoranaCluster[]>([]);
  const [weavingBraid, setWeavingBraid] = useState<boolean>(false);
  const [nabBraidReceipt, setNabBraidReceipt] = useState<NonAbelianBraidWeaveReceipt | null>(null);

  // Tab 130: Baryon Asymmetry DAO States
  const [badSummary, setBadSummary] = useState<BaryonAsymmetryDaoSummary | null>(null);
  const [badVaults, setBadVaults] = useState<BaryonAsymmetryVault[]>([]);
  const [stakingBaryon, setStakingBaryon] = useState<boolean>(false);
  const [baryonReceipt, setBaryonReceipt] = useState<BaryonAsymmetryStakeReceipt | null>(null);
"""
states_marker = "const [pastaReceipt, setPastaReceipt] = useState<NuclearPastaStakeReceipt | null>(null);"
content = content.replace(states_marker, states_marker + "\n" + states_code, 1)

# 4. Fetch logic in fetchCbdcLiquidity
fetch_destructure_marker = "pastaSumRes, pastaPhRes"
if fetch_destructure_marker in content:
    content = content.replace(
        fetch_destructure_marker,
        "pastaSumRes, pastaPhRes, gwiTelRes, gwiArmsRes, nabPostRes, nabClustRes, badSumRes, badVaultsRes"
    )
    fetch_calls_marker = 'fetch("/api/finance/nuclear-pasta-dao/phases"),'
    new_fetch_calls = """fetch("/api/finance/nuclear-pasta-dao/phases"),
        fetch("/api/infrastructure/gravitational-wave-interferometer/telemetry"),
        fetch("/api/infrastructure/gravitational-wave-interferometer/arms"),
        fetch("/api/security/non-abelian-braid-sentinel/posture"),
        fetch("/api/security/non-abelian-braid-sentinel/clusters"),
        fetch("/api/finance/baryon-asymmetry-dao/summary"),
        fetch("/api/finance/baryon-asymmetry-dao/vaults"),"""
    content = content.replace(fetch_calls_marker, new_fetch_calls, 1)

    fetch_setters_marker = "if (pastaPhRes.ok) setPastaPhases(await pastaPhRes.json());"
    new_setters = """if (pastaPhRes.ok) setPastaPhases(await pastaPhRes.json());
      if (gwiTelRes.ok) setGwiTelemetry(await gwiTelRes.json());
      if (gwiArmsRes.ok) setGwiArms(await gwiArmsRes.json());
      if (nabPostRes.ok) setNabPosture(await nabPostRes.json());
      if (nabClustRes.ok) setNabClusters(await nabClustRes.json());
      if (badSumRes.ok) setBadSummary(await badSumRes.json());
      if (badVaultsRes.ok) setBadVaults(await badVaultsRes.json());"""
    content = content.replace(fetch_setters_marker, new_setters, 1)

# 5. Action Handlers
action_handlers_code = """
  // Action: Tune Gravitational Wave Carrier Phase
  const handleTuneInterferometerPhase = async (armId: string = "GWIS-ARM-LISA-ALPHA", phaseTrim: number = 0.00005) => {
    setTuningGwiArm(true);
    try {
      const res = await fetch("/api/infrastructure/gravitational-wave-interferometer/tune-phase", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ arm_id: armId, phase_trim_rad: phaseTrim }),
      });
      if (res.ok) {
        const data: GravitationalWaveTuneReceipt = await res.json();
        setGwiReceipt(data);
      }
    } catch (err) {
      console.error("Gravitational wave phase tuning failed", err);
    } finally {
      setTuningGwiArm(false);
    }
  };

  // Action: Weave Non-Abelian Majorana Braid
  const handleWeaveMajoranaBraid = async (clusterId: string = "NAAS-CLUSTER-KITAEV-NANOWIRE", cycles: number = 16) => {
    setWeavingBraid(true);
    try {
      const res = await fetch("/api/security/non-abelian-braid-sentinel/weave-braid", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cluster_id: clusterId, braid_cycles: cycles }),
      });
      if (res.ok) {
        const data: NonAbelianBraidWeaveReceipt = await res.json();
        setNabBraidReceipt(data);
      }
    } catch (err) {
      console.error("Non-Abelian Majorana braid weaving failed", err);
    } finally {
      setWeavingBraid(false);
    }
  };

  // Action: Stake Baryon Asymmetry Leptogenesis Capital
  const handleStakeBaryonVault = async (vaultId: string = "BAID-VAULT-THERMAL-LEPTOGENESIS", stakeQuadrillion: number = 20.0) => {
    setStakingBaryon(true);
    try {
      const res = await fetch("/api/finance/baryon-asymmetry-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: BaryonAsymmetryStakeReceipt = await res.json();
        setBaryonReceipt(data);
      }
    } catch (err) {
      console.error("Baryon asymmetry capital staking failed", err);
    } finally {
      setStakingBaryon(false);
    }
  };
"""
handler_marker = "const handleStakeNuclearPastaPhase ="
end_of_pasta_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_pasta_handler] + "\n" + action_handlers_code + content[end_of_pasta_handler:]

# 6. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="gravitational-wave-tab"
          onClick={() => setActiveTab("gravitational_wave_strain_interferometer")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "gravitational_wave_strain_interferometer"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Spaceborne Gravitational Wave Interferometer
        </button>

        <button
          type="button"
          data-testid="non-abelian-braid-tab"
          onClick={() => setActiveTab("non_abelian_anyon_braid_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "non_abelian_anyon_braid_sentinel"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-violet-400" />
          Non-Abelian Anyon Braid Sentinel
        </button>

        <button
          type="button"
          data-testid="baryon-asymmetry-tab"
          onClick={() => setActiveTab("baryon_asymmetry_inflationary_yield_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "baryon_asymmetry_inflationary_yield_dao"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Cosmic Baryon Asymmetry Yield DAO
        </button>
"""
nav_marker = 'data-testid="nuclear-pasta-tab"'
end_of_pasta_button = content.find("</button>", content.find(nav_marker)) + 9
content = content[:end_of_pasta_button] + "\n" + nav_buttons_code + content[end_of_pasta_button:]

# 7. JSX Panels for Tabs 128, 129, 130
panels_code = """
      {/* TAB 128: Deep-Space Gravitational Wave Strain Interferometer & Laser Heterodyne Backbone */}
      {activeTab === "gravitational_wave_strain_interferometer" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/60 to-slate-950/80 border border-cyan-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 128 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  LISA_DECIGO_HETERODYNE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-cyan-400" />
                Deep-Space Gravitational Wave Strain Interferometer &amp; Laser Heterodyne Backbone
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spaceborne 2.5-million-kilometer laser interferometer constellation (LISA/DECIGO class) measuring metric strain fluctuations at h ~ 10⁻²¹/√Hz. Employs carrier phase-locked heterodyne transceivers for 1,500 Pbps deep-space optical throughput.
              </p>
            </div>
            <button
              type="button"
              data-testid="tune-interferometer-phase-btn"
              onClick={() => handleTuneInterferometerPhase()}
              disabled={tuningGwiArm}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 shadow-lg shadow-cyan-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-slate-950" />
              {tuningGwiArm ? "Locking Heterodyne Phase..." : "Tune Interferometer Phase"}
            </button>
          </div>

          {/* Receipt Banner */}
          {gwiReceipt && (
            <div data-testid="gravitational-wave-receipt" className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Phase Tuned: <strong className="text-white">{gwiReceipt.tuning_id}</strong> | Arm: <strong className="text-white">{gwiReceipt.arm_id}</strong> | Offset: <strong className="text-white">{gwiReceipt.carrier_phase_offset_rad} rad</strong> | Status: <strong className="text-cyan-300">{gwiReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-cyan-400/80">{gwiReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Interferometer ID</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{gwiTelemetry?.interferometer_id || "GWIS-LISA-DECIGO-DEEPSPACE-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Arm Baseline Length</span>
              <p className="text-lg font-bold text-sky-400 mt-1 font-mono">{(gwiTelemetry?.arm_length_km || 2500000).toLocaleString()} km</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{gwiTelemetry?.inter_satellite_optical_throughput_pbps || 1500.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Topological Coherence</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{gwiTelemetry?.topological_optical_coherence_percent || 99.99997}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-cyan-400" />
              Spaceborne Laser Interferometer Arms &amp; Gravitational Sensors
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Arm ID</th>
                    <th className="py-2.5 px-3">Constellation Pair</th>
                    <th className="py-2.5 px-3">Baseline (km)</th>
                    <th className="py-2.5 px-3">Laser Power</th>
                    <th className="py-2.5 px-3">Phase Offset (rad)</th>
                    <th className="py-2.5 px-3">Shot Noise (rel)</th>
                    <th className="py-2.5 px-3 text-right">Sensor Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {gwiArms.map((a) => (
                    <tr key={a.arm_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{a.arm_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{a.constellation_pair}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{a.length_km.toLocaleString()} km</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{a.laser_power_w} W</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{a.carrier_phase_offset_rad}</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{a.photodiode_shot_noise_relative}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
                          {a.gravitational_sensor_status}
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

      {/* TAB 129: Non-Abelian Anyon Topological Braid Zero-Knowledge Sentinel */}
      {activeTab === "non_abelian_anyon_braid_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/60 to-slate-950/80 border border-violet-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 129 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  MAJORANA_BRAID_LOCKED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-violet-400" />
                Non-Abelian Anyon Topological Braid Zero-Knowledge Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Fault-tolerant topological cryptography based on non-Abelian braiding of Majorana zero modes and Fibonacci anyons in fractional quantum Hall states (ν = 5/2, 12/5). Rejects environmental eavesdropping at -112.5 dB with universal quantum gate braiding.
              </p>
            </div>
            <button
              type="button"
              data-testid="weave-majorana-braid-btn"
              onClick={() => handleWeaveMajoranaBraid()}
              disabled={weavingBraid}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-500 to-fuchsia-600 hover:from-violet-400 hover:to-fuchsia-500 text-white shadow-lg shadow-violet-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {weavingBraid ? "Weaving Topological Braid..." : "Weave Majorana Braid"}
            </button>
          </div>

          {/* Receipt Banner */}
          {nabBraidReceipt && (
            <div data-testid="non-abelian-braid-receipt" className="p-4 rounded-xl bg-violet-950/40 border border-violet-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400" />
                <span className="text-xs font-mono text-violet-200">
                  Braid Weaved: <strong className="text-white">{nabBraidReceipt.weave_id}</strong> | Cluster: <strong className="text-white">{nabBraidReceipt.cluster_id}</strong> | Cycles: <strong className="text-white">{nabBraidReceipt.braid_cycles}</strong> | Status: <strong className="text-violet-300">{nabBraidReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-violet-400/80">{nabBraidReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">{nabPosture?.sentinel_id || "NAAS-TOPOLOGICAL-BRAID-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">FQHE Filling Factor</span>
              <p className="text-lg font-bold text-fuchsia-400 mt-1 font-mono">ν = {nabPosture?.quantum_hall_filling_factor || "5/2"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Eavesdropping Rejection</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{nabPosture?.eavesdropping_rejection_db || -112.5} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Braid Unitary Fidelity</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{nabPosture?.braid_unitary_fidelity_percent || 99.99999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-violet-400" />
              Majorana Zero Mode Nanowire &amp; FQHE Braiding Clusters
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Cluster ID</th>
                    <th className="py-2.5 px-3">Heterostructure</th>
                    <th className="py-2.5 px-3">Majorana Modes</th>
                    <th className="py-2.5 px-3">Braid Generator</th>
                    <th className="py-2.5 px-3">Topological Qubits</th>
                    <th className="py-2.5 px-3 text-right">Parity Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {nabClusters.map((c) => (
                    <tr key={c.cluster_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.cluster_id}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{c.heterostructure}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{c.majorana_zero_modes} γ modes</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.braid_generator}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{c.topological_qubits} Qubits</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/20">
                          {c.parity_readout_status}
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

      {/* TAB 130: Cosmic Baryon Asymmetry Leptogenesis & Primordial Inflationary Yield DAO */}
      {activeTab === "baryon_asymmetry_inflationary_yield_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 130 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  SAKHAROV_BARYOGENESIS_OPTIMAL
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                Cosmic Baryon Asymmetry Leptogenesis &amp; Primordial Inflationary Yield DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Decentralized autonomous liquidity treasury backed by out-of-equilibrium thermal leptogenesis and inflaton potential dynamics (η_B = 6.1×10⁻¹⁰, r &lt; 0.032). Accretes yield from electroweak sphaleron transitions across $620.0Q USD in staked capital.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-baryon-vault-btn"
              onClick={() => handleStakeBaryonVault()}
              disabled={stakingBaryon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-yellow-600 hover:from-amber-400 hover:to-yellow-500 text-slate-950 shadow-lg shadow-amber-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-slate-950" />
              {stakingBaryon ? "Staking Inflationary Capital..." : "Stake Baryon Inflation Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {baryonReceipt && (
            <div data-testid="baryon-asymmetry-receipt" className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400" />
                <span className="text-xs font-mono text-amber-200">
                  Capital Staked: <strong className="text-white">{baryonReceipt.stake_id}</strong> | Vault: <strong className="text-white">{baryonReceipt.vault_id}</strong> | Staked: <strong className="text-white">${baryonReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-amber-300">{baryonReceipt.accrued_inflationary_yield_apy}%</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-amber-400/80">{baryonReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{badSummary?.dao_id || "BAID-PRIMORDIAL-LEPTOGENESIS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Staked Inflation Capital</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">${badSummary?.total_staked_inflationary_capital_quadrillion_usd || 620.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected Yield APY</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{badSummary?.projected_annualized_yield_percent || 24.8}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Baryon Ratio (η_B)</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{badSummary?.baryon_to_photon_ratio_eta_b ? badSummary.baryon_to_photon_ratio_eta_b.toExponential(1) : "6.1e-10"}</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-amber-400" />
              Cosmic Baryogenesis &amp; Primordial Inflation Yield Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Baryogenesis Mechanism</th>
                    <th className="py-2.5 px-3">Mass Scale (GeV)</th>
                    <th className="py-2.5 px-3">CP Asymmetry (ε)</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Yield APY</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {badVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.mechanism}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{v.mass_scale_gev.toExponential(1)} GeV</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.cp_violation_epsilon.toExponential(1)}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${v.staked_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.apy_percent}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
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

content_closing = "      )}\n\n\n\n    </div>\n  );\n}"
end_pos = content.rfind("      )}\n\n\n\n    </div>\n  );\n}")
if end_pos != -1:
    content = content[:end_pos + 8] + "\n" + panels_code + "\n\n    </div>\n  );\n}"
else:
    idx = content.rfind("</div>\n  );\n}")
    content = content[:idx] + "\n" + panels_code + "\n    </div>\n  );\n}"

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase XLIV into GlobalScaleSyndicateStudio.tsx!")
