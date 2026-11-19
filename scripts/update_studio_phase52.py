import os

studio_path = r"sage-web\src\components\GlobalScaleSyndicateStudio.tsx"

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
interfaces_code = """
// Directive 152: Tomita-Takesaki Modular Automorphism KMS Condition Thermal QFT Optical Backbone
export interface ModularKmsTelemetry {
  backbone_id: string;
  von_neumann_algebra_type: string;
  modular_parameter_beta: number;
  kms_thermal_equilibrium_ratio: number;
  optical_bus_throughput_pbps: number;
  modular_automorphism_fidelity_percent: number;
  status: string;
  active_modular_channels: number;
}

export interface ModularKmsChannel {
  channel_id: string;
  automorphism_manifold: string;
  inverse_temperature_beta: number;
  modular_flow_depth_t: number;
  optical_channel_throughput_pbps: number;
  status: string;
}

export interface ModularKmsEvolveReceipt {
  evolution_id: string;
  channel_id: string;
  flow_time_t: number;
  modular_operator_delta: number;
  relative_entropy_s_rel: number;
  kms_correlation_fidelity: number;
  timestamp: string;
  status: string;
}

// Directive 153: Non-Retarded Casimir-Polder Van der Waals Dispersion Force Cryptographic Sentinel
export interface CasimirPolderPosture {
  sentinel_id: string;
  dispersion_force_theory: string;
  dielectric_boundary_model: string;
  van_der_waals_c3_coefficient: number;
  sidechannel_leakage_rejection_db: number;
  dispersion_audit_fidelity_percent: number;
  status: string;
  active_dispersion_sectors: number;
}

export interface CasimirPolderSector {
  sector_id: string;
  dispersion_sector: string;
  surface_separation_nm: number;
  dispersion_force_pico_n: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface CasimirPolderAuditReceipt {
  audit_id: string;
  sector_id: string;
  probe_separation_nm: number;
  dispersion_potential_ev: number;
  casimir_force_pn: number;
  sidechannel_leakage_suppressed_db: number;
  timestamp: string;
  status: string;
}

// Directive 154: Adler-Bell-Jackiw (ABJ) Chiral Gauge Anomaly Axial Current Yield DAO
export interface ChiralAnomalySummary {
  dao_id: string;
  anomaly_equation: string;
  field_configuration: string;
  total_staked_axial_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  status: string;
  active_anomaly_vaults: number;
}

export interface ChiralAnomalyVault {
  vault_id: string;
  chiral_channel: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy: number;
  axial_charge_pumping_rate_c_s: number;
  status: string;
}

export interface ChiralAnomalyStakeReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  accrued_chiral_yield_apy: number;
  axial_current_density_a_m2: number;
  timestamp: string;
  status: string;
}
"""

anchor_interfaces = "export interface CosmicCensorshipStakeReceipt {"
if anchor_interfaces not in content:
    raise Exception(f"Could not find anchor_interfaces in {studio_path}")
pos_int = content.find(anchor_interfaces)
end_of_censor_receipt = content.find("}", pos_int) + 1
content = content[:end_of_censor_receipt] + "\n" + interfaces_code + content[end_of_censor_receipt:]

# 2. activeTab Union
active_tab_marker = '| "penrose_cosmic_censorship_singularity_dao"'
new_active_tabs = """    | "penrose_cosmic_censorship_singularity_dao"
    | "modular_hamiltonian_kms_condition_backbone"
    | "casimir_polder_dispersion_force_sentinel"
    | "chiral_anomaly_axial_current_harvest_dao\""""
content = content.replace(active_tab_marker, new_active_tabs, 1)

# 3. State Declarations
states_code = """
  // Tab 152: Modular KMS Condition Backbone States
  const [kmsTelemetry, setKmsTelemetry] = useState<ModularKmsTelemetry | null>(null);
  const [kmsChannels, setKmsChannels] = useState<ModularKmsChannel[]>([]);
  const [evolvingKmsFlow, setEvolvingKmsFlow] = useState<boolean>(false);
  const [kmsReceipt, setKmsReceipt] = useState<ModularKmsEvolveReceipt | null>(null);

  // Tab 153: Casimir-Polder Dispersion Force Sentinel States
  const [cpPosture, setCpPosture] = useState<CasimirPolderPosture | null>(null);
  const [cpSectors, setCpSectors] = useState<CasimirPolderSector[]>([]);
  const [auditingCpForce, setAuditingCpForce] = useState<boolean>(false);
  const [cpReceipt, setCpReceipt] = useState<CasimirPolderAuditReceipt | null>(null);

  // Tab 154: Chiral Anomaly DAO States
  const [chiralSummary, setChiralSummary] = useState<ChiralAnomalySummary | null>(null);
  const [chiralVaults, setChiralVaults] = useState<ChiralAnomalyVault[]>([]);
  const [stakingChiralAnomaly, setStakingChiralAnomaly] = useState<boolean>(false);
  const [chiralReceipt, setChiralReceipt] = useState<ChiralAnomalyStakeReceipt | null>(null);
"""
state_marker = "const [censorshipReceipt, setCensorshipReceipt] = useState<CosmicCensorshipStakeReceipt | null>(null);"
end_of_censor_state = content.find(state_marker) + len(state_marker)
content = content[:end_of_censor_state] + "\n" + states_code + content[end_of_censor_state:]

