import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Interfaces
INTERFACE_ANCHOR = """interface KardashevTradeReceipt {
  success: boolean;
  trade_id: string;
  contract_id: string;
  symbol: string;
  contract_name: string;
  contracts_cleared: number;
  cleared_pwh: number;
  settlement_usd: number;
  margin_locked_usd: number;
  counterparty: string;
  timestamp: string;
  status: string;
}"""

NEW_INTERFACES = """interface KardashevTradeReceipt {
  success: boolean;
  trade_id: string;
  contract_id: string;
  symbol: string;
  contract_name: string;
  contracts_cleared: number;
  cleared_pwh: number;
  settlement_usd: number;
  margin_locked_usd: number;
  counterparty: string;
  timestamp: string;
  status: string;
}

// Directive 100: Centennial Sovereign Kardashev Planetary Panopticon Core & Unified Singularity Governance Mesh
interface CentennialStatus {
  core_id: string;
  status: string;
  governance_framework: string;
  active_subsystems_federated: number;
  cross_pillar_sync_fidelity_pct: number;
  planetary_entropy_reduction_rate_bps: number;
  autonomous_self_healing_latency_us: number;
  systemic_singularity_liquidity_usd: number;
  sol_flux_harnessing_capacity_pwh: number;
  last_singularity_harmonization_timestamp: string;
}

interface CentennialSubsystem {
  cluster_id: string;
  name: string;
  domain: string;
  telemetry_nodes: number;
  health_pct: number;
  sync_latency_ns: number;
  status: string;
}

interface CentennialHarmonizationReceipt {
  success: boolean;
  harmonization_id: string;
  cluster_id: string;
  cluster_name: string;
  directives_converged: number;
  clusters_harmonized: number;
  cross_pillar_fidelity_pct: number;
  latency_microseconds: number;
  entropy_reduction_ratio: number;
  timestamp: string;
  status: string;
}"""

assert INTERFACE_ANCHOR in content, "INTERFACE_ANCHOR not found"
content = content.replace(INTERFACE_ANCHOR, NEW_INTERFACES, 1)
print("Added Phase XXXIV interfaces.")

# 2. activeTab union
TAB_ANCHOR = '| "kardashev_energy_futures_exchange"'
NEW_TABS = '| "kardashev_energy_futures_exchange"\n    | "centennial_kardashev_panopticon_core"'

assert TAB_ANCHOR in content, "TAB_ANCHOR not found"
content = content.replace(TAB_ANCHOR, NEW_TABS, 1)
print("Extended activeTab union.")

# 3. States
STATE_ANCHOR = "  const [kexReceipt, setKexReceipt] = useState<KardashevTradeReceipt | null>(null);"
NEW_STATES = """  const [kexReceipt, setKexReceipt] = useState<KardashevTradeReceipt | null>(null);

  // Tab 100: Centennial Kardashev Panopticon Core States
  const [centennialStatus, setCentennialStatus] = useState<CentennialStatus | null>(null);
  const [centennialSubsystems, setCentennialSubsystems] = useState<CentennialSubsystem[]>([]);
  const [harmonizingSingularity, setHarmonizingSingularity] = useState<boolean>(false);
  const [centennialReceipt, setCentennialReceipt] = useState<CentennialHarmonizationReceipt | null>(null);"""

assert STATE_ANCHOR in content, "STATE_ANCHOR not found"
content = content.replace(STATE_ANCHOR, NEW_STATES, 1)
print("Added Phase XXXIV states.")

# 4. Fetch in fetchPanopticon
FETCH_PROMISE_ANCHOR = """        kexSumRes, kexCntRes,
      ] = await Promise.all(["""

NEW_FETCH_PROMISE = """        kexSumRes, kexCntRes,
        centStatRes, centSubsRes,
      ] = await Promise.all(["""

FETCH_URL_ANCHOR = """        fetch("/api/finance/kardashev-futures-exchange/summary"),
        fetch("/api/finance/kardashev-futures-exchange/contracts"),
      ]);"""

NEW_FETCH_URLS = """        fetch("/api/finance/kardashev-futures-exchange/summary"),
        fetch("/api/finance/kardashev-futures-exchange/contracts"),
        fetch("/api/governance/centennial-panopticon/status"),
        fetch("/api/governance/centennial-panopticon/subsystems"),
      ]);"""

FETCH_SETTER_ANCHOR = """      if (kexCntRes && kexCntRes.ok) {
        const data: KardashevContract[] = await kexCntRes.json();
        setKexContracts(data);
      }"""

NEW_FETCH_SETTERS = """      if (kexCntRes && kexCntRes.ok) {
        const data: KardashevContract[] = await kexCntRes.json();
        setKexContracts(data);
      }
      if (centStatRes && centStatRes.ok) {
        const data: CentennialStatus = await centStatRes.json();
        setCentennialStatus(data);
      }
      if (centSubsRes && centSubsRes.ok) {
        const data: CentennialSubsystem[] = await centSubsRes.json();
        setCentennialSubsystems(data);
      }"""

