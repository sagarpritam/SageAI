import os

studio_path = r"sage-web\src\components\GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
interfaces_code = """
// Directive 131: Quantum Hall Ferromagnet Skyrmion Spin-Texture Resonant Microwave Ingress Backbone
export interface QuantumHallSkyrmionTelemetry {
  backbone_id: string;
  landau_filling_factor_nu: number;
  zeeman_to_coulomb_ratio_eta: number;
  skyrmion_spin_flip_count_ns: number;
  resonant_microwave_pump_ghz: number;
  spin_precession_damping_alpha: number;
  network_throughput_petabits_per_sec: number;
  topological_skyrmionic_coherence_percent: number;
  status: string;
  active_spin_textures: number;
}

export interface QuantumHallSkyrmionTexture {
  texture_id: string;
  morphology: string;
  topological_charge_q: number;
  skyrmion_radius_nm: number;
  exchange_stiffness_mev: number;
  microwave_resonance_q_factor: number;
  status: string;
}

export interface QuantumHallSkyrmionPumpReceipt {
  pumping_id: string;
  texture_id: string;
  pump_frequency_ghz: number;
  achieved_q_factor: number;
  skyrmionic_coherence_percent: number;
  status: string;
  timestamp: string;
}

// Directive 132: Chiral Anomaly Wess-Zumino-Witten (WZW) Non-Abelian Differential Form Sentinel
export interface ChiralAnomalyWzwPosture {
  sentinel_id: string;
  lie_group: string;
  quantized_wzw_level_n: number;
  five_form_differential_degree: number;
  chiral_anomaly_cancellation_fidelity_percent: number;
  sidechannel_leakage_rejection_db: number;
  status: string;
  active_anomaly_manifolds: number;
}

export interface ChiralAnomalyWzwManifold {
  manifold_id: string;
  topology: string;
  maurer_cartan_one_form: string;
  baryon_current_divergence_gev: number;
  winding_number: number;
  differential_status: string;
}

export interface ChiralAnomalyWzwEvalReceipt {
  evaluation_id: string;
  manifold_id: string;
  differential_order: number;
  winding_number: number;
  cocycle_cancellation_fidelity_percent: number;
  attenuation_rejection_db: number;
  status: string;
  timestamp: string;
}

// Directive 133: Epoch of Reionization 21-cm Neutral Hydrogen Hyperfine Line Global Tomography Yield DAO
export interface CosmicReionizationSummary {
  dao_id: string;
  redshift_range_z: string;
  spin_temperature_kelvin: number;
  cmb_brightness_temp_fluctuation_mk: number;
  wouthuysen_field_coupling_factor: number;
  bubble_percolation_uv_fraction: number;
  total_staked_cosmic_dawn_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_reionization_vaults: number;
}

export interface CosmicReionizationVault {
  vault_id: string;
  astrophysical_regime: string;
  redshift_slice_z: number;
  brightness_temp_mk: number;
  staked_capital_quadrillion_usd: number;
  apy_percent: number;
  status: string;
}

export interface CosmicReionizationStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  vault_total_staked_quadrillion_usd: number;
  accrued_reionization_yield_apy: number;
  status: string;
  timestamp: string;
}
"""

marker_interfaces = "interface BaryonAsymmetryStakeReceipt {"
end_of_interface = content.find("}", content.find(marker_interfaces)) + 1
content = content[:end_of_interface] + "\n" + interfaces_code + content[end_of_interface:]

# 2. activeTab Union
active_tab_marker = '| "baryon_asymmetry_inflationary_yield_dao"'
new_active_tabs = """    | "baryon_asymmetry_inflationary_yield_dao"
    | "quantum_hall_skyrmion_spin_texture_telecom"
    | "chiral_anomaly_wzw_sentinel"
    | "cosmic_reionization_21cm_dao\""""
content = content.replace(active_tab_marker, new_active_tabs, 1)

