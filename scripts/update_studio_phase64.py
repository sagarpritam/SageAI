import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "haag_kastler_net_bus"
    | "seiberg_witten_monopole_sentinel"
    | "nekrasov_instanton_dao"
  >("cti");"""

new_tab_state = """    | "haag_kastler_net_bus"
    | "seiberg_witten_monopole_sentinel"
    | "nekrasov_instanton_dao"
    | "fukaya_category_a_infinity_bus"
    | "khovanov_homology_knot_sentinel"
    | "donaldson_thomas_sheaf_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface NekrasovReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_nekrasov_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface NekrasovReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_nekrasov_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXIV: Fukaya Category A-Infinity Algebra Bus (Tab 188)
export interface FukayaTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  optical_bus_throughput_pbps: number;
  maslov_index_obstruction: number;
  floer_cohomology_fidelity: number;
  active_fukaya_channels: number;
  lagrangian_submanifolds: number;
  timestamp: string;
}

export interface FukayaChannel {
  channel_id: string;
  submanifold_pair: string;
  maslov_index: number;
  symplectic_area_au: number;
  throughput_pbps: number;
  status: string;
}

export interface FukayaReceipt {
  modulation_id: string;
  channel_id: string;
  symplectic_flux_rad: number;
  maslov_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXIV: Khovanov Homology Knot Sentinel (Tab 189)
export interface KhovanovPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  braid_tampering_rejection_db: number;
  reidemeister_stability: number;
  bigraded_homology_dimension: number;
  active_khovanov_sectors: number;
  timestamp: string;
}

export interface KhovanovSector {
  sector_id: string;
  grading_coordinates: string;
  euler_characteristic_jones: number;
  homology_dimension: number;
  rejection_db: number;
  status: string;
}

export interface KhovanovReceipt {
  clamp_id: string;
  sector_id: string;
  crossing_mutation_rad: number;
  effective_rejection_db: number;
  reidemeister_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXIV: Donaldson-Thomas Sheaf & CoHA DAO (Tab 190)
export interface DonaldsonThomasSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_dt_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  wall_crossing_convergence_percent: number;
  active_dt_vaults: number;
  timestamp: string;
}

export interface DonaldsonThomasVault {
  vault_id: string;
  invariant_type: string;
  staked_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  wall_crossing_phase: string;
  status: string;
}