assert FETCH_PROMISE_ANCHOR in content, "FETCH_PROMISE_ANCHOR not found"
assert FETCH_URL_ANCHOR in content, "FETCH_URL_ANCHOR not found"
assert FETCH_SETTER_ANCHOR in content, "FETCH_SETTER_ANCHOR not found"

content = content.replace(FETCH_PROMISE_ANCHOR, NEW_FETCH_PROMISE, 1)
content = content.replace(FETCH_URL_ANCHOR, NEW_FETCH_URLS, 1)
content = content.replace(FETCH_SETTER_ANCHOR, NEW_FETCH_SETTERS, 1)
print("Added Phase XXXIV fetch logic.")

# 5. Handlers
HANDLER_ANCHOR = """  // Action: Clear Kardashev Energy Derivative Forward Trade under Basel V Accord
  const handleClearKardashevTrade = async (contractId: string = "kex-contract-dyson-01", count: number = 1500) => {
    setClearingKexTrade(true);
    try {
      const res = await fetch("/api/finance/kardashev-futures-exchange/clear-trade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contract_id: contractId, contracts_count: count }),
      });
      if (res.ok) {
        const data: KardashevTradeReceipt = await res.json();
        setKexReceipt(data);
      }
    } catch (err) {
      console.error("Kardashev trade clearing failed", err);
    } finally {
      setClearingKexTrade(false);
    }
  };"""

NEW_HANDLERS = """  // Action: Clear Kardashev Energy Derivative Forward Trade under Basel V Accord
  const handleClearKardashevTrade = async (contractId: string = "kex-contract-dyson-01", count: number = 1500) => {
    setClearingKexTrade(true);
    try {
      const res = await fetch("/api/finance/kardashev-futures-exchange/clear-trade", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contract_id: contractId, contracts_count: count }),
      });
      if (res.ok) {
        const data: KardashevTradeReceipt = await res.json();
        setKexReceipt(data);
      }
    } catch (err) {
      console.error("Kardashev trade clearing failed", err);
    } finally {
      setClearingKexTrade(false);
    }
  };

  // Action: Harmonize Centennial Planetary Singularity Convergence across Directives 01-100
  const handleHarmonizeSingularity = async (clusterId: string = "cluster-ceo-01", entropyThreshold: number = 0.0001) => {
    setHarmonizingSingularity(true);
    try {
      const res = await fetch("/api/governance/centennial-panopticon/harmonize-singularity", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cluster_id: clusterId, entropy_threshold: entropyThreshold }),
      });
      if (res.ok) {
        const data: CentennialHarmonizationReceipt = await res.json();
        setCentennialReceipt(data);
      }
    } catch (err) {
      console.error("Centennial singularity harmonization failed", err);
    } finally {
      setHarmonizingSingularity(false);
    }
  };"""

assert HANDLER_ANCHOR in content, "HANDLER_ANCHOR not found"
content = content.replace(HANDLER_ANCHOR, NEW_HANDLERS, 1)
print("Added Phase XXXIV handlers.")

# 6. Navigation Buttons
NAV_ANCHOR = """        <button
          type="button"
          data-testid="kardashev-futures-exchange-tab"
          onClick={() => setActiveTab("kardashev_energy_futures_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kardashev_energy_futures_exchange"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-amber-400" />
          Kardashev Energy Forward Futures &amp; Basel V Inter-Stellar Exchange (K-EX)
        </button>"""

NEW_NAV = """        <button
          type="button"
          data-testid="kardashev-futures-exchange-tab"
          onClick={() => setActiveTab("kardashev_energy_futures_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kardashev_energy_futures_exchange"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-amber-400" />
          Kardashev Energy Forward Futures &amp; Basel V Inter-Stellar Exchange (K-EX)
        </button>

        <button
          type="button"
          data-testid="centennial-panopticon-tab"
          onClick={() => setActiveTab("centennial_kardashev_panopticon_core")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "centennial_kardashev_panopticon_core"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/10 shadow-lg shadow-yellow-500/10"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-yellow-400" />
          Centennial Sovereign Kardashev Planetary Panopticon Core
        </button>"""

assert NAV_ANCHOR in content, "NAV_ANCHOR not found"
content = content.replace(NAV_ANCHOR, NEW_NAV, 1)
print("Added Phase XXXIV navigation button.")

# 7. JSX Panels
PANEL_ANCHOR = "    </div>\n  );\n}"
pos = content.rfind(PANEL_ANCHOR)
assert pos != -1, "PANEL_ANCHOR not found"