# 3. State Declarations
states_code = """
  // Tab 131: Quantum Hall Skyrmion States
  const [skyrmionTelemetry, setSkyrmionTelemetry] = useState<QuantumHallSkyrmionTelemetry | null>(null);
  const [skyrmionTextures, setSkyrmionTextures] = useState<QuantumHallSkyrmionTexture[]>([]);
  const [pumpingSkyrmion, setPumpingSkyrmion] = useState<boolean>(false);
  const [skyrmionReceipt, setSkyrmionReceipt] = useState<QuantumHallSkyrmionPumpReceipt | null>(null);

  // Tab 132: Chiral Anomaly WZW States
  const [wzwPosture, setWzwPosture] = useState<ChiralAnomalyWzwPosture | null>(null);
  const [wzwManifolds, setWzwManifolds] = useState<ChiralAnomalyWzwManifold[]>([]);
  const [evaluatingWzwCocycle, setEvaluatingWzwCocycle] = useState<boolean>(false);
  const [wzwReceipt, setWzwReceipt] = useState<ChiralAnomalyWzwEvalReceipt | null>(null);

  // Tab 133: Cosmic Reionization 21cm DAO States
  const [reionSummary, setReionSummary] = useState<CosmicReionizationSummary | null>(null);
  const [reionVaults, setReionVaults] = useState<CosmicReionizationVault[]>([]);
  const [stakingReion, setStakingReion] = useState<boolean>(false);
  const [reionReceipt, setReionReceipt] = useState<CosmicReionizationStakeReceipt | null>(null);
"""
states_marker = "const [baryonReceipt, setBaryonReceipt] = useState<BaryonAsymmetryStakeReceipt | null>(null);"
content = content.replace(states_marker, states_marker + "\n" + states_code, 1)

# 4. Fetch logic in fetchCbdcLiquidity
fetch_destructure_marker = "badSumRes, badVaultsRes"
if fetch_destructure_marker in content:
    content = content.replace(
        fetch_destructure_marker,
        "badSumRes, badVaultsRes, qhsTelRes, qhsTexRes, wzwPostRes, wzwManRes, reionSumRes, reionVltRes"
    )
    fetch_calls_marker = 'fetch("/api/finance/baryon-asymmetry-dao/vaults"),'
    new_fetch_calls = """fetch("/api/finance/baryon-asymmetry-dao/vaults"),
        fetch("/api/infrastructure/quantum-hall-skyrmion/telemetry"),
        fetch("/api/infrastructure/quantum-hall-skyrmion/textures"),
        fetch("/api/security/chiral-anomaly-wzw/posture"),
        fetch("/api/security/chiral-anomaly-wzw/manifolds"),
        fetch("/api/finance/cosmic-reionization-21cm/summary"),
        fetch("/api/finance/cosmic-reionization-21cm/vaults"),"""
    content = content.replace(fetch_calls_marker, new_fetch_calls, 1)

    fetch_setters_marker = "if (badVaultsRes.ok) setBadVaults(await badVaultsRes.json());"
    new_setters = """if (badVaultsRes.ok) setBadVaults(await badVaultsRes.json());
      if (qhsTelRes.ok) setSkyrmionTelemetry(await qhsTelRes.json());
      if (qhsTexRes.ok) setSkyrmionTextures(await qhsTexRes.json());
      if (wzwPostRes.ok) setWzwPosture(await wzwPostRes.json());
      if (wzwManRes.ok) setWzwManifolds(await wzwManRes.json());
      if (reionSumRes.ok) setReionSummary(await reionSumRes.json());
      if (reionVltRes.ok) setReionVaults(await reionVltRes.json());"""
    content = content.replace(fetch_setters_marker, new_setters, 1)