# 4. Action Handlers
action_handlers_code = """
  // Action: Evolve Modular Automorphism KMS Flow
  const handleEvolveModularKmsFlow = async (channelId: string = "TOMITA-MODULAR-ALPHA", flowTime: number = 14.5) => {
    setEvolvingKmsFlow(true);
    try {
      const res = await fetch("/api/infrastructure/modular-kms/evolve-automorphism", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, flow_time_t: flowTime }),
      });
      if (res.ok) {
        const data: ModularKmsEvolveReceipt = await res.json();
        setKmsReceipt(data);
      }
    } catch (err) {
      console.error("Modular KMS flow evolution failed", err);
    } finally {
      setEvolvingKmsFlow(false);
    }
  };

  // Action: Audit Casimir-Polder Dispersion Force Field
  const handleAuditCasimirPolder = async (sectorId: string = "CASIMIR-POLDER-POTENTIAL-CORE", separationNm: number = 1.2) => {
    setAuditingCpForce(true);
    try {
      const res = await fetch("/api/security/casimir-polder-sentinel/audit-dispersion-force", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, probe_separation_nm: separationNm }),
      });
      if (res.ok) {
        const data: CasimirPolderAuditReceipt = await res.json();
        setCpReceipt(data);
      }
    } catch (err) {
      console.error("Casimir-Polder dispersion audit failed", err);
    } finally {
      setAuditingCpForce(false);
    }
  };

  // Action: Stake Chiral Anomaly Axial Capital
  const handleStakeChiralAnomaly = async (vaultId: string = "ABJ-TRIANGLE-ANOMALY-CORE", stakeQuadrillion: number = 55.0) => {
    setStakingChiralAnomaly(true);
    try {
      const res = await fetch("/api/finance/chiral-anomaly-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: stakeQuadrillion }),
      });
      if (res.ok) {
        const data: ChiralAnomalyStakeReceipt = await res.json();
        setChiralReceipt(data);
      }
    } catch (err) {
      console.error("Chiral anomaly staking failed", err);
    } finally {
      setStakingChiralAnomaly(false);
    }
  };
"""
handler_marker = "const handleStakeCosmicCensorship ="
end_of_censor_handler = content.find("};", content.find(handler_marker)) + 2
content = content[:end_of_censor_handler] + "\n" + action_handlers_code + content[end_of_censor_handler:]

# 5. Navigation Buttons
nav_buttons_code = """
        <button
          type="button"
          data-testid="modular-kms-tab"
          onClick={() => setActiveTab("modular_hamiltonian_kms_condition_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "modular_hamiltonian_kms_condition_backbone"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          Modular KMS Backbone
        </button>

        <button
          type="button"
          data-testid="casimir-polder-tab"
          onClick={() => setActiveTab("casimir_polder_dispersion_force_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "casimir_polder_dispersion_force_sentinel"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-indigo-400" />
          Casimir-Polder Sentinel
        </button>

        <button
          type="button"
          data-testid="chiral-anomaly-tab"
          onClick={() => setActiveTab("chiral_anomaly_axial_current_harvest_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "chiral_anomaly_axial_current_harvest_dao"
              ? "border-yellow-400 text-yellow-400 bg-yellow-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-yellow-400" />
          ABJ Chiral Anomaly DAO
        </button>
"""
nav_marker = 'data-testid="cosmic-censorship-tab"'
end_of_censor_button = content.find("</button>", content.find(nav_marker)) + 9
content = content[:end_of_censor_button] + "\n" + nav_buttons_code + content[end_of_censor_button:]