JSX_PANELS = """      {/* TAB 100: Centennial Sovereign Kardashev Planetary Panopticon Core & Unified Singularity Governance Mesh */}
      {activeTab === "centennial_kardashev_panopticon_core" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-yellow-950/50 via-amber-900/40 to-slate-950/90 border border-yellow-500/40 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-3 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-yellow-500/20 text-yellow-300 border border-yellow-500/40 shadow-sm">
                  Centennial Directive 100 • Grand Singularity Core
                </span>
                <span className="flex items-center gap-1 text-[11px] text-yellow-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-yellow-400 animate-ping" />
                  {centennialStatus?.status ?? "CENTENNIAL_SINGULARITY_CORE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Award className="w-5 h-5 text-yellow-400" />
                Centennial Sovereign Kardashev Planetary Panopticon Core
              </h2>
              <p className="text-xs text-slate-300 max-w-2xl">
                The grand convergence synthesizing all 100 directives into a unified, self-healing sovereign planetary singularity control plane across CISO Security, CTO Infrastructure, and CFO Finance domains.
              </p>
            </div>

            <button
              type="button"
              data-testid="harmonize-singularity-btn"
              onClick={() => handleHarmonizeSingularity()}
              disabled={harmonizingSingularity}
              className="flex items-center gap-2 px-6 py-3 rounded-xl font-bold text-xs bg-gradient-to-r from-yellow-500 via-amber-500 to-orange-600 hover:from-yellow-400 hover:to-orange-500 text-slate-950 font-black shadow-xl shadow-yellow-500/30 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-4 h-4 ${harmonizingSingularity ? "animate-spin" : ""}`} />
              {harmonizingSingularity ? "Harmonizing 100 Directives..." : "Harmonize Singularity Core"}
            </button>
          </div>

          {/* Receipt Banner */}
          {centennialReceipt && (
            <div
              data-testid="centennial-harmonize-receipt"
              className="p-5 rounded-xl bg-yellow-950/40 border border-yellow-500/50 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300 shadow-xl"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-6 h-6 text-yellow-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-bold text-white flex items-center gap-2">
                    Centennial Singularity Harmonization Receipt: {centennialReceipt.harmonization_id}
                    <span className="text-[10px] px-2 py-0.5 rounded bg-yellow-400/20 text-yellow-300 border border-yellow-400/30">
                      100 / 100 DIRECTIVES CONVERGED
                    </span>
                  </h4>
                  <p className="text-xs text-slate-200 mt-1">
                    Master Cluster: <span className="font-mono text-yellow-300 font-bold">{centennialReceipt.cluster_name}</span> | Directives: <span className="font-mono text-cyan-300 font-bold">{centennialReceipt.directives_converged}</span> | Sync Latency: <span className="font-mono text-emerald-400 font-bold">{centennialReceipt.latency_microseconds} μs</span> | Fidelity: <span className="font-mono text-yellow-400 font-bold">{centennialReceipt.cross_pillar_fidelity_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Planetary entropy reduction ratio verified at {(centennialReceipt.entropy_reduction_ratio * 100).toFixed(3)}%; full autonomous self-healing synchronization sealed across all 4 executive pillars.
                  </p>
                </div>
              </div>
              <span className="px-3 py-1 rounded text-[10px] font-mono font-bold bg-yellow-500/20 text-yellow-300 border border-yellow-500/40 whitespace-nowrap">
                {centennialReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-yellow-500/30 shadow-lg">
              <span className="text-xs text-yellow-400 uppercase font-mono font-bold">Federated Directives</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {centennialStatus?.active_subsystems_federated ?? 100} / 100 Directives
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Centennial Platform Completion</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Cross-Pillar Sync Fidelity</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                {centennialStatus?.cross_pillar_sync_fidelity_pct ?? 99.9999}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Zero-Entropy Quantum Convergence</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Self-Healing Latency</span>
              <p className="text-xl font-bold text-cyan-400 mt-1 font-mono">
                {centennialStatus?.autonomous_self_healing_latency_us ?? 12.4} μs
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Ultra-Low Microsecond Recalibration</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Total Singularity Liquidity</span>
              <p className="text-xl font-bold text-amber-400 mt-1 font-mono">
                ${((centennialStatus?.systemic_singularity_liquidity_usd ?? 128500000000.0) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Underwritten Multi-Planetary Capital</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-yellow-500/20 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Award className="w-4 h-4 text-yellow-400" />
              Centennial Federated Subsystem Clusters (Directives 01–100)
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Cluster ID</th>
                    <th className="pb-3 px-3">Federated Cluster Name</th>
                    <th className="pb-3 px-3">Domain Coverage</th>
                    <th className="pb-3 px-3">Telemetry Nodes</th>
                    <th className="pb-3 px-3">Health</th>
                    <th className="pb-3 px-3">Sync Latency</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {centennialSubsystems.map((sub) => (
                    <tr key={sub.cluster_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{sub.cluster_id}</td>
                      <td className="py-3 px-3 text-yellow-300 font-sans text-[11px] font-bold">{sub.name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{sub.domain}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{sub.telemetry_nodes} Nodes</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{sub.health_pct}%</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{sub.sync_latency_ns} ns</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2.5 py-0.5 rounded text-[10px] font-semibold bg-yellow-500/10 text-yellow-300 border border-yellow-500/30">
                          {sub.status}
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

content = content[:pos] + JSX_PANELS + content[pos:]
print("Added Phase XXXIV JSX panel.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated GlobalScaleSyndicateStudio.tsx for Phase XXXIV successfully!")