# 5. Action Handlers
action_handlers_code = """
  // Action: Pump Quantum Hall Skyrmion Precession
  const handlePumpSkyrmionPrecession = async (textureId: string = "QHSB-TEXTURE-LATTICE-TRIANGULAR", pumpGhz: number = 14.25) => {
    setPumpingSkyrmion(true);
    try {
      const res = await fetch("/api/infrastructure/quantum-hall-skyrmion/pump-precession", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texture_id: textureId, pump_frequency_ghz: pumpGhz }),
      });
      if (res.ok) {
        const data: QuantumHallSkyrmionPumpReceipt = await res.json();
        setSkyrmionReceipt(data);
      }
    } catch (err) {
      console.error("Skyrmion spin-texture precession pumping failed", err);
    } finally {
      setPumpingSkyrmion(false);
    }
  };

  // Action: Evaluate WZW Differential Form Cocycle
  const handleEvaluateWzwCocycle = async (manifoldId: string = "CAWS-MANIFOLD-SU3-CHIRAL", order: number = 5) => {
    setEvaluatingWzwCocycle(true);
    try {
      const res = await fetch("/api/security/chiral-anomaly-wzw/evaluate-cocycle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ manifold_id: manifoldId, differential_order: order }),
      });
      if (res.ok) {
        const data: ChiralAnomalyWzwEvalReceipt = await res.json();
        setWzwReceipt(data);
      }
    } catch (err) {
      console.error("WZW cocycle evaluation failed", err);
    } finally {
      setEvaluatingWzwCocycle(false);
    }
  };

  // Action: Stake Cosmic Reionization Dawn Capital
  const handleStakeCosmicReionization = async (vaultId: string = "CR21-VAULT-WOUTHUYSEN-FIELD", stakeQuadrillion: number = 22.0) => {
    setStakingReion(true);
    try {
      const res = await fetch("/api/finance/cosmic-reionization-21cm/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: CosmicReionizationStakeReceipt = await res.json();
        setReionReceipt(data);
      }
    } catch (err) {
      console.error("Cosmic reionization capital staking failed", err);
    } finally {
      setStakingReion(false);
    }
  };
"""
handler_marker = "const handleStakeBaryonVault ="
end_of_baryon_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_baryon_handler] + "\n" + action_handlers_code + content[end_of_baryon_handler:]

