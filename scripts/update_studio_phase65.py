import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "fukaya_category_a_infinity_bus"
    | "khovanov_homology_knot_sentinel"
    | "donaldson_thomas_sheaf_dao"
  >("cti");"""

new_tab_state = """    | "fukaya_category_a_infinity_bus"
    | "khovanov_homology_knot_sentinel"
    | "donaldson_thomas_sheaf_dao"
    | "moore_tate_k_theory_bus"
    | "atiyah_patodi_singer_eta_sentinel"
    | "grothendieck_serre_torsor_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface DonaldsonThomasReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_dt_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface DonaldsonThomasReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_dt_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXV: Moore-Tate Morava K-Theory Bus (Tab 191)
export interface MoravaTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  formal_group_obstruction: number;
  chromatic_filtration_fidelity: number;
  chromatic_height: number;
  active_morava_channels: number;
  timestamp: string;
}

export interface MoravaChannel {
  channel_id: string;
  chromatic_tier: string;
  formal_group_height: number;
  deformation_parameter_v: number;
  throughput_pbps: number;
  status: string;
}

export interface MoravaReceipt {
  modulation_id: string;
  channel_id: string;
  formal_group_bias_rad: number;
  chromatic_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXV: Atiyah-Patodi-Singer Eta Sentinel (Tab 192)
export interface ApsPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  boundary_anomaly_rejection_db: number;
  aps_index_stability: number;
  spectral_flow_count: number;
  active_aps_sectors: number;
  timestamp: string;
}

export interface ApsSector {
  sector_id: string;
  boundary_condition: string;
  eta_zero_value: number;
  spectral_flow: number;
  rejection_db: number;
  status: string;
}

export interface ApsReceipt {
  clamp_id: string;
  sector_id: string;
  spectral_bias_rad: number;
  effective_rejection_db: number;
  aps_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXV: Grothendieck-Serre Torsor DAO (Tab 193)
export interface GrothendieckSerreSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_torsor_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  local_triviality_convergence_percent: number;
  active_torsor_vaults: number;
  timestamp: string;
}

export interface GrothendieckSerreVault {
  vault_id: string;
  torsor_type: string;
  staked_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  nisnevich_topology_phase: string;
  status: string;
}