# 6. JSX Panels for Tabs 152, 153, 154
panels_code = """
      {/* TAB 152: Tomita-Takesaki Modular Automorphism KMS Condition Thermal QFT Optical Backbone */}
      {activeTab === "modular_hamiltonian_kms_condition_backbone" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 152 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  MODULAR_KMS_AUTOMORPHISM_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-teal-400" />
                Tomita-Takesaki Modular Automorphism KMS Condition Thermal QFT Optical Backbone
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Type III_1 von Neumann factor modular automorphism group flow σ_t^φ(A) = Δ^(it) A Δ^(-it) satisfying the Kubo-Martin-Schwinger (KMS) thermal equilibrium condition. Optical bus throughput 4,000 Pbps.
              </p>
            </div>
            <button
              type="button"
              data-testid="evolve-kms-flow-btn"
              onClick={() => handleEvolveModularKmsFlow()}
              disabled={evolvingKmsFlow}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-500 to-emerald-600 hover:from-teal-400 hover:to-emerald-500 text-slate-950 shadow-lg shadow-teal-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-slate-950" />
              {evolvingKmsFlow ? "Evolving Flow..." : "Evolve Modular Automorphism"}
            </button>
          </div>

          {/* Receipt Banner */}
          {kmsReceipt && (
            <div data-testid="modular-kms-receipt" className="p-4 rounded-xl bg-teal-950/40 border border-teal-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400" />
                <span className="text-xs font-mono text-teal-200">
                  Modular Automorphism Evolved: <strong className="text-white">{kmsReceipt.evolution_id}</strong> | Channel: <strong className="text-white">{kmsReceipt.channel_id}</strong> | Operator Δ: <strong className="text-white">{kmsReceipt.modular_operator_delta}</strong> | Status: <strong className="text-teal-300">{kmsReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-teal-400/80">{kmsReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Backbone ID</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">{kmsTelemetry?.backbone_id || "TOMITA-KMS-BACKBONE-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Algebra Classification</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">Type III_1 Hyperfinite</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{kmsTelemetry?.optical_bus_throughput_pbps || 4000.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">KMS Fidelity</span>
              <p className="text-lg font-bold text-teal-300 mt-1 font-mono">{kmsTelemetry?.modular_automorphism_fidelity_percent || 99.99999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-teal-400" />
              Tomita-Takesaki Modular Channels &amp; KMS Flow Dynamics
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Automorphism Manifold</th>
                    <th className="py-2.5 px-3">Inverse Temp β</th>
                    <th className="py-2.5 px-3">Flow Depth (t)</th>
                    <th className="py-2.5 px-3">Throughput (Pbps)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(kmsChannels.length > 0 ? kmsChannels : [
                    { channel_id: "TOMITA-MODULAR-ALPHA", automorphism_manifold: "Tomita-Takesaki Modular Automorphism Group Flow sigma_t", inverse_temperature_beta: 1.0, modular_flow_depth_t: 14.5, optical_channel_throughput_pbps: 1000.0, status: "MODULAR_FLOW_LOCKED" },
                    { channel_id: "KMS-THERMAL-EQUILIBRIUM-BETA", automorphism_manifold: "Kubo-Martin-Schwinger Analytic Boundary State", inverse_temperature_beta: 1.0, modular_flow_depth_t: 18.2, optical_channel_throughput_pbps: 1000.0, status: "KMS_BOUNDARY_MATCHED" },
                    { channel_id: "VON-NEUMANN-TYPE-III-GAMMA", automorphism_manifold: "Type III_1 Hyperfinite Factor Substrate", inverse_temperature_beta: 1.0, modular_flow_depth_t: 22.0, optical_channel_throughput_pbps: 1000.0, status: "HYPERFINITE_STATE_CONVERGED" },
                    { channel_id: "MODULAR-HAMILTONIAN-DELTA", automorphism_manifold: "Relative Entropy Modular Hamiltonian Flow K = -ln(Delta)", inverse_temperature_beta: 1.0, modular_flow_depth_t: 16.8, optical_channel_throughput_pbps: 1000.0, status: "ENTROPY_FLOW_MAXIMAL" }
                  ]).map((c) => (
                    <tr key={c.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.channel_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{c.automorphism_manifold}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.inverse_temperature_beta.toFixed(1)}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{c.modular_flow_depth_t}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.optical_channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/20">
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

      {/* TAB 153: Non-Retarded Casimir-Polder Van der Waals Dispersion Force Cryptographic Sentinel */}
      {activeTab === "casimir_polder_dispersion_force_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/60 to-slate-950/80 border border-indigo-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 153 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  CASIMIR_POLDER_DISPERSION_SENTINEL_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-indigo-400" />
                Non-Retarded Casimir-Polder Van der Waals Dispersion Force Cryptographic Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Sub-nanometer quantum vacuum dispersion force clamping (U(r) ~ -C3/r3) via Lifshitz dielectric boundary formulation. Suppresses mechanical evanescent displacement attacks with -138.0 dB rejection.
              </p>
            </div>
            <button
              type="button"
              data-testid="audit-dispersion-force-btn"
              onClick={() => handleAuditCasimirPolder()}
              disabled={auditingCpForce}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-400 hover:to-purple-500 text-white shadow-lg shadow-indigo-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Shield className="w-4 h-4 text-white" />
              {auditingCpForce ? "Auditing Force..." : "Audit Dispersion Force Field"}
            </button>
          </div>

          {/* Receipt Banner */}
          {cpReceipt && (
            <div data-testid="casimir-polder-receipt" className="p-4 rounded-xl bg-indigo-950/40 border border-indigo-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400" />
                <span className="text-xs font-mono text-indigo-200">
                  Dispersion Field Audited: <strong className="text-white">{cpReceipt.audit_id}</strong> | Sector: <strong className="text-white">{cpReceipt.sector_id}</strong> | Force: <strong className="text-white">{cpReceipt.casimir_force_pn} pN</strong> | Status: <strong className="text-indigo-300">{cpReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-indigo-400/80">{cpReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">{cpPosture?.sentinel_id || "CASIMIR-POLDER-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Dispersion Formulation</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">Non-Retarded Lifshitz</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-pink-300 mt-1 font-mono">{cpPosture?.sidechannel_leakage_rejection_db || -138.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Dispersion Fidelity</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{cpPosture?.dispersion_audit_fidelity_percent || 99.99999}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-indigo-400" />
              Casimir-Polder Dispersion Force Sectors &amp; Dielectric Bounds
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Dispersion Sector</th>
                    <th className="py-2.5 px-3">Separation (nm)</th>
                    <th className="py-2.5 px-3">Force (pN)</th>
                    <th className="py-2.5 px-3">Rejection (dB)</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(cpSectors.length > 0 ? cpSectors : [
                    { sector_id: "CASIMIR-POLDER-POTENTIAL-CORE", dispersion_sector: "Atom-Surface Non-Retarded Potential U(r) ~ -C3/r3", surface_separation_nm: 1.2, dispersion_force_pico_n: 48.5, sidechannel_rejection_db: -139.5, status: "DISPERSION_POTENTIAL_PINNED" },
                    { sector_id: "LIFSHITZ-DIELECTRIC-LAYER", dispersion_sector: "Lifshitz General Retarded Dielectric Dispersion Model", surface_separation_nm: 2.5, dispersion_force_pico_n: 32.0, sidechannel_rejection_db: -138.0, status: "DIELECTRIC_PERMITTIVITY_BALANCED" },
                    { sector_id: "EVANESCENT-FIELD-ABSORBER", dispersion_sector: "Evanescent Vacuum Polariton Dampener", surface_separation_nm: 1.8, dispersion_force_pico_n: 41.2, sidechannel_rejection_db: -137.0, status: "EVANESCENT_MODES_QUENCHED" },
                    { sector_id: "NANO-GAP-QUANTUM-LEVITATION", dispersion_sector: "Repulsive Casimir-Polder Metamaterial Barrier", surface_separation_nm: 3.0, dispersion_force_pico_n: -18.5, sidechannel_rejection_db: -140.0, status: "REPULSIVE_LEVITATION_ACTIVE" }
                  ]).map((s) => (
                    <tr key={s.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{s.sector_id}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{s.dispersion_sector}</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{s.surface_separation_nm} nm</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{s.dispersion_force_pico_n} pN</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{s.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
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

      {/* TAB 154: Adler-Bell-Jackiw (ABJ) Chiral Gauge Anomaly Axial Current Yield DAO */}
      {activeTab === "chiral_anomaly_axial_current_harvest_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-yellow-950/40 via-slate-900/60 to-slate-950/80 border border-yellow-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-yellow-500/10 text-yellow-400 border border-yellow-500/30">
                  Directive 154 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-yellow-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-yellow-400 animate-pulse" />
                  CHIRAL_AXIAL_CURRENT_HARVEST_OPTIMAL
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-yellow-400" />
                Adler-Bell-Jackiw (ABJ) Chiral Gauge Anomaly Axial Current Yield DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Topological non-conservation of the axial current (∂_μ j₅^μ = (e²/2π²) E·B). Harvesting quantum anomaly chiral pumping in parallel E·B field configurations, staking $1,000.0Q USD ($1.0 Sextillion USD) across 4 axial vaults at 37.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-chiral-anomaly-btn"
              onClick={() => handleStakeChiralAnomaly()}
              disabled={stakingChiralAnomaly}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-yellow-500 to-amber-600 hover:from-yellow-400 hover:to-amber-500 text-slate-950 shadow-lg shadow-yellow-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-slate-950" />
              {stakingChiralAnomaly ? "Staking Axial Capital..." : "Stake Axial Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {chiralReceipt && (
            <div data-testid="chiral-anomaly-receipt" className="p-4 rounded-xl bg-yellow-950/40 border border-yellow-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-yellow-400" />
                <span className="text-xs font-mono text-yellow-200">
                  Axial Capital Staked: <strong className="text-white">{chiralReceipt.stake_id}</strong> | Vault: <strong className="text-white">{chiralReceipt.vault_id}</strong> | Staked: <strong className="text-white">${chiralReceipt.staked_volume_quadrillion_usd}Q USD</strong> | APY: <strong className="text-yellow-300">{chiralReceipt.accrued_chiral_yield_apy}%</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-yellow-400/80">{chiralReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-yellow-400 mt-1 font-mono">{chiralSummary?.dao_id || "CHIRAL-ANOMALY-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Anomaly Equation</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">∂_μ j₅^μ = (e²/2π²) E·B</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${chiralSummary?.total_staked_axial_capital_quadrillion_usd || 1000.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected Yield</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{chiralSummary?.projected_annualized_yield_percent || 37.0}% APY</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-yellow-400" />
              Adler-Bell-Jackiw Axial Current Harvest Vaults &amp; Topological Tranches
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Chiral Channel</th>
                    <th className="py-2.5 px-3">Allocated ($Q)</th>
                    <th className="py-2.5 px-3">Yield APY</th>
                    <th className="py-2.5 px-3">Axial Pumping Rate</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(chiralVaults.length > 0 ? chiralVaults : [
                    { vault_id: "ABJ-TRIANGLE-ANOMALY-CORE", chiral_channel: "Axial Current Non-Conservation Harvester", allocated_capital_quadrillion_usd: 300.0, projected_yield_apy: 40.0, axial_charge_pumping_rate_c_s: 8.4e16, status: "AXIAL_CHARGE_PUMPING_OPTIMAL" },
                    { vault_id: "CHIRAL-MAGNETIC-EFFECT-VAULT", chiral_channel: "Parallel E·B Topological Vector Current Facility", allocated_capital_quadrillion_usd: 260.0, projected_yield_apy: 38.0, axial_charge_pumping_rate_c_s: 7.2e16, status: "CHIRAL_CURRENT_SUSTAINED" },
                    { vault_id: "WEYL-NODE-SEPARATION-POOL", chiral_channel: "Condensed Matter Weyl Semimetal Chiral Nodes", allocated_capital_quadrillion_usd: 230.0, projected_yield_apy: 35.5, axial_charge_pumping_rate_c_s: 6.5e16, status: "FERMI_ARC_TRANSPORT_LOCKED" },
                    { vault_id: "INSTANTON-WINDING-CHARGE-DEX", chiral_channel: "QCD Topological Charge Delta Q5 = 2 Nf Delta nu Tranche", allocated_capital_quadrillion_usd: 210.0, projected_yield_apy: 34.5, axial_charge_pumping_rate_c_s: 5.8e16, status: "WINDING_NUMBER_HARVESTED" }
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-yellow-300 font-sans text-[11px] font-bold">{v.chiral_channel}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{v.projected_yield_apy}%</td>
                      <td className="py-3 px-3 text-slate-300 font-bold">{v.axial_charge_pumping_rate_c_s.toExponential(1)} C/s</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-yellow-500/10 text-yellow-400 border border-yellow-500/20">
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

end_pos = content.rfind("      )}\n\n\n    </div>\n  );\n}")
if end_pos != -1:
    content = content[:end_pos + 8] + "\n" + panels_code + "\n\n    </div>\n  );\n}"
else:
    idx = content.rfind("</div>\n  );\n}")
    content = content[:idx] + "\n" + panels_code + "\n    </div>\n  );\n}"

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LII into GlobalScaleSyndicateStudio.tsx!")