# 6. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="quantum-hall-skyrmion-tab"
          onClick={() => setActiveTab("quantum_hall_skyrmion_spin_texture_telecom")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_hall_skyrmion_spin_texture_telecom"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          Quantum Hall Skyrmion Telecom Backbone
        </button>

        <button
          type="button"
          data-testid="chiral-anomaly-wzw-tab"
          onClick={() => setActiveTab("chiral_anomaly_wzw_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "chiral_anomaly_wzw_sentinel"
              ? "border-pink-400 text-pink-300 bg-pink-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-pink-400" />
          Chiral Anomaly WZW Sentinel
        </button>

        <button
          type="button"
          data-testid="cosmic-reionization-tab"
          onClick={() => setActiveTab("cosmic_reionization_21cm_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_reionization_21cm_dao"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Cosmic Reionization 21cm DAO
        </button>
"""
nav_marker = 'data-testid="baryon-asymmetry-tab"'
end_of_baryon_button = content.find("</button>", content.find(nav_marker)) + 9
content = content[:end_of_baryon_button] + "\n" + nav_buttons_code + content[end_of_baryon_button:]

# 7. JSX Panels for Tabs 131, 132, 133
panels_code = """
      {/* TAB 131: Quantum Hall Ferromagnet Skyrmion Spin-Texture Resonant Microwave Ingress Backbone */}
      {activeTab === "quantum_hall_skyrmion_spin_texture_telecom" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 131 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  SKYRMION_SPIN_TEXTURE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-emerald-400" />
                Quantum Hall Ferromagnet Skyrmion Spin-Texture Resonant Microwave Ingress Backbone
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Topological spin textures near Landau level filling factor ν = 1 in 2D electron gas (2DEG). Harnesses resonant microwave spin-precession pumping with skyrmion spin flip count N_S = 3.8 for 1,800 Pbps data transit.
              </p>
            </div>
            <button
              type="button"
              data-testid="pump-skyrmion-precession-btn"
              onClick={() => handlePumpSkyrmionPrecession()}
              disabled={pumpingSkyrmion}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-slate-950 shadow-lg shadow-emerald-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-slate-950" />
              {pumpingSkyrmion ? "Pumping Spin Precession..." : "Pump Skyrmion Precession"}
            </button>
          </div>

          {/* Receipt Banner */}
          {skyrmionReceipt && (
            <div data-testid="quantum-hall-skyrmion-receipt" className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                <span className="text-xs font-mono text-emerald-200">
                  Precession Pumped: <strong className="text-white">{skyrmionReceipt.pumping_id}</strong> | Texture: <strong className="text-white">{skyrmionReceipt.texture_id}</strong> | Frequency: <strong className="text-white">{skyrmionReceipt.pump_frequency_ghz} GHz</strong> | Status: <strong className="text-emerald-300">{skyrmionReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-emerald-400/80">{skyrmionReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Backbone ID</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{skyrmionTelemetry?.backbone_id || "QHSB-TOPOLOGICAL-SKYRMION-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Landau Filling (ν)</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">ν = {skyrmionTelemetry?.landau_filling_factor_nu || 1.0}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Throughput</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{skyrmionTelemetry?.network_throughput_petabits_per_sec || 1800.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Skyrmion Coherence</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{skyrmionTelemetry?.topological_skyrmionic_coherence_percent || 99.99998}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-emerald-400" />
              Quantum Hall Ferromagnet Spin Textures &amp; Resonators
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Texture ID</th>
                    <th className="py-2.5 px-3">Texture Morphology</th>
                    <th className="py-2.5 px-3">Topological Charge (Q)</th>
                    <th className="py-2.5 px-3">Radius (nm)</th>
                    <th className="py-2.5 px-3">Stiffness (meV)</th>
                    <th className="py-2.5 px-3">Q-Factor</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {skyrmionTextures.map((t) => (
                    <tr key={t.texture_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{t.texture_id}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{t.morphology}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">Q = {t.topological_charge_q}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{t.skyrmion_radius_nm} nm</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{t.exchange_stiffness_mev} meV</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{t.microwave_resonance_q_factor.toLocaleString()}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                          {t.status}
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

      {/* TAB 132: Chiral Anomaly Wess-Zumino-Witten (WZW) Non-Abelian Differential Form Sentinel */}
      {activeTab === "chiral_anomaly_wzw_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-pink-950/40 via-slate-900/60 to-slate-950/80 border border-pink-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-pink-500/10 text-pink-400 border border-pink-500/30">
                  Directive 132 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-pink-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-pink-400 animate-pulse" />
                  WZW_COCYCLE_AUDIT_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-pink-400" />
                Chiral Anomaly Wess-Zumino-Witten (WZW) Non-Abelian Differential Form Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Topological differential form cryptographic sentinel verifying Maurer-Cartan 1-forms and gauge-invariant 5-form winding numbers (n_WZW = 3). Delivers -116.0 dB side-channel rejection against zero-day cryptographic tampering.
              </p>
            </div>
            <button
              type="button"
              data-testid="evaluate-wzw-cocycle-btn"
              onClick={() => handleEvaluateWzwCocycle()}
              disabled={evaluatingWzwCocycle}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-pink-500 to-rose-600 hover:from-pink-400 hover:to-rose-500 text-white shadow-lg shadow-pink-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {evaluatingWzwCocycle ? "Evaluating WZW Cocycle..." : "Evaluate WZW Cocycle"}
            </button>
          </div>

          {/* Receipt Banner */}
          {wzwReceipt && (
            <div data-testid="chiral-anomaly-wzw-receipt" className="p-4 rounded-xl bg-pink-950/40 border border-pink-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-pink-400" />
                <span className="text-xs font-mono text-pink-200">
                  Cocycle Sealed: <strong className="text-white">{wzwReceipt.evaluation_id}</strong> | Manifold: <strong className="text-white">{wzwReceipt.manifold_id}</strong> | Degree: <strong className="text-white">{wzwReceipt.differential_order}-Form</strong> | Status: <strong className="text-pink-300">{wzwReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-pink-400/80">{wzwReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">{wzwPosture?.sentinel_id || "CAWS-WESS-ZUMINO-WITTEN-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">WZW Level (n)</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">n = {wzwPosture?.quantized_wzw_level_n || 3}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Side-Channel Rejection</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{wzwPosture?.sidechannel_leakage_rejection_db || -116.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Cocycle Fidelity</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{wzwPosture?.chiral_anomaly_cancellation_fidelity_percent || 99.99999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-pink-400" />
              Chiral Anomaly Differential Form Manifolds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Manifold ID</th>
                    <th className="py-2.5 px-3">Topology</th>
                    <th className="py-2.5 px-3">Maurer-Cartan 1-Form</th>
                    <th className="py-2.5 px-3">Current Divergence</th>
                    <th className="py-2.5 px-3">Winding No.</th>
                    <th className="py-2.5 px-3 text-right">Differential Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {wzwManifolds.map((m) => (
                    <tr key={m.manifold_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{m.manifold_id}</td>
                      <td className="py-3 px-3 text-pink-300 font-sans text-[11px] font-bold">{m.topology}</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{m.maurer_cartan_one_form}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{m.baryon_current_divergence_gev.toExponential(1)} GeV</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">n = {m.winding_number}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-pink-500/10 text-pink-400 border border-pink-500/20">
                          {m.differential_status}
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

      {/* TAB 133: Epoch of Reionization 21-cm Neutral Hydrogen Hyperfine Line Global Tomography Yield DAO */}
      {activeTab === "cosmic_reionization_21cm_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900/60 to-slate-950/80 border border-amber-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 133 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-amber-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-pulse" />
                  COSMIC_DAWN_TOMOGRAPHY_OPTIMAL
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                Epoch of Reionization 21-cm Neutral Hydrogen Hyperfine Line Global Tomography Yield DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Decentralized yield treasury backing early-universe 21-cm neutral hydrogen spin-temperature tomography across redshifts z = 6.0 to 20.0. Accretes liquidity yields across $660.0Q USD in staked capital at 26.4% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-cosmic-reionization-btn"
              onClick={() => handleStakeCosmicReionization()}
              disabled={stakingReion}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-orange-600 hover:from-amber-400 hover:to-orange-500 text-slate-950 shadow-lg shadow-amber-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-slate-950" />
              {stakingReion ? "Staking Cosmic Dawn Capital..." : "Stake Cosmic Dawn Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {reionReceipt && (
            <div data-testid="cosmic-reionization-receipt" className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400" />
                <span className="text-xs font-mono text-amber-200">
                  Capital Staked: <strong className="text-white">{reionReceipt.stake_id}</strong> | Vault: <strong className="text-white">{reionReceipt.vault_id}</strong> | Volume: <strong className="text-white">${reionReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-amber-300">{reionReceipt.accrued_reionization_yield_apy}%</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-amber-400/80">{reionReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{reionSummary?.dao_id || "CR21-EPOCH-REIONIZATION-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Redshift Range</span>
              <p className="text-lg font-bold text-orange-400 mt-1 font-mono">z = {reionSummary?.redshift_range_z || "6.0 - 20.0"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Staked Dawn Capital</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">${reionSummary?.total_staked_cosmic_dawn_capital_quadrillion_usd || 660.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected Yield APY</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{reionSummary?.projected_annualized_yield_percent || 26.4}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-amber-400" />
              Cosmic Dawn 21-cm Hyperfine Neutral Hydrogen Tomography Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Astrophysical Regime</th>
                    <th className="py-2.5 px-3">Redshift Slice (z)</th>
                    <th className="py-2.5 px-3">Brightness (mK)</th>
                    <th className="py-2.5 px-3">Staked Capital</th>
                    <th className="py-2.5 px-3">Yield APY</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {reionVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.astrophysical_regime}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">z = {v.redshift_slice_z}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.brightness_temp_mk} mK</td>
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

print("Successfully injected Phase XLV into GlobalScaleSyndicateStudio.tsx!")
