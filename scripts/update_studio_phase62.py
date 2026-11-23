import os

studio_path = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(studio_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. ActiveTab type in useState
old_tab_state = """    | "moore_read_pfaffian_bus"
    | "tknn_chern_sentinel"
    | "osv_topological_string_dao"
  >("cti");"""

new_tab_state = """    | "moore_read_pfaffian_bus"
    | "tknn_chern_sentinel"
    | "osv_topological_string_dao"
    | "kitaev_honeycomb_bus"
    | "axion_wilczek_sentinel"
    | "vafa_witten_partition_dao"
  >("cti");"""

if old_tab_state not in content:
    print("Error: old_tab_state not found")
    exit(1)

content = content.replace(old_tab_state, new_tab_state)

# 2. Interfaces
old_interfaces_target = """export interface OsvReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_osv_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

new_interfaces = """export interface OsvReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_osv_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}

// Phase LXII: Kitaev Honeycomb Toric Spin-Liquid Bus (Tab 182)
export interface KitaevTelemetry {
  bus_id: string;
  bus_name: string;
  status: string;
  exchange_coupling_j: number;
  vortex_flux_gap_delta: number;
  optical_bus_throughput_pbps: number;
  itinerant_majorana_fidelity: number;
  z2_flux_pinning_stability: number;
  active_kitaev_channels: number;
  timestamp: string;
}

export interface KitaevChannel {
  channel_id: string;
  channel_name: string;
  exchange_ratio_jx_jy_jz: string;
  flux_bias_rad: number;
  channel_throughput_pbps: number;
  itinerant_coherence_ratio: number;
  status: string;
}

export interface KitaevReceipt {
  modulation_id: string;
  channel_id: string;
  flux_bias_rad: number;
  itinerant_majorana_fidelity: number;
  status: string;
  timestamp: string;
}

// Phase LXII: Wilczek Dynamical Axion Electrodynamics Sentinel (Tab 183)
export interface AxionPosture {
  sentinel_id: string;
  sentinel_name: string;
  status: string;
  theta_angle_rad: number;
  magnetoelectric_coefficient_alpha: number;
  sidechannel_leakage_rejection_db: number;
  active_axion_sectors: number;
  timestamp: string;
}

export interface AxionSector {
  sector_id: string;
  sector_name: string;
  theta_angle_rad: number;
  magnetoelectric_polarization: number;
  sidechannel_rejection_db: number;
  status: string;
}

export interface AxionReceipt {
  clamp_id: string;
  sector_id: string;
  theta_angle_rad: number;
  effective_rejection_db: number;
  boundary_invariance_stability: number;
  status: string;
  timestamp: string;
}

// Phase LXII: Vafa-Witten S-Duality Partition Function DAO (Tab 184)
export interface VafaWittenSummary {
  dao_id: string;
  dao_name: string;
  status: string;
  total_staked_vafa_witten_capital_quadrillion_usd: number;
  projected_annualized_yield_percent: number;
  instanton_sheaf_convergence_percent: number;
  active_vafa_witten_vaults: number;
  timestamp: string;
}

export interface VafaWittenVault {
  vault_id: string;
  vault_name: string;
  allocated_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  instanton_convergence: number;
  status: string;
}