export interface GrothendieckSerreReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_torsor_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LXIV States: Donaldson-Thomas DAO (Tab 190)
  const [dtSummary] = useState<DonaldsonThomasSummary | null>(null);
  const [dtVaults] = useState<DonaldsonThomasVault[]>([]);
  const [stakingDt, setStakingDt] = useState<boolean>(false);
  const [dtReceipt, setDtReceipt] = useState<DonaldsonThomasReceipt | null>(null);"""

new_states = """  // Phase LXIV States: Donaldson-Thomas DAO (Tab 190)
  const [dtSummary] = useState<DonaldsonThomasSummary | null>(null);
  const [dtVaults] = useState<DonaldsonThomasVault[]>([]);
  const [stakingDt, setStakingDt] = useState<boolean>(false);
  const [dtReceipt, setDtReceipt] = useState<DonaldsonThomasReceipt | null>(null);

  // Phase LXV States: Morava K-Theory Bus (Tab 191)
  const [moravaTelemetry] = useState<MoravaTelemetry | null>(null);
  const [moravaChannels] = useState<MoravaChannel[]>([]);
  const [modulatingMorava, setModulatingMorava] = useState<boolean>(false);
  const [moravaReceipt, setMoravaReceipt] = useState<MoravaReceipt | null>(null);

  // Phase LXV States: APS Eta Sentinel (Tab 192)
  const [apsPosture] = useState<ApsPosture | null>(null);
  const [apsSectors] = useState<ApsSector[]>([]);
  const [clampingAps, setClampingAps] = useState<boolean>(false);
  const [apsReceipt, setApsReceipt] = useState<ApsReceipt | null>(null);

  // Phase LXV States: Grothendieck-Serre DAO (Tab 193)
  const [torsorSummary] = useState<GrothendieckSerreSummary | null>(null);
  const [torsorVaults] = useState<GrothendieckSerreVault[]>([]);
  const [stakingTorsor, setStakingTorsor] = useState<boolean>(false);
  const [torsorReceipt, setTorsorReceipt] = useState<GrothendieckSerreReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake Donaldson-Thomas Capital (Tab 190)
  const handleStakeDt = async (vaultId: string = "DONALDSON-THOMAS-CORE-ALPHA", volume: number = 50.0) => {
    setStakingDt(true);
    try {
      const res = await fetch("/api/finance/donaldson-thomas-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: DonaldsonThomasReceipt = await res.json();
        setDtReceipt(data);
      }
    } catch (err) {
      console.error("Donaldson-Thomas capital stake failed", err);
    } finally {
      setStakingDt(false);
    }
  };"""

new_handlers = """  // Action: Stake Donaldson-Thomas Capital (Tab 190)
  const handleStakeDt = async (vaultId: string = "DONALDSON-THOMAS-CORE-ALPHA", volume: number = 50.0) => {
    setStakingDt(true);
    try {
      const res = await fetch("/api/finance/donaldson-thomas-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: DonaldsonThomasReceipt = await res.json();
        setDtReceipt(data);
      }
    } catch (err) {
      console.error("Donaldson-Thomas capital stake failed", err);
    } finally {
      setStakingDt(false);
    }
  };

  // Action: Modulate Morava K-Theory Channel (Tab 191)
  const handleModulateMorava = async (channelId: string = "MORAVA-K3-CHROMATIC-ALPHA", bias: number = 1.4142) => {
    setModulatingMorava(true);
    try {
      const res = await fetch("/api/infrastructure/morava-k-theory-bus/modulate-morava", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, formal_group_bias_rad: bias }),
      });
      if (res.ok) {
        const data: MoravaReceipt = await res.json();
        setMoravaReceipt(data);
      }
    } catch (err) {
      console.error("Morava K-Theory modulation failed", err);
    } finally {
      setModulatingMorava(false);
    }
  };

  // Action: Clamp APS Eta Sector (Tab 192)
  const handleClampAps = async (sectorId: string = "APS-SPECTRAL-CORE-ALPHA", bias: number = 0.7071) => {
    setClampingAps(true);
    try {
      const res = await fetch("/api/security/aps-eta-sentinel/clamp-aps", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, spectral_bias_rad: bias }),
      });
      if (res.ok) {
        const data: ApsReceipt = await res.json();
        setApsReceipt(data);
      }
    } catch (err) {
      console.error("APS Eta clamping failed", err);
    } finally {
      setClampingAps(false);
    }
  };

  // Action: Stake Grothendieck-Serre Torsor Capital (Tab 193)
  const handleStakeTorsor = async (vaultId: string = "GROTHENDIECK-SERRE-CORE-ALPHA", volume: number = 50.0) => {
    setStakingTorsor(true);
    try {
      const res = await fetch("/api/finance/grothendieck-serre-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: GrothendieckSerreReceipt = await res.json();
        setTorsorReceipt(data);
      }
    } catch (err) {
      console.error("Grothendieck-Serre capital stake failed", err);
    } finally {
      setStakingTorsor(false);
    }
  };"""

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="donaldson-thomas-tab"
          onClick={() => setActiveTab("donaldson_thomas_sheaf_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "donaldson_thomas_sheaf_dao"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-teal-400" />
          Donaldson-Thomas DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="donaldson-thomas-tab"
          onClick={() => setActiveTab("donaldson_thomas_sheaf_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "donaldson_thomas_sheaf_dao"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-teal-400" />
          Donaldson-Thomas DAO
        </button>

        <button
          type="button"
          data-testid="morava-k-theory-tab"
          onClick={() => setActiveTab("moore_tate_k_theory_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "moore_tate_k_theory_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4 text-cyan-400" />
          Morava K-Theory Bus
        </button>

        <button
          type="button"
          data-testid="aps-eta-tab"
          onClick={() => setActiveTab("atiyah_patodi_singer_eta_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "atiyah_patodi_singer_eta_sentinel"
              ? "border-pink-400 text-pink-400 bg-pink-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-pink-400" />
          APS Eta Sentinel
        </button>

        <button
          type="button"
          data-testid="grothendieck-serre-tab"
          onClick={() => setActiveTab("grothendieck_serre_torsor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "grothendieck_serre_torsor_dao"
              ? "border-orange-400 text-orange-400 bg-orange-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-orange-400" />
          Grothendieck-Serre DAO
        </button>"""

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 191, 192, 193)
panel_closing = """        </div>
      )}

    </div>
  );
}"""