export interface DonaldsonThomasReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_dt_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LXIII States: Nekrasov Instanton DAO (Tab 187)
  const [nekrasovSummary] = useState<NekrasovSummary | null>(null);
  const [nekrasovVaults] = useState<NekrasovVault[]>([]);
  const [stakingNekrasov, setStakingNekrasov] = useState<boolean>(false);
  const [nekrasovReceipt, setNekrasovReceipt] = useState<NekrasovReceipt | null>(null);"""

new_states = """  // Phase LXIII States: Nekrasov Instanton DAO (Tab 187)
  const [nekrasovSummary] = useState<NekrasovSummary | null>(null);
  const [nekrasovVaults] = useState<NekrasovVault[]>([]);
  const [stakingNekrasov, setStakingNekrasov] = useState<boolean>(false);
  const [nekrasovReceipt, setNekrasovReceipt] = useState<NekrasovReceipt | null>(null);

  // Phase LXIV States: Fukaya Category Bus (Tab 188)
  const [fukayaTelemetry] = useState<FukayaTelemetry | null>(null);
  const [fukayaChannels] = useState<FukayaChannel[]>([]);
  const [modulatingFukaya, setModulatingFukaya] = useState<boolean>(false);
  const [fukayaReceipt, setFukayaReceipt] = useState<FukayaReceipt | null>(null);

  // Phase LXIV States: Khovanov Homology Sentinel (Tab 189)
  const [khovanovPosture] = useState<KhovanovPosture | null>(null);
  const [khovanovSectors] = useState<KhovanovSector[]>([]);
  const [clampingKhovanov, setClampingKhovanov] = useState<boolean>(false);
  const [khovanovReceipt, setKhovanovReceipt] = useState<KhovanovReceipt | null>(null);

  // Phase LXIV States: Donaldson-Thomas DAO (Tab 190)
  const [dtSummary] = useState<DonaldsonThomasSummary | null>(null);
  const [dtVaults] = useState<DonaldsonThomasVault[]>([]);
  const [stakingDt, setStakingDt] = useState<boolean>(false);
  const [dtReceipt, setDtReceipt] = useState<DonaldsonThomasReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake Nekrasov Instanton Capital (Tab 187)
  const handleStakeNekrasov = async (vaultId: string = "NEKRASOV-OMEGA-CORE-ALPHA", volume: number = 50.0) => {
    setStakingNekrasov(true);
    try {
      const res = await fetch("/api/finance/nekrasov-instanton-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: NekrasovReceipt = await res.json();
        setNekrasovReceipt(data);
      }
    } catch (err) {
      console.error("Nekrasov Instanton capital stake failed", err);
    } finally {
      setStakingNekrasov(false);
    }
  };"""

new_handlers = """  // Action: Stake Nekrasov Instanton Capital (Tab 187)
  const handleStakeNekrasov = async (vaultId: string = "NEKRASOV-OMEGA-CORE-ALPHA", volume: number = 50.0) => {
    setStakingNekrasov(true);
    try {
      const res = await fetch("/api/finance/nekrasov-instanton-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: NekrasovReceipt = await res.json();
        setNekrasovReceipt(data);
      }
    } catch (err) {
      console.error("Nekrasov Instanton capital stake failed", err);
    } finally {
      setStakingNekrasov(false);
    }
  };

  // Action: Modulate Fukaya Category Channel (Tab 188)
  const handleModulateFukaya = async (channelId: string = "FUKAYA-LAGRANGIAN-ALPHA", flux: number = 1.6180) => {
    setModulatingFukaya(true);
    try {
      const res = await fetch("/api/infrastructure/fukaya-category-bus/modulate-fukaya", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, symplectic_flux_rad: flux }),
      });
      if (res.ok) {
        const data: FukayaReceipt = await res.json();
        setFukayaReceipt(data);
      }
    } catch (err) {
      console.error("Fukaya Category modulation failed", err);
    } finally {
      setModulatingFukaya(false);
    }
  };

  // Action: Clamp Khovanov Homology Sector (Tab 189)
  const handleClampKhovanov = async (sectorId: string = "KHOVANOV-CORE-ALPHA", mutation: number = 0.7854) => {
    setClampingKhovanov(true);
    try {
      const res = await fetch("/api/security/khovanov-homology-sentinel/clamp-khovanov", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, crossing_mutation_rad: mutation }),
      });
      if (res.ok) {
        const data: KhovanovReceipt = await res.json();
        setKhovanovReceipt(data);
      }
    } catch (err) {
      console.error("Khovanov Homology clamping failed", err);
    } finally {
      setClampingKhovanov(false);
    }
  };

  // Action: Stake Donaldson-Thomas Capital (Tab 190)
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

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="nekrasov-instanton-tab"
          onClick={() => setActiveTab("nekrasov_instanton_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "nekrasov_instanton_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Nekrasov Instanton DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="nekrasov-instanton-tab"
          onClick={() => setActiveTab("nekrasov_instanton_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "nekrasov_instanton_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Nekrasov Instanton DAO
        </button>

        <button
          type="button"
          data-testid="fukaya-category-tab"
          onClick={() => setActiveTab("fukaya_category_a_infinity_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fukaya_category_a_infinity_bus"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-emerald-400" />
          Fukaya Category Bus
        </button>

        <button
          type="button"
          data-testid="khovanov-homology-tab"
          onClick={() => setActiveTab("khovanov_homology_knot_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "khovanov_homology_knot_sentinel"
              ? "border-purple-400 text-purple-400 bg-purple-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-purple-400" />
          Khovanov Sentinel
        </button>

        <button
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

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 188, 189, 190)
panel_closing = """        </div>
      )}

    </div>
  );
}"""

panels_188_189_190 = """        </div>
      )}

      {/* TAB 188: Fukaya Category A-Infinity Algebra Bus */}
      {activeTab === "fukaya_category_a_infinity_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/40 to-teal-950/30 border border-emerald-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 188 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  FUKAYA_A_INFINITY_BUS_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-emerald-400" />
                Fukaya Category A-Infinity Algebra Lagrangian Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Lagrangian submanifolds and pseudo-holomorphic polygons on symplectic Calabi-Yau 3-folds, routing 6,400.0 Pbps throughput with zero Maslov index obstruction.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-fukaya-btn"
              onClick={() => handleModulateFukaya("FUKAYA-LAGRANGIAN-ALPHA", 1.6180)}
              disabled={modulatingFukaya}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-emerald-600 hover:bg-emerald-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Cpu className="w-4 h-4 text-white" />
              {modulatingFukaya ? "Modulating..." : "Modulate Fukaya Lagrangian Channel"}
            </button>
          </div>

          {fukayaReceipt && (
            <div data-testid="fukaya-category-receipt" className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                <span className="text-xs font-mono text-emerald-200">
                  Fukaya Category Modulated: <strong className="text-white">{fukayaReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{fukayaReceipt.channel_id}</strong> | Symplectic Flux: <strong className="text-emerald-300">{fukayaReceipt.symplectic_flux_rad} rad</strong> | Maslov Fidelity: <strong className="text-cyan-300">{fukayaReceipt.maslov_fidelity}</strong> | Status: <strong className="text-emerald-300">{fukayaReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Optical Bus Throughput</span>
              <p className="text-xl font-bold text-white font-mono">{fukayaTelemetry?.optical_bus_throughput_pbps ?? 6400.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Maslov Index Obstruction</span>
              <p className="text-xl font-bold text-emerald-400 font-mono">{fukayaTelemetry?.maslov_index_obstruction ?? 0.0}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Floer Homology Fidelity</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{( (fukayaTelemetry?.floer_cohomology_fidelity ?? 0.99999999) * 100 ).toFixed(6)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Fukaya Channels</span>
              <p className="text-xl font-bold text-white font-mono">{fukayaChannels.length > 0 ? fukayaChannels.length : (fukayaTelemetry?.active_fukaya_channels ?? 4)} Channels</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Network className="w-4 h-4 text-emerald-400" />
              Fukaya Lagrangian Submanifold Intersection Channels
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(fukayaChannels.length > 0 ? fukayaChannels : [
                { channel_id: "FUKAYA-LAGRANGIAN-ALPHA", submanifold_pair: "L0-L1-TRANSVERSE", maslov_index: 2, symplectic_area_au: 1.6180, throughput_pbps: 1600.0, status: "OPERATIONAL" },
                { channel_id: "A-INFINITY-POLYGON-BETA", submanifold_pair: "M_K-HIGHER-PRODUCT", maslov_index: 0, symplectic_area_au: 2.7182, throughput_pbps: 1600.0, status: "OPERATIONAL" },
                { channel_id: "FLOER-COHOMOLOGY-GAMMA", submanifold_pair: "CF-CHAIN-COMPLEX", maslov_index: 1, symplectic_area_au: 3.1415, throughput_pbps: 1600.0, status: "OPERATIONAL" },
                { channel_id: "WRAPPED-FUKAYA-DELTA", submanifold_pair: "WRAPPED-HAMILTONIAN-FLOW", maslov_index: 0, symplectic_area_au: 4.6692, throughput_pbps: 1600.0, status: "OPERATIONAL" },
              ]).map((c) => (
                <div key={c.channel_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-emerald-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-emerald-400">{c.channel_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">{c.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Submanifold Pair:</span><span className="font-mono text-white">{c.submanifold_pair}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Maslov Index:</span><span className="font-mono text-emerald-300">{c.maslov_index}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Symplectic Area:</span><span className="font-mono text-cyan-300">{c.symplectic_area_au} a.u.</span></div>
                    <div className="flex justify-between text-slate-400"><span>Throughput:</span><span className="font-mono text-white">{c.throughput_pbps} Pbps</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 189: Khovanov Homology Categorified Knot Invariant Sentinel */}
      {activeTab === "khovanov_homology_knot_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-purple-950/40 via-slate-900/40 to-indigo-950/30 border border-purple-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                  Directive 189 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-purple-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-purple-400 animate-pulse" />
                  KHOVANOV_HOMOLOGY_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-purple-400" />
                Khovanov Homology Categorified Knot Invariant Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Categorification of Jones polynomial via bigraded chain complexes, rejecting braid tampering with -166.0 dB attenuation and 99.9999999999% Reidemeister move stability.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-khovanov-btn"
              onClick={() => handleClampKhovanov("KHOVANOV-CORE-ALPHA", 0.7854)}
              disabled={clampingKhovanov}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-purple-600 hover:bg-purple-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingKhovanov ? "Clamping..." : "Clamp Khovanov Braid Sector"}
            </button>
          </div>

          {khovanovReceipt && (
            <div data-testid="khovanov-homology-receipt" className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-purple-400" />
                <span className="text-xs font-mono text-purple-200">
                  Khovanov Knot Clamped: <strong className="text-white">{khovanovReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{khovanovReceipt.sector_id}</strong> | Crossing Angle: <strong className="text-purple-300">{khovanovReceipt.crossing_mutation_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{khovanovReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{khovanovReceipt.reidemeister_stability}</strong> | Status: <strong className="text-purple-300">{khovanovReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Braid Tampering Rejection</span>
              <p className="text-xl font-bold text-red-400 font-mono">{khovanovPosture?.braid_tampering_rejection_db ?? -166.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Reidemeister Stability</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{( (khovanovPosture?.reidemeister_stability ?? 0.999999999999) * 100 ).toFixed(8)}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Bigraded Homology Dimension</span>
              <p className="text-xl font-bold text-white font-mono">{khovanovPosture?.bigraded_homology_dimension ?? 128} dim</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active Categorified Sectors</span>
              <p className="text-xl font-bold text-white font-mono">{khovanovSectors.length > 0 ? khovanovSectors.length : (khovanovPosture?.active_khovanov_sectors ?? 4)} Sectors</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <Shield className="w-4 h-4 text-purple-400" />
              Khovanov Bigraded Knot Homology Sectors
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(khovanovSectors.length > 0 ? khovanovSectors : [
                { sector_id: "KHOVANOV-CORE-ALPHA", grading_coordinates: "(0, 1)", euler_characteristic_jones: 1.0, homology_dimension: 32, rejection_db: -166.0, status: "ARMED" },
                { sector_id: "FROBENIUS-ALGEBRA-BETA", grading_coordinates: "(1, 3)", euler_characteristic_jones: -1.0, homology_dimension: 32, rejection_db: -166.5, status: "ARMED" },
                { sector_id: "REIDEMEISTER-TRIAD-GAMMA", grading_coordinates: "(-1, -1)", euler_characteristic_jones: 2.0, homology_dimension: 32, rejection_db: -167.0, status: "ARMED" },
                { sector_id: "S-INVARIANT-DELTA", grading_coordinates: "(2, 5)", euler_characteristic_jones: 0.0, homology_dimension: 32, rejection_db: -166.2, status: "ARMED" },
              ]).map((s) => (
                <div key={s.sector_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-purple-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-purple-400">{s.sector_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-purple-500/10 text-purple-400 border border-purple-500/30">{s.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Grading (i, j):</span><span className="font-mono text-white">{s.grading_coordinates}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Jones Euler Char:</span><span className="font-mono text-purple-300">{s.euler_characteristic_jones}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Homology Dim:</span><span className="font-mono text-cyan-300">{s.homology_dimension}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Rejection:</span><span className="font-mono text-red-300">{s.rejection_db} dB</span></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 190: Donaldson-Thomas Sheaf & CoHA Arbitrage DAO */}
      {activeTab === "donaldson_thomas_sheaf_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/40 to-emerald-950/30 border border-teal-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 190 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  DONALDSON_THOMAS_COHA_ARBITRAGE_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-teal-400" />
                Donaldson-Thomas Invariant & Cohomological Hall Algebra Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Moduli spaces of stable sheaves on Calabi-Yau 3-folds and Bridgeland stability conditions, staking $1,600.0Q USD across 4 CoHA-derived yield vaults at 62.0% APY.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-dt-btn"
              onClick={() => handleStakeDt("DONALDSON-THOMAS-CORE-ALPHA", 50.0)}
              disabled={stakingDt}
              className="px-4 py-2.5 rounded-xl text-xs font-mono font-bold bg-teal-600 hover:bg-teal-500 text-white transition-all shadow-lg flex items-center gap-2 shrink-0 disabled:opacity-50"
            >
              <Zap className="w-4 h-4 text-white" />
              {stakingDt ? "Staking..." : "Stake Donaldson-Thomas Capital"}
            </button>
          </div>

          {dtReceipt && (
            <div data-testid="donaldson-thomas-receipt" className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 backdrop-blur-md">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-teal-400" />
                <span className="text-xs font-mono text-teal-200">
                  Donaldson-Thomas Capital Staked: <strong className="text-white">{dtReceipt.stake_id}</strong> | Vault: <strong className="text-white">{dtReceipt.vault_id}</strong> | Volume: <strong className="text-teal-300">${dtReceipt.staked_volume_quadrillion_usd}Q USD</strong> | Total Staked: <strong className="text-yellow-300">${dtReceipt.total_staked_dt_capital_quadrillion_usd}Q USD</strong> | APY: <strong className="text-teal-300">{dtReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-teal-300">{dtReceipt.status}</strong>
                </span>
              </div>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Total Staked DT Capital</span>
              <p className="text-xl font-bold text-white font-mono">${dtSummary?.total_staked_dt_capital_quadrillion_usd ?? 1600.0}Q USD</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Projected Annual Yield</span>
              <p className="text-xl font-bold text-teal-400 font-mono">{dtSummary?.projected_annualized_yield_percent ?? 62.0}% APY</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Wall-Crossing Convergence</span>
              <p className="text-xl font-bold text-cyan-400 font-mono">{dtSummary?.wall_crossing_convergence_percent ?? 99.99999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400">Active CoHA Vaults</span>
              <p className="text-xl font-bold text-white font-mono">{dtVaults.length > 0 ? dtVaults.length : (dtSummary?.active_dt_vaults ?? 4)} Vaults</p>
            </div>
          </div>

          <div className="space-y-3">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-teal-400" />
              Donaldson-Thomas CoHA & Bridgeland Yield Vaults
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {(dtVaults.length > 0 ? dtVaults : [
                { vault_id: "DONALDSON-THOMAS-CORE-ALPHA", invariant_type: "BEHREND-CONSTRUCTIBLE-NU", staked_capital_quadrillion_usd: 440.0, projected_yield_apy_percent: 62.5, wall_crossing_phase: "CHAMBER-A", status: "ACTIVE" },
                { vault_id: "COHOMOLOGICAL-HALL-ALGEBRA-POOL", invariant_type: "KONTSEVICH-SOIBELMAN-COHA", staked_capital_quadrillion_usd: 400.0, projected_yield_apy_percent: 61.8, wall_crossing_phase: "CHAMBER-B", status: "ACTIVE" },
                { vault_id: "BRIDGELAND-WALL-CROSSING-DEX", invariant_type: "JOYCE-SONG-STABILITY-CONDITION", staked_capital_quadrillion_usd: 420.0, projected_yield_apy_percent: 62.2, wall_crossing_phase: "STABILITY-WALL", status: "ACTIVE" },
                { vault_id: "PANDHARIPANDE-THOMAS-VAULT", invariant_type: "PT-STABLE-PAIRS", staked_capital_quadrillion_usd: 340.0, projected_yield_apy_percent: 61.5, wall_crossing_phase: "CHAMBER-C", status: "ACTIVE" },
              ]).map((v) => (
                <div key={v.vault_id} className="p-4 rounded-xl bg-slate-900/50 border border-slate-800 hover:border-teal-500/40 transition-all">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-semibold text-teal-400">{v.vault_id}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-teal-500/10 text-teal-400 border border-teal-500/30">{v.status}</span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400"><span>Invariant Type:</span><span className="font-mono text-white text-[11px]">{v.invariant_type}</span></div>
                    <div className="flex justify-between text-slate-400"><span>Staked Capital:</span><span className="font-mono text-yellow-300">${v.staked_capital_quadrillion_usd}Q USD</span></div>
                    <div className="flex justify-between text-slate-400"><span>Projected Yield:</span><span className="font-mono text-teal-300">{v.projected_yield_apy_percent}% APY</span></div>
                    <div className="flex justify-between text-slate-400"><span>Wall-Crossing:</span><span className="font-mono text-cyan-300">{v.wall_crossing_phase}</span></div>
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

content = content.replace(panel_closing, panels_188_189_190)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXIV!")