export interface VafaWittenReceipt {
  stake_id: string;
  vault_id: string;
  staked_volume_quadrillion_usd: number;
  total_staked_vafa_witten_capital_quadrillion_usd: number;
  projected_yield_apy_percent: number;
  status: string;
  timestamp: string;
}"""

if old_interfaces_target not in content:
    print("Error: old_interfaces_target not found")
    exit(1)

content = content.replace(old_interfaces_target, new_interfaces)

# 3. States
old_states_target = """  // Phase LXI States: OSV Topological String DAO (Tab 181)
  const [osvSummary] = useState<OsvSummary | null>(null);
  const [osvVaults] = useState<OsvVault[]>([]);
  const [stakingOsvString, setStakingOsvString] = useState<boolean>(false);
  const [osvReceipt, setOsvReceipt] = useState<OsvReceipt | null>(null);"""

new_states = """  // Phase LXI States: OSV Topological String DAO (Tab 181)
  const [osvSummary] = useState<OsvSummary | null>(null);
  const [osvVaults] = useState<OsvVault[]>([]);
  const [stakingOsvString, setStakingOsvString] = useState<boolean>(false);
  const [osvReceipt, setOsvReceipt] = useState<OsvReceipt | null>(null);

  // Phase LXII States: Kitaev Honeycomb Toric Spin-Liquid Bus (Tab 182)
  const [kitaevTelemetry] = useState<KitaevTelemetry | null>(null);
  const [kitaevChannels] = useState<KitaevChannel[]>([]);
  const [modulatingKitaev, setModulatingKitaev] = useState<boolean>(false);
  const [kitaevReceipt, setKitaevReceipt] = useState<KitaevReceipt | null>(null);

  // Phase LXII States: Wilczek Dynamical Axion Sentinel (Tab 183)
  const [axionPosture] = useState<AxionPosture | null>(null);
  const [axionSectors] = useState<AxionSector[]>([]);
  const [clampingAxion, setClampingAxion] = useState<boolean>(false);
  const [axionReceipt, setAxionReceipt] = useState<AxionReceipt | null>(null);

  // Phase LXII States: Vafa-Witten S-Duality DAO (Tab 184)
  const [vafaWittenSummary] = useState<VafaWittenSummary | null>(null);
  const [vafaWittenVaults] = useState<VafaWittenVault[]>([]);
  const [stakingVafaWitten, setStakingVafaWitten] = useState<boolean>(false);
  const [vafaWittenReceipt, setVafaWittenReceipt] = useState<VafaWittenReceipt | null>(null);"""

if old_states_target not in content:
    print("Error: old_states_target not found")
    exit(1)

content = content.replace(old_states_target, new_states)

# 4. Action Handlers
old_handlers_target = """  // Action: Stake OSV Topological String Capital (Tab 181)
  const handleStakeOsvString = async (vaultId: string = "OSV-PARTITION-FUNCTION-CORE", volume: number = 50.0) => {
    setStakingOsvString(true);
    try {
      const res = await fetch("/api/finance/osv-topological-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: OsvReceipt = await res.json();
        setOsvReceipt(data);
      }
    } catch (err) {
      console.error("OSV Topological String capital stake failed", err);
    } finally {
      setStakingOsvString(false);
    }
  };"""

new_handlers = """  // Action: Stake OSV Topological String Capital (Tab 181)
  const handleStakeOsvString = async (vaultId: string = "OSV-PARTITION-FUNCTION-CORE", volume: number = 50.0) => {
    setStakingOsvString(true);
    try {
      const res = await fetch("/api/finance/osv-topological-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: OsvReceipt = await res.json();
        setOsvReceipt(data);
      }
    } catch (err) {
      console.error("OSV Topological String capital stake failed", err);
    } finally {
      setStakingOsvString(false);
    }
  };

  // Action: Modulate Kitaev Honeycomb Channel (Tab 182)
  const handleModulateKitaev = async (channelId: string = "KITAEV-DIRAC-CONE-ALPHA", bias: number = 0.5236) => {
    setModulatingKitaev(true);
    try {
      const res = await fetch("/api/infrastructure/kitaev-honeycomb-bus/modulate-kitaev", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ channel_id: channelId, flux_bias_rad: bias }),
      });
      if (res.ok) {
        const data: KitaevReceipt = await res.json();
        setKitaevReceipt(data);
      }
    } catch (err) {
      console.error("Kitaev Honeycomb modulation failed", err);
    } finally {
      setModulatingKitaev(false);
    }
  };

  // Action: Clamp Wilczek Axion Theta Angle (Tab 183)
  const handleClampAxion = async (sectorId: string = "WILCZEK-AXION-CORE-ALPHA", theta: number = 3.1416) => {
    setClampingAxion(true);
    try {
      const res = await fetch("/api/security/axion-wilczek-sentinel/clamp-axion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sector_id: sectorId, theta_angle_rad: theta }),
      });
      if (res.ok) {
        const data: AxionReceipt = await res.json();
        setAxionReceipt(data);
      }
    } catch (err) {
      console.error("Wilczek Axion clamping failed", err);
    } finally {
      setClampingAxion(false);
    }
  };

  // Action: Stake Vafa-Witten S-Duality Capital (Tab 184)
  const handleStakeVafaWitten = async (vaultId: string = "VAFA-WITTEN-CORE-ALPHA", volume: number = 50.0) => {
    setStakingVafaWitten(true);
    try {
      const res = await fetch("/api/finance/vafa-witten-dao/stake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, stake_volume_quadrillion_usd: volume }),
      });
      if (res.ok) {
        const data: VafaWittenReceipt = await res.json();
        setVafaWittenReceipt(data);
      }
    } catch (err) {
      console.error("Vafa-Witten S-Duality capital stake failed", err);
    } finally {
      setStakingVafaWitten(false);
    }
  };"""

if old_handlers_target not in content:
    print("Error: old_handlers_target not found")
    exit(1)

content = content.replace(old_handlers_target, new_handlers)

# 5. Tab Buttons
old_buttons_target = """        <button
          type="button"
          data-testid="osv-topological-tab"
          onClick={() => setActiveTab("osv_topological_string_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "osv_topological_string_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          OSV Topological DAO
        </button>"""

new_buttons = """        <button
          type="button"
          data-testid="osv-topological-tab"
          onClick={() => setActiveTab("osv_topological_string_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "osv_topological_string_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          OSV Topological DAO
        </button>

        <button
          type="button"
          data-testid="kitaev-honeycomb-tab"
          onClick={() => setActiveTab("kitaev_honeycomb_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kitaev_honeycomb_bus"
              ? "border-orange-400 text-orange-400 bg-orange-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-orange-400" />
          Kitaev Honeycomb Bus
        </button>

        <button
          type="button"
          data-testid="axion-wilczek-tab"
          onClick={() => setActiveTab("axion_wilczek_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "axion_wilczek_sentinel"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-indigo-400" />
          Wilczek Axion Sentinel
        </button>

        <button
          type="button"
          data-testid="vafa-witten-tab"
          onClick={() => setActiveTab("vafa_witten_partition_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "vafa_witten_partition_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Vafa-Witten DAO
        </button>"""

if old_buttons_target not in content:
    print("Error: old_buttons_target not found")
    exit(1)

content = content.replace(old_buttons_target, new_buttons)

# 6. Tab Panels (Tabs 182, 183, 184)
panel_closing = """          </div>
        </div>
      )}

    </div>
  );
}"""

panels_182_183_184 = """          </div>
        </div>
      )}

      {/* TAB 182: Kitaev Honeycomb Toric Spin-Liquid Optical Interconnect Bus */}
      {activeTab === "kitaev_honeycomb_bus" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-orange-950/40 via-slate-900/40 to-amber-950/30 border border-orange-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                  Directive 182 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-orange-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-orange-400 animate-pulse" />
                  KITAEV_HONEYCOMB_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-orange-400" />
                Kitaev Honeycomb Toric Spin-Liquid Optical Interconnect Bus
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Spin fractionalization into static Z2 gauge fluxes and itinerant Majorana fermions, routing 6,000.0 Pbps throughput with zero quasiparticle poisoning.
              </p>
            </div>
            <button
              type="button"
              data-testid="modulate-kitaev-btn"
              onClick={() => handleModulateKitaev()}
              disabled={modulatingKitaev}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-orange-500 to-amber-600 hover:from-orange-400 hover:to-amber-500 text-white shadow-lg shadow-orange-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <Zap className="w-4 h-4 text-white" />
              {modulatingKitaev ? "Modulating..." : "Modulate Kitaev Bus"}
            </button>
          </div>

          {/* Receipt Banner */}
          {kitaevReceipt && (
            <div data-testid="kitaev-honeycomb-receipt" className="p-4 rounded-xl bg-orange-950/40 border border-orange-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-orange-400" />
                <span className="text-xs font-mono text-orange-200">
                  Kitaev Honeycomb Modulated: <strong className="text-white">{kitaevReceipt.modulation_id}</strong> | Channel: <strong className="text-white">{kitaevReceipt.channel_id}</strong> | Flux Bias: <strong className="text-orange-300">{kitaevReceipt.flux_bias_rad} rad</strong> | Fidelity: <strong className="text-emerald-300">{kitaevReceipt.itinerant_majorana_fidelity}</strong> | Status: <strong className="text-orange-300">{kitaevReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-orange-400/80">{kitaevReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Bus ID</span>
              <p className="text-lg font-bold text-orange-400 mt-1 font-mono">{kitaevTelemetry?.bus_id || "KITAEV-HONEYCOMB-BUS-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Optical Throughput</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{kitaevTelemetry?.optical_bus_throughput_pbps || 6000.0} Pbps</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Vortex Flux Gap</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">{kitaevTelemetry?.vortex_flux_gap_delta || 0.26} J</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Majorana Fidelity</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Cpu className="w-4 h-4 text-orange-400" />
              Kitaev Honeycomb Spin-Liquid Waveguide Channels
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Channel ID</th>
                    <th className="py-2.5 px-3">Channel Name</th>
                    <th className="py-2.5 px-3">Coupling Ratio</th>
                    <th className="py-2.5 px-3">Flux Bias</th>
                    <th className="py-2.5 px-3">Throughput</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(kitaevChannels.length > 0 ? kitaevChannels : [
                    { channel_id: "KITAEV-DIRAC-CONE-ALPHA", channel_name: "Gapless Majorana Dirac Cone Waveguide", exchange_ratio_jx_jy_jz: "1:1:1", flux_bias_rad: 0.5236, channel_throughput_pbps: 1500.0, itinerant_coherence_ratio: 1.0, status: "DIRAC_CONE_PINNED" },
                    { channel_id: "Z2-VORTEX-FLUX-BETA", channel_name: "Static Z2 Plaquette Flux Sector", exchange_ratio_jx_jy_jz: "1:1:1", flux_bias_rad: 1.0472, channel_throughput_pbps: 1500.0, itinerant_coherence_ratio: 1.0, status: "Z2_FLUX_ISOLATED" },
                    { channel_id: "MAJORANA-ITINERANT-GAMMA", channel_name: "Itinerant Majorana Dispersive Channel", exchange_ratio_jx_jy_jz: "1:1:1", flux_bias_rad: 1.5708, channel_throughput_pbps: 1500.0, itinerant_coherence_ratio: 1.0, status: "MAJORANA_DISPERSION_OPTIMAL" },
                    { channel_id: "CHIRAL-GAPLESS-EDGE-DELTA", channel_name: "Broken Time-Reversal Chiral Edge Mode", exchange_ratio_jx_jy_jz: "1:1:1.5", flux_bias_rad: 2.0944, channel_throughput_pbps: 1500.0, itinerant_coherence_ratio: 1.0, status: "CHIRAL_EDGE_ACTIVE" },
                  ]).map((ch) => (
                    <tr key={ch.channel_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ch.channel_id}</td>
                      <td className="py-3 px-3 text-orange-300 font-sans text-[11px] font-bold">{ch.channel_name}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{ch.exchange_ratio_jx_jy_jz}</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{ch.flux_bias_rad} rad</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{ch.channel_throughput_pbps} Pbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/20">
                          {ch.status}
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

      {/* TAB 183: Wilczek Dynamical Axion Electrodynamics Sentinel */}
      {activeTab === "axion_wilczek_sentinel" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900/40 to-blue-950/30 border border-indigo-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  Directive 183 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-indigo-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-indigo-400 animate-pulse" />
                  AXION_WILCZEK_ARMED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-indigo-400" />
                Wilczek Dynamical Axion Electrodynamics Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                Topological magnetoelectric protection via Wilczek's axion electrodynamics, rejecting monopolar sidechannel leaks at -162.0 dB with 99.999999999% boundary invariance.
              </p>
            </div>
            <button
              type="button"
              data-testid="clamp-axion-btn"
              onClick={() => handleClampAxion()}
              disabled={clampingAxion}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-500 to-blue-600 hover:from-indigo-400 hover:to-blue-500 text-white shadow-lg shadow-indigo-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <ShieldAlert className="w-4 h-4 text-white" />
              {clampingAxion ? "Clamping..." : "Clamp Wilczek Axion Theta"}
            </button>
          </div>

          {/* Receipt Banner */}
          {axionReceipt && (
            <div data-testid="axion-wilczek-receipt" className="p-4 rounded-xl bg-indigo-950/40 border border-indigo-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400" />
                <span className="text-xs font-mono text-indigo-200">
                  Wilczek Axion Clamped: <strong className="text-white">{axionReceipt.clamp_id}</strong> | Sector: <strong className="text-white">{axionReceipt.sector_id}</strong> | Theta: <strong className="text-indigo-300">{axionReceipt.theta_angle_rad} rad</strong> | Rejection: <strong className="text-cyan-300">{axionReceipt.effective_rejection_db} dB</strong> | Stability: <strong className="text-yellow-300">{axionReceipt.boundary_invariance_stability}</strong> | Status: <strong className="text-indigo-300">{axionReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-indigo-400/80">{axionReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sentinel ID</span>
              <p className="text-lg font-bold text-indigo-400 mt-1 font-mono">{axionPosture?.sentinel_id || "AXION-WILCZEK-SENTINEL-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Theta Vacuum Angle</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">{axionPosture?.theta_angle_rad || 3.14159} rad</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Sidechannel Rejection</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">{axionPosture?.sidechannel_leakage_rejection_db || -162.0} dB</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Boundary Invariance</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">99.999999999%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-indigo-400" />
              Axion Electrodynamics Magnetoelectric Sectors
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Sector ID</th>
                    <th className="py-2.5 px-3">Sector Name</th>
                    <th className="py-2.5 px-3">Theta Angle</th>
                    <th className="py-2.5 px-3">Polarization</th>
                    <th className="py-2.5 px-3">Rejection</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(axionSectors.length > 0 ? axionSectors : [
                    { sector_id: "WILCZEK-AXION-CORE-ALPHA", sector_name: "Topological Theta Vacuum Boundary", theta_angle_rad: 3.1416, magnetoelectric_polarization: 1.0, sidechannel_rejection_db: -162.0, status: "THETA_VACUUM_SEALED" },
                    { sector_id: "MAGNETOELECTRIC-POLARIZATION-BETA", sector_name: "Axion-Induced Polarization Field", theta_angle_rad: 1.5708, magnetoelectric_polarization: 0.5, sidechannel_rejection_db: -162.5, status: "POLARIZATION_CLAMPED" },
                    { sector_id: "QUANTIZED-SURFACE-HALL-GAMMA", sector_name: "Half-Integer Surface Hall Shield", theta_angle_rad: 3.1416, magnetoelectric_polarization: 0.5, sidechannel_rejection_db: -163.0, status: "HALL_SURFACE_SHIELDED" },
                    { sector_id: "MONOPOLE-INDUCED-CHARGE-DELTA", sector_name: "Witten Effect Image Monopole Shield", theta_angle_rad: 2.3562, magnetoelectric_polarization: 0.75, sidechannel_rejection_db: -163.5, status: "IMAGE_MONOPOLE_DEFLECTED" },
                  ]).map((sec) => (
                    <tr key={sec.sector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{sec.sector_id}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{sec.sector_name}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{sec.theta_angle_rad} rad</td>
                      <td className="py-3 px-3 text-indigo-300 font-bold">{sec.magnetoelectric_polarization}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{sec.sidechannel_rejection_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
                          {sec.status}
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

      {/* TAB 184: Vafa-Witten S-Duality Topological Partition Function Arbitrage DAO */}
      {activeTab === "vafa_witten_partition_dao" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-5 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/40 to-pink-950/30 border border-rose-500/30 backdrop-blur-md">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 184 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  VAFA_WITTEN_DAO_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-rose-400" />
                Vafa-Witten S-Duality Topological Partition Function Arbitrage DAO
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl font-mono">
                N=4 super-Yang-Mills S-duality on 4-manifolds, exploiting exact SL(2, Z) modular invariance, staking $1,500.0Q capital with 99.9999% instanton sheaf convergence.
              </p>
            </div>
            <button
              type="button"
              data-testid="stake-vafa-witten-btn"
              onClick={() => handleStakeVafaWitten()}
              disabled={stakingVafaWitten}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-500 to-pink-600 hover:from-rose-400 hover:to-pink-500 text-white shadow-lg shadow-rose-500/20 disabled:opacity-50 transition active:scale-95"
            >
              <DollarSign className="w-4 h-4 text-white" />
              {stakingVafaWitten ? "Staking Capital..." : "Stake Vafa-Witten Capital"}
            </button>
          </div>

          {/* Receipt Banner */}
          {vafaWittenReceipt && (
            <div data-testid="vafa-witten-receipt" className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 flex items-center justify-between gap-4">
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400" />
                <span className="text-xs font-mono text-rose-200">
                  Vafa-Witten Capital Staked: <strong className="text-white">{vafaWittenReceipt.stake_id}</strong> | Vault: <strong className="text-white">{vafaWittenReceipt.vault_id}</strong> | Volume: <strong className="text-white">${vafaWittenReceipt.staked_volume_quadrillion_usd}Q</strong> | Total Capital: <strong className="text-rose-300">${vafaWittenReceipt.total_staked_vafa_witten_capital_quadrillion_usd}Q</strong> | Projected APY: <strong className="text-emerald-300">{vafaWittenReceipt.projected_yield_apy_percent}%</strong> | Status: <strong className="text-rose-300">{vafaWittenReceipt.status}</strong>
                </span>
              </div>
              <span className="text-[10px] font-mono text-rose-400/80">{vafaWittenReceipt.timestamp}</span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">DAO ID</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">{vafaWittenSummary?.dao_id || "VAFA-WITTEN-DAO-01"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Total Staked Capital</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">${vafaWittenSummary?.total_staked_vafa_witten_capital_quadrillion_usd || 1500.0}Q</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Instanton Convergence</span>
              <p className="text-lg font-bold text-pink-400 mt-1 font-mono">{vafaWittenSummary?.instanton_sheaf_convergence_percent || 99.9999}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 font-mono">Projected APY</span>
              <p className="text-lg font-bold text-yellow-300 mt-1 font-mono">{vafaWittenSummary?.projected_annualized_yield_percent || 58.0}%</p>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <DollarSign className="w-4 h-4 text-rose-400" />
              Vafa-Witten Modular S-Duality Yield Vaults
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="py-2.5 px-3">Vault ID</th>
                    <th className="py-2.5 px-3">Vault Name</th>
                    <th className="py-2.5 px-3">Allocated Capital</th>
                    <th className="py-2.5 px-3">Projected APY</th>
                    <th className="py-2.5 px-3">Convergence</th>
                    <th className="py-2.5 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {(vafaWittenVaults.length > 0 ? vafaWittenVaults : [
                    { vault_id: "VAFA-WITTEN-CORE-ALPHA", vault_name: "N=4 SYM Topological Twist Core", allocated_capital_quadrillion_usd: 480.0, projected_yield_apy_percent: 58.0, instanton_convergence: 0.999999, status: "STAKE_EXPANDED_VAFA_WITTEN" },
                    { vault_id: "MODULAR-S-DUALITY-POOL", vault_name: "SL(2, Z) Modular S-Duality Orbit Pool", allocated_capital_quadrillion_usd: 370.0, projected_yield_apy_percent: 59.5, instanton_convergence: 0.999998, status: "MODULAR_ORBIT_OPTIMAL" },
                    { vault_id: "EULER-CHARACTERISTIC-DEX", vault_name: "4-Manifold Euler Characteristic DEX", allocated_capital_quadrillion_usd: 340.0, projected_yield_apy_percent: 57.8, instanton_convergence: 0.999999, status: "EULER_NUMBER_SUMMED" },
                    { vault_id: "INSTANTON-SHEAF-VAULT", vault_name: "Torsion-Free Instanton Sheaf Yield Vault", allocated_capital_quadrillion_usd: 310.0, projected_yield_apy_percent: 56.7, instanton_convergence: 0.999997, status: "SHEAF_MODULI_STABLE" },
                  ]).map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${v.allocated_capital_quadrillion_usd}Q</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.projected_yield_apy_percent}%</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.instanton_convergence}</td>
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
""" + panel_closing

if panel_closing not in content:
    print("Error: panel_closing not found")
    exit(1)

content = content.replace(panel_closing, panels_182_183_184)

with open(studio_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase LXII!")