panels_191_192_193 = """        </div>
      )}

      {/* TAB 191: Moore-Tate Morava K-Theory Chromatic Interconnect Bus */}
      {activeTab === "moore_tate_k_theory_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/40 to-blue-950/30 border border-cyan-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 191 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  MORAVA_K_CHROMATIC_BUS_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Layers className="w-5 h-5 text-cyan-400" />
                Moore-Tate Morava K-Theory Chromatic Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Higher chromatic homotopy theory and Morava K(n)-theories at height n=3, routing 6,600.0 Pbps throughput with zero formal group law obstruction.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-morava-btn"
              onClick={() => handleModulateMorava("MORAVA-K3-CHROMATIC-ALPHA", 1.4142)}
              disabled={modulatingMorava}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-cyan-600 hover:bg-cyan-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Cpu className="w-4 h-4 text-white" />
              {modulatingMorava ? "Modulating..." : "Modulate Morava Chromatic Channel"}
            </button>
          </div>

          {moravaReceipt && (
            <div data-testid="morava-k-theory-receipt" className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-cyan-400" />
                <span className="text-xs font-mono text-cyan-200">
                  Morava K-Theory Modulated: <strong className="text-white">{moravaReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{moravaReceipt.channel_id}</strong> | Formal Group Bias: <strong className="text-cyan-300">{moravaReceipt.formal_group_bias_rad} rad</strong> | Chromatic Fidelity: <strong className="text-emerald-300">{moravaReceipt.chromatic_fidelity}</strong> | Status: <strong className="text-cyan-300">{moravaReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Optical Bus Throughput</span>
              <p className="text-xl font-bold text-white font-mono">{moravaTelemetry?.optical_bus_throughput_pbps ?? 6600.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Formal Group Obstruction</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{moravaTelemetry?.formal_group_obstruction ?? 0.0}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Chromatic Filtration Fidelity</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">{( (moravaTelemetry?.chromatic_filtration_fidelity ?? 0.99999999) * 100 ).toFixed(6)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Morava Channels</span>
              <p className="text-xl font-bold text-white font-mono">{moravaChannels.length > 0 ? moravaChannels.length : (moravaTelemetry?.active_morava_channels ?? 4)} Channels</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Layers className="w-4 h-4 text-cyan-400" />
              Morava K(3) Chromatic Filtration Waveguide Channels
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(moravaChannels.length > 0 ? moravaChannels : [
                { channel_id: "MORAVA-K3-CHROMATIC-ALPHA", chromatic_tier: "HEIGHT-3-LUBIN-TATE", formal_group_height: 3, deformation_parameter_v: 1.4142, throughput_pbps: 1650.0, status: "OPERATIONAL" },
                { channel_id: "LUBIN-TATE-MODULI-BETA", chromatic_tier: "E_N-DEFORMATION-RING", formal_group_height: 3, deformation_parameter_v: 1.7320, throughput_pbps: 1650.0, status: "OPERATIONAL" },
                { channel_id: "ADAMS-NOVIKOV-GAMMA", chromatic_tier: "BP-SPECTRAL-SEQUENCE", formal_group_height: 3, deformation_parameter_v: 2.2360, throughput_pbps: 1650.0, status: "OPERATIONAL" },
                { channel_id: "LANDWEBER-EXACT-DELTA", chromatic_tier: "FLAT-FUNCTOR-COHOMOLOGY", formal_group_height: 3, deformation_parameter_v: 2.6457, throughput_pbps: 1650.0, status: "OPERATIONAL" },
              ]).map((c) => (
                <div key={c.channel_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-cyan-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-cyan-400">{c.channel_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">{c.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Chromatic Tier:</span><span className="font-mono text-white text-[11px]">{c.chromatic_tier}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Height h:</span><span className="font-mono text-cyan-300">{c.formal_group_height}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Deformation v:</span><span className="font-mono text-emerald-300">{c.deformation_parameter_v} a.u.</span></div>
                    <div className="flex justify-between text-slate-400"><span>Throughput:</span><span className="font-mono text-white">{c.throughput_pbps} Pbps</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 192: Atiyah-Patodi-Singer Eta Sentinel */}
      {activeTab === "atiyah_patodi_singer_eta_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-pink-950/40 via-slate-900/40 to-purple-950/30 border border-pink-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-pink-500/10 text-pink-400 border border-pink-500/30">
                  Directive 192 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-pink-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-pink-400 animate-pulse" />
                  APS_ETA_SENTINEL_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-pink-400" />
                Atiyah-Patodi-Singer Eta-Invariant Spectral Flow Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spectral asymmetry of Dirac operators on manifolds with boundary, enforcing -168.0 dB boundary anomaly rejection and 99.9999999999% APS index stability.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-aps-btn"
              onClick={() => handleClampAps("APS-SPECTRAL-CORE-ALPHA", 0.7071)}
              disabled={clampingAps}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-pink-600 hover:bg-pink-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingAps ? "Clamping..." : "Clamp APS Spectral Sector"}
            </button>
          </div>

          {apsReceipt && (
            <div data-testid="aps-eta-receipt" className="p-4 rounded-xl bg-pink-950/30 border border-pink-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-pink-400" />
                <span className="text-xs font-mono text-pink-200">
                  APS Eta Clamped: <strong className="text-white">{apsReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{apsReceipt.sector_id}</strong> | Spectral Bias: <strong className="text-pink-300">{apsReceipt.spectral_bias_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{apsReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{apsReceipt.aps_stability}</strong> | Status: <strong className="text-pink-300">{apsReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Boundary Anomaly Rejection</span>
              <p className="text-xl font-bold text-red-400 font-mono">{apsPosture?.boundary_anomaly_rejection_db ?? -168.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">APS Index Stability</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{( (apsPosture?.aps_index_stability ?? 0.999999999999) * 100 ).toFixed(8)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Spectral Flow Count</span>
              <p className="text-xl font-bold text-white font-mono">{apsPosture?.spectral_flow_count ?? 48} modes</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active APS Sectors</span>
              <p className="text-xl font-bold text-white font-mono">{apsSectors.length > 0 ? apsSectors.length : (apsPosture?.active_aps_sectors ?? 4)} Sectors</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Shield className="w-4 h-4 text-pink-400" />
              Atiyah-Patodi-Singer Spectral Asymmetry Sectors
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(apsSectors.length > 0 ? apsSectors : [
                { sector_id: "APS-SPECTRAL-CORE-ALPHA", boundary_condition: "P_PLUS-ATIYAH-PATODI-SINGER", eta_zero_value: 0.5, spectral_flow: 12, rejection_db: -168.0, status: "ARMED" },
                { sector_id: "BOUNDARY-ANOMALY-BETA", boundary_condition: "PARITY-ANOMALY-CANCELLATION", eta_zero_value: -0.25, spectral_flow: 12, rejection_db: -168.5, status: "ARMED" },
                { sector_id: "SPECTRAL-FLOW-GAMMA", boundary_condition: "ZERO-MODE-CROSSING-CHAMBER", eta_zero_value: 0.75, spectral_flow: 12, rejection_db: -169.0, status: "ARMED" },
                { sector_id: "GRAVITATIONAL-INSTANTON-DELTA", boundary_condition: "EGUCHI-HANSON-ORBIFOLD-S3", eta_zero_value: 0.125, spectral_flow: 12, rejection_db: -168.2, status: "ARMED" },
              ]).map((s) => (
                <div key={s.sector_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-pink-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-pink-400">{s.sector_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-pink-500/10 text-pink-400 border border-pink-500/30">{s.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Boundary Cond:</span><span className="font-mono text-white text-[11px]">{s.boundary_condition}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Eta Value:</span><span className="font-mono text-pink-300">{s.eta_zero_value}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Spectral Flow:</span><span className="font-mono text-cyan-300">{s.spectral_flow}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Rejection:</span><span className="font-mono text-red-300">{s.rejection_db} dB</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 193: Grothendieck-Serre Principal Bundle Torsor Arbitrage DAO */}
      {activeTab === "grothendieck_serre_torsor_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-orange-950/40 via-slate-900/40 to-amber-950/30 border border-orange-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                  Directive 193 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-orange-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-orange-400 animate-pulse" />
                  GROTHENDIECK_SERRE_TORSOR_ARBITRAGE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-orange-400" />
                Grothendieck-Serre Principal Bundle Torsor Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Non-abelian cohomology and reductive group scheme torsors over regular schemes, staking $1,650.0Q USD across 4 etale-torsor yield vaults at 64.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-torsor-btn"
              onClick={() => handleStakeTorsor("GROTHENDIECK-SERRE-CORE-ALPHA", 50.0)}
              disabled={stakingTorsor}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-orange-600 hover:bg-orange-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Zap className="w-4 h-4 text-white" />
              {stakingTorsor ? "Staking..." : "Stake Grothendieck-Serre Capital"}
            </button>
          </div>

          {torsorReceipt && (
            <div data-testid="grothendieck-serre-receipt" className="p-4 rounded-xl bg-orange-950/30 border border-orange-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-orange-400" />
                <span className="text-xs font-mono text-orange-200">
                  Grothendieck-Serre Capital Staked: <strong className="text-white">{torsorReceipt.stake_id}</strong> | Vault: <strong className="text-white">{torsorReceipt.vault_id}</strong> | Volume: <strong className="text-orange-300">${torsorReceipt.staked_volume_quadrillion_usd}Q USD</strong> | Total Staked: <strong className="text-yellow-300">${torsorReceipt.total_staked_torsor_capital_quadrillion_usd}Q USD</strong> | APY: <strong className="text-orange-300">{torsorReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-orange-300">{torsorReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Total Staked Torsor Capital</span>
              <p className="text-xl font-bold text-white font-mono">${torsorSummary?.total_staked_torsor_capital_quadrillion_usd ?? 1650.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Projected Annual Yield</span>
              <p className="text-xl font-bold text-orange-400 font-mono">{torsorSummary?.projected_annualized_yield_percent ?? 64.0}% APY</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Local Triviality Convergence</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{torsorSummary?.local_triviality_convergence_percent ?? 99.99999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Torsor Vaults</span>
              <p className="text-xl font-bold text-white font-mono">{torsorVaults.length > 0 ? torsorVaults.length : (torsorSummary?.active_torsor_vaults ?? 4)} Vaults</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-orange-400" />
              Grothendieck-Serre Nisnevich Torsor Yield Vaults
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(torsorVaults.length > 0 ? torsorVaults : [
                { vault_id: "GROTHENDIECK-SERRE-CORE-ALPHA", torsor_type: "REDUCTIVE-GROUP-GL_N", staked_capital_quadrillion_usd: 450.0, projected_yield_apy_percent: 64.5, nisnevich_topology_phase: "TRIVIAL-LOCALLY", status: "ACTIVE" },
                { vault_id: "NISNEVICH-TOPOLOGY-POOL", torsor_type: "DECOMPOSED-ETALE-COVER", staked_capital_quadrillion_usd: 420.0, projected_yield_apy_percent: 63.8, nisnevich_topology_phase: "COMPLETELY-DECOMPOSED", status: "ACTIVE" },
                { vault_id: "PRINCIPAL-BUNDLE-TORSOR-DEX", torsor_type: "FUNCTION-FIELD-TRIVIALIZATION", staked_capital_quadrillion_usd: 430.0, projected_yield_apy_percent: 64.2, nisnevich_topology_phase: "GENERIC-FIBRE-SEALED", status: "ACTIVE" },
                { vault_id: "AZUMAYA-ALGEBRA-VAULT", torsor_type: "BRAUER-TORSION-CLASS", staked_capital_quadrillion_usd: 350.0, projected_yield_apy_percent: 63.5, nisnevich_topology_phase: "AZUMAYA-REGULAR", status: "ACTIVE" },
              ]).map((v) => (
                <div key={v.vault_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-orange-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-orange-400">{v.vault_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-orange-500/10 text-orange-400 border border-orange-500/30">{v.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Torsor Type:</span><span className="font-mono text-white text-[11px]">{v.torsor_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Staked Capital:</span><span className="font-mono text-yellow-300">${v.staked_capital_quadrillion_usd}Q USD</span></div>
                    <div className="flex justify-between text-slate-400"><span>Projected Yield:</span><span className="font-mono text-orange-300">{v.projected_yield_apy_percent}% APY</span></div>
                    <div className="flex justify-between text-slate-400"><span>Nisnevich Phase:</span><span className="font-mono text-cyan-300">{v.nisnevich_topology_phase}</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

    </div>
  );
}"""

if panel_closing not in content:
    print("Error: panel_closing not found")
    exit(1)

content = content.replace(panel_closing, panels_191_192_193)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXV!")
