import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces before export default function
INTERFACES = """// Directive 110: Orion Nebula Starburst Stellar Nursery Accretion Crucible
interface StellarCrucibleTelemetry {
  crucible_id: string;
  nebular_locus: string;
  accretion_rate_solar_masses_yr: number;
  core_confinement_field_tesla: number;
  total_protostellar_cores_ignited: number;
  nucleosynthesis_efficiency_pct: number;
  active_magnetic_pinches: number;
  last_ignition_timestamp: string;
}

interface ProtostellarCore {
  core_id: string;
  core_name: string;
  mass_solar_masses: number;
  core_temp_mega_kelvin: number;
  magnetic_pinch_tesla: number;
  status: string;
}

interface StellarIgnitionReceipt {
  ignition_id: string;
  core_id: string;
  deuterium_feed_rate_kg_sec: number;
  confinement_field_tesla: number;
  thermal_output_yottawatts: number;
  status: string;
  timestamp: string;
}

// Directive 111: False Vacuum Phase Transition & Bubble Nucleation Sentinel
interface VacuumSentinelPosture {
  sentinel_id: string;
  metastability_confidence_pct: number;
  higgs_quartic_coupling_lambda: number;
  sub_planckian_barrier_gev: number;
  active_bubble_detectors: number;
  nucleation_probability_per_hubble_volume: number;
  last_scan_timestamp: string;
}

interface VacuumBubbleDetector {
  detector_id: string;
  detector_name: string;
  sector: string;
  higgs_potential_delta_gev: number;
  bubble_radius_attometer: number;
  status: string;
}

interface BubbleQuenchReceipt {
  containment_id: string;
  detector_id: string;
  quench_field_intensity_gev: number;
  residual_instanton_action: number;
  status: string;
  timestamp: string;
}

// Directive 112: Kardashev Multi-Cluster Syndicated Debt & Cosmic Bond Clearinghouse
interface SyndicatedDebtExchangeSummary {
  exchange_id: string;
  total_syndicated_debt_quadrillion_usd: number;
  dark_energy_collateral_ratio: number;
  cosmological_maturity_years: number;
  average_coupon_rate_pct: number;
  active_debt_facilities: number;
  last_auction_timestamp: string;
}

interface SyndicatedDebtFacility {
  facility_id: string;
  facility_name: string;
  debt_issuance_quadrillion_usd: number;
  coupon_rate_pct: number;
  collateral_void_volume_mpc3: number;
  status: string;
}

interface SyndicatedDebtIssuanceReceipt {
  issuance_id: string;
  facility_id: string;
  syndicated_capital_quadrillion_usd: number;
  cleared_coupon_rate_pct: number;
  resulting_total_debt_quadrillion_usd: number;
  status: string;
  timestamp: string;
}

"""

anchor_interfaces = "interface TransGalacticRebalanceReceipt {"
pos_interfaces = content.find(anchor_interfaces)
if pos_interfaces == -1:
    raise ValueError("Could not find TransGalacticRebalanceReceipt anchor")
end_of_tr_receipt = content.find("}", pos_interfaces) + 1
content = content[:end_of_tr_receipt] + "\n\n" + INTERFACES + content[end_of_tr_receipt:]
print("Added Phase XXXVIII interfaces.")

# 2. Update activeTab union
OLD_UNION = """    | "kardashev_type3_galactic_megagrid"
    | "tachyonic_neutrino_perimeter_shield"
    | "trans_galactic_sovereign_wealth_fund"
  >("cti");"""

NEW_UNION = """    | "kardashev_type3_galactic_megagrid"
    | "tachyonic_neutrino_perimeter_shield"
    | "trans_galactic_sovereign_wealth_fund"
    | "stellar_nursery_plasma_crucible"
    | "gravitational_vacuum_decay_sentinel"
    | "intergalactic_syndicated_debt_exchange"
  >("cti");"""

if OLD_UNION in content:
    content = content.replace(OLD_UNION, NEW_UNION)
    print("Updated activeTab union.")
else:
    raise ValueError("Could not find activeTab union anchor")

# 3. Add States
OLD_STATES = """  // Tab 109: Trans-Galactic Sovereign Wealth Fund States
  const [wealthSummary, setWealthSummary] = useState<TransGalacticWealthSummary | null>(null);
  const [wealthTranches, setWealthTranches] = useState<TransGalacticTranche[]>([]);
  const [rebalancingTranche, setRebalancingTranche] = useState<boolean>(false);
  const [wealthReceipt, setWealthReceipt] = useState<TransGalacticRebalanceReceipt | null>(null);"""

NEW_STATES = """  // Tab 109: Trans-Galactic Sovereign Wealth Fund States
  const [wealthSummary, setWealthSummary] = useState<TransGalacticWealthSummary | null>(null);
  const [wealthTranches, setWealthTranches] = useState<TransGalacticTranche[]>([]);
  const [rebalancingTranche, setRebalancingTranche] = useState<boolean>(false);
  const [wealthReceipt, setWealthReceipt] = useState<TransGalacticRebalanceReceipt | null>(null);

  // Tab 110: Stellar Nursery Crucible States
  const [crucibleTelemetry, setCrucibleTelemetry] = useState<StellarCrucibleTelemetry | null>(null);
  const [protostellarCores, setProtostellarCores] = useState<ProtostellarCore[]>([]);
  const [ignitingStellarCore, setIgnitingStellarCore] = useState<boolean>(false);
  const [crucibleReceipt, setCrucibleReceipt] = useState<StellarIgnitionReceipt | null>(null);

  // Tab 111: Vacuum Decay Sentinel States
  const [vacuumPosture, setVacuumPosture] = useState<VacuumSentinelPosture | null>(null);
  const [bubbleDetectors, setBubbleDetectors] = useState<VacuumBubbleDetector[]>([]);
  const [quenchingBubble, setQuenchingBubble] = useState<boolean>(false);
  const [vacuumReceipt, setVacuumReceipt] = useState<BubbleQuenchReceipt | null>(null);

  // Tab 112: Syndicated Debt Exchange States
  const [debtExchangeSummary, setDebtExchangeSummary] = useState<SyndicatedDebtExchangeSummary | null>(null);
  const [debtFacilities, setDebtFacilities] = useState<SyndicatedDebtFacility[]>([]);
  const [issuingSyndicatedDebt, setIssuingSyndicatedDebt] = useState<boolean>(false);
  const [debtReceipt, setDebtReceipt] = useState<SyndicatedDebtIssuanceReceipt | null>(null);"""

if OLD_STATES in content:
    content = content.replace(OLD_STATES, NEW_STATES)
    print("Added Phase XXXVIII states.")
else:
    raise ValueError("Could not find states anchor")

# 4. Add Fetches in fetchCbdcLiquidity Promise.all
OLD_FETCHES = """        fetch("/api/finance/trans-galactic-wealth-fund/summary"),
        fetch("/api/finance/trans-galactic-wealth-fund/tranches"),
      ]);"""

NEW_FETCHES = """        fetch("/api/finance/trans-galactic-wealth-fund/summary"),
        fetch("/api/finance/trans-galactic-wealth-fund/tranches"),
        fetch("/api/infrastructure/stellar-crucible/telemetry"),
        fetch("/api/infrastructure/stellar-crucible/cores"),
        fetch("/api/security/vacuum-decay-sentinel/status"),
        fetch("/api/security/vacuum-decay-sentinel/detectors"),
        fetch("/api/finance/syndicated-debt-exchange/summary"),
        fetch("/api/finance/syndicated-debt-exchange/facilities"),
      ]);"""

if OLD_FETCHES in content:
    content = content.replace(OLD_FETCHES, NEW_FETCHES)
    print("Updated Promise.all fetches.")
else:
    raise ValueError("Could not find fetch anchor")

# Update destructuring
OLD_DESTRUCT = "        tgwSumRes, tgwTrnRes,"
NEW_DESTRUCT = """        tgwSumRes, tgwTrnRes,
        scTelRes, scCorRes,
        vdsStatRes, vdsDetRes,
        sdeSumRes, sdeFacRes,"""

if OLD_DESTRUCT in content:
    content = content.replace(OLD_DESTRUCT, NEW_DESTRUCT)
    print("Updated destructuring array.")
else:
    raise ValueError("Could not find destructuring anchor")

# Update data setters
OLD_ASSIGNMENTS = """      if (tgwTrnRes && tgwTrnRes.ok) {
        const data: TransGalacticTranche[] = await tgwTrnRes.json();
        setWealthTranches(data);
      }"""

NEW_ASSIGNMENTS = """      if (tgwTrnRes && tgwTrnRes.ok) {
        const data: TransGalacticTranche[] = await tgwTrnRes.json();
        setWealthTranches(data);
      }
      if (scTelRes && scTelRes.ok) {
        const data: StellarCrucibleTelemetry = await scTelRes.json();
        setCrucibleTelemetry(data);
      }
      if (scCorRes && scCorRes.ok) {
        const data: ProtostellarCore[] = await scCorRes.json();
        setProtostellarCores(data);
      }
      if (vdsStatRes && vdsStatRes.ok) {
        const data: VacuumSentinelPosture = await vdsStatRes.json();
        setVacuumPosture(data);
      }
      if (vdsDetRes && vdsDetRes.ok) {
        const data: VacuumBubbleDetector[] = await vdsDetRes.json();
        setBubbleDetectors(data);
      }
      if (sdeSumRes && sdeSumRes.ok) {
        const data: SyndicatedDebtExchangeSummary = await sdeSumRes.json();
        setDebtExchangeSummary(data);
      }
      if (sdeFacRes && sdeFacRes.ok) {
        const data: SyndicatedDebtFacility[] = await sdeFacRes.json();
        setDebtFacilities(data);
      }"""

if OLD_ASSIGNMENTS in content:
    content = content.replace(OLD_ASSIGNMENTS, NEW_ASSIGNMENTS)
    print("Updated data setters.")
else:
    raise ValueError("Could not find data setters anchor")

# 5. Add Action Handlers
ACTION_HANDLERS = """
  // Action: Trigger Stellar Crucible Protostellar Ignition
  const handleTriggerStellarIgnition = async (coreId: string = "CORE-OMC1-ALPHA", deuteriumKgSec: number = 450.0, fieldTesla: number = 8500.0) => {
    setIgnitingStellarCore(true);
    try {
      const res = await fetch("/api/infrastructure/stellar-crucible/ignite", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ core_id: coreId, deuterium_feed_rate_kg_sec: deuteriumKgSec, confinement_field_tesla: fieldTesla }),
      });
      if (res.ok) {
        const data: StellarIgnitionReceipt = await res.json();
        setCrucibleReceipt(data);
      }
    } catch (err) {
      console.error("Stellar core ignition failed", err);
    } finally {
      setIgnitingStellarCore(false);
    }
  };

  // Action: Quench False Vacuum Bubble Nucleation
  const handleQuenchBubbleNucleation = async (detectorId: string = "VDS-CORE-01", quenchGev: number = 45000.0) => {
    setQuenchingBubble(true);
    try {
      const res = await fetch("/api/security/vacuum-decay-sentinel/quench", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ detector_id: detectorId, quench_field_intensity_gev: quenchGev }),
      });
      if (res.ok) {
        const data: BubbleQuenchReceipt = await res.json();
        setVacuumReceipt(data);
      }
    } catch (err) {
      console.error("Vacuum bubble quenching failed", err);
    } finally {
      setQuenchingBubble(false);
    }
  };

  // Action: Issue Multi-Cluster Syndicated Debt
  const handleIssueSyndicatedDebt = async (facilityId: string = "CSDE-VIRGO-01", capitalQuadrillion: number = 2.5) => {
    setIssuingSyndicatedDebt(true);
    try {
      const res = await fetch("/api/finance/syndicated-debt-exchange/issue", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, syndicated_capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: SyndicatedDebtIssuanceReceipt = await res.json();
        setDebtReceipt(data);
      }
    } catch (err) {
      console.error("Syndicated debt issuance failed", err);
    } finally {
      setIssuingSyndicatedDebt(false);
    }
  };
"""

OLD_HANDLER_ANCHOR = """  // Action: Rebalance Trans-Galactic Sovereign Wealth Tranche
  const handleRebalanceWealthTranche = async (trancheId: string = "TGWF-CORE-01", capitalQuadrillion: number = 1.25) => {
    setRebalancingTranche(true);
    try {
      const res = await fetch("/api/finance/trans-galactic-wealth-fund/rebalance", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target_tranche_id: trancheId, rebalance_capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: TransGalacticRebalanceReceipt = await res.json();
        setWealthReceipt(data);
      }
    } catch (err) {
      console.error("Trans-galactic fund rebalance failed", err);
    } finally {
      setRebalancingTranche(false);
    }
  };"""

if OLD_HANDLER_ANCHOR in content:
    content = content.replace(OLD_HANDLER_ANCHOR, OLD_HANDLER_ANCHOR + ACTION_HANDLERS)
    print("Added Phase XXXVIII action handlers.")
else:
    raise ValueError("Could not find action handlers anchor")

# 6. Tab Navigation Buttons
OLD_TAB_BTN = """        <button
          type="button"
          data-testid="trans-galactic-wealth-tab"
          onClick={() => setActiveTab("trans_galactic_sovereign_wealth_fund")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "trans_galactic_sovereign_wealth_fund"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-emerald-400" />
          Trans-Galactic Sovereign Wealth Fund &amp; Multiverse Arbitrage
        </button>"""

NEW_TAB_BTNS = """        <button
          type="button"
          data-testid="trans-galactic-wealth-tab"
          onClick={() => setActiveTab("trans_galactic_sovereign_wealth_fund")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "trans_galactic_sovereign_wealth_fund"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-emerald-400" />
          Trans-Galactic Sovereign Wealth Fund &amp; Multiverse Arbitrage
        </button>

        <button
          type="button"
          data-testid="stellar-crucible-tab"
          onClick={() => setActiveTab("stellar_nursery_plasma_crucible")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "stellar_nursery_plasma_crucible"
              ? "border-orange-400 text-orange-300 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-orange-400" />
          Orion Nebula Starburst Stellar Nursery Accretion Crucible
        </button>

        <button
          type="button"
          data-testid="vacuum-sentinel-tab"
          onClick={() => setActiveTab("gravitational_vacuum_decay_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "gravitational_vacuum_decay_sentinel"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-rose-400" />
          False Vacuum Phase Transition &amp; Bubble Nucleation Sentinel
        </button>

        <button
          type="button"
          data-testid="syndicated-debt-tab"
          onClick={() => setActiveTab("intergalactic_syndicated_debt_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "intergalactic_syndicated_debt_exchange"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-teal-400" />
          Kardashev Multi-Cluster Syndicated Debt &amp; Cosmic Bond Exchange
        </button>"""

if OLD_TAB_BTN in content:
    content = content.replace(OLD_TAB_BTN, NEW_TAB_BTNS)
    print("Added Phase XXXVIII tab buttons.")
else:
    raise ValueError("Could not find tab buttons anchor")

# 7. Add JSX Panels at the end of Tab 109
TAB109_END = """                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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
      )}"""

NEW_PANELS = """

      {/* TAB 110: Orion Nebula Starburst Stellar Nursery Accretion Crucible */}
      {activeTab === "stellar_nursery_plasma_crucible" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-orange-950/40 via-slate-900/60 to-slate-950/80 border border-orange-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                  Directive 110 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-orange-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-orange-400 animate-pulse" />
                  NUCLEOSYNTHESIS_ACTIVE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-orange-400" />
                Orion Nebula Starburst Stellar Nursery Accretion Crucible
              </h2>
              <p className="text-xs text-slate-400">
                Magnetic containment and gravitational compression of OMC-1 nebular accretion disks for protostellar ignition.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="ignite-stellar-core-btn"
                onClick={() => handleTriggerStellarIgnition()}
                disabled={ignitingStellarCore}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-orange-600 to-amber-700 hover:from-orange-500 hover:to-amber-600 text-white shadow-lg shadow-orange-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {ignitingStellarCore ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Flame className="w-4 h-4" />
                )}
                {ignitingStellarCore ? "Compressing Accretion Disk..." : "Trigger Stellar Ignition"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {crucibleReceipt && (
            <div data-testid="stellar-crucible-receipt" className="p-4 rounded-xl bg-orange-500/10 border border-orange-500/30 flex items-center justify-between text-xs font-mono text-orange-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-orange-400" />
                <span>
                  Stellar Core Ignited: {crucibleReceipt.ignition_id} — {crucibleReceipt.core_id} ({crucibleReceipt.deuterium_feed_rate_kg_sec} kg/s D2, Thermal: {crucibleReceipt.thermal_output_yottawatts} YW @ {crucibleReceipt.confinement_field_tesla} T)
                </span>
              </div>
              <span className="text-slate-400">{crucibleReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Accretion Rate</span>
              <p className="text-lg font-bold text-orange-400 mt-1 font-mono">
                {crucibleTelemetry?.accretion_rate_solar_masses_yr ?? 0.045} M☉/yr
              </p>
              <span className="text-[10px] text-slate-500 font-mono">OMC-1 Protostellar Disk</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Confinement Field</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {(crucibleTelemetry?.core_confinement_field_tesla ?? 8450.0).toLocaleString()} T
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Magnetic Z-Pinch Grid</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Ignited Cores</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {crucibleTelemetry?.total_protostellar_cores_ignited ?? 16} Cores
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Active Protostellar Centers</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Nucleosynthesis Yield</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {crucibleTelemetry?.nucleosynthesis_efficiency_pct ?? 99.42}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Helium-Carbon Conversion</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Flame className="w-4 h-4 text-orange-400" />
              Orion Molecular Cloud Protostellar Cores &amp; Magnetic Accretion Nodes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Core ID</th>
                    <th className="pb-3 px-3">Protostar Name</th>
                    <th className="pb-3 px-3">Mass (M☉)</th>
                    <th className="pb-3 px-3">Core Temp (MK)</th>
                    <th className="pb-3 px-3">Pinch Field (T)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {protostellarCores.map((c) => (
                    <tr key={c.core_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.core_id}</td>
                      <td className="py-3 px-3 text-orange-300 font-sans text-[11px] font-bold">{c.core_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.mass_solar_masses.toFixed(1)} M☉</td>
                      <td className="py-3 px-3 text-amber-400 font-bold">{c.core_temp_mega_kelvin} MK</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{c.magnetic_pinch_tesla.toLocaleString()} T</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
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

      {/* TAB 111: False Vacuum Phase Transition & Bubble Nucleation Sentinel */}
      {activeTab === "gravitational_vacuum_decay_sentinel" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900/60 to-slate-950/80 border border-rose-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 111 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-rose-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-rose-400 animate-pulse" />
                  METASTABLE_SECURE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Shield className="w-5 h-5 text-rose-400" />
                False Vacuum Phase Transition &amp; Bubble Nucleation Sentinel
              </h2>
              <p className="text-xs text-slate-400">
                Sub-Planckian Higgs potential surveillance clamping true vacuum bubble nucleation and instanton tunneling.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="quench-bubble-btn"
                onClick={() => handleQuenchBubbleNucleation()}
                disabled={quenchingBubble}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-pink-700 hover:from-rose-500 hover:to-pink-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {quenchingBubble ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Shield className="w-4 h-4" />
                )}
                {quenchingBubble ? "Quenching Instanton..." : "Quench Bubble Nucleation"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {vacuumReceipt && (
            <div data-testid="vacuum-decay-receipt" className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-center justify-between text-xs font-mono text-rose-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-rose-400" />
                <span>
                  Vacuum Bubble Quenched: {vacuumReceipt.containment_id} — {vacuumReceipt.detector_id} ({vacuumReceipt.quench_field_intensity_gev} GeV, Action: {vacuumReceipt.residual_instanton_action} S_E)
                </span>
              </div>
              <span className="text-slate-400">{vacuumReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Metastability Confidence</span>
              <p className="text-lg font-bold text-rose-400 mt-1 font-mono">
                {vacuumPosture?.metastability_confidence_pct ?? 99.9999}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Electroweak Vacuum Stability</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Quartic Coupling λ</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                λ = {vacuumPosture?.higgs_quartic_coupling_lambda ?? 0.126}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Standard Model RG Flow</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Sub-Planckian Barrier</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {vacuumPosture?.sub_planckian_barrier_gev != null ? `${vacuumPosture.sub_planckian_barrier_gev.toExponential(1)} GeV` : "1.2e18 GeV"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Coleman-De Luccia Bound</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Nucleation Probability</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                10⁻²⁸⁰ / H₀³
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Suppressed Cosmic Risk</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Shield className="w-4 h-4 text-rose-400" />
              Sub-Planckian True Vacuum Instanton Detection Probes
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Detector ID</th>
                    <th className="pb-3 px-3">Probe Name</th>
                    <th className="pb-3 px-3">Vacuum Domain</th>
                    <th className="pb-3 px-3">Higgs Δ (GeV)</th>
                    <th className="pb-3 px-3">Bubble Radius (am)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {bubbleDetectors.map((d) => (
                    <tr key={d.detector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{d.detector_id}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{d.detector_name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{d.sector}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{d.higgs_potential_delta_gev} GeV</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{d.bubble_radius_attometer} am</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                          {d.status}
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

      {/* TAB 112: Kardashev Multi-Cluster Syndicated Debt & Cosmic Bond Clearinghouse */}
      {activeTab === "intergalactic_syndicated_debt_exchange" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900/60 to-slate-950/80 border border-teal-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 112 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-teal-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-teal-400 animate-pulse" />
                  SYNDICATION_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-teal-400" />
                Kardashev Multi-Cluster Syndicated Debt &amp; Cosmic Bond Clearinghouse
              </h2>
              <p className="text-xs text-slate-400">
                Cosmological debt exchange underwriting trillion-year debt instruments collateralized by cosmic void expansion volumes.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="issue-syndicated-debt-btn"
                onClick={() => handleIssueSyndicatedDebt()}
                disabled={issuingSyndicatedDebt}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-emerald-700 hover:from-teal-500 hover:to-emerald-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {issuingSyndicatedDebt ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Scale className="w-4 h-4" />
                )}
                {issuingSyndicatedDebt ? "Syndicating Auction..." : "Issue Syndicated Debt"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {debtReceipt && (
            <div data-testid="syndicated-debt-receipt" className="p-4 rounded-xl bg-teal-500/10 border border-teal-500/30 flex items-center justify-between text-xs font-mono text-teal-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-teal-400" />
                <span>
                  Debt Facility Syndicated: {debtReceipt.issuance_id} — {debtReceipt.facility_id} (+${debtReceipt.syndicated_capital_quadrillion_usd}Q USD @ {debtReceipt.cleared_coupon_rate_pct}% Coupon, Total Debt: ${debtReceipt.resulting_total_debt_quadrillion_usd}Q)
                </span>
              </div>
              <span className="text-slate-400">{debtReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Syndicated Debt</span>
              <p className="text-lg font-bold text-teal-400 mt-1 font-mono">
                ${debtExchangeSummary?.total_syndicated_debt_quadrillion_usd ?? 128.4}Q USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Active Cosmological Facilities</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Dark Energy Collateral</span>
              <p className="text-lg font-bold text-purple-400 mt-1 font-mono">
                {debtExchangeSummary?.dark_energy_collateral_ratio ?? 2.85}x
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Void Expansion Rights Peg</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Maturity Horizon</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                1.0 Trillion Yrs
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Deep Cosmological Horizon</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Average Coupon</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {debtExchangeSummary?.average_coupon_rate_pct ?? 8.75}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Multi-Cluster AAA Yield</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Scale className="w-4 h-4 text-teal-400" />
              Multi-Cluster Sovereign Syndicated Debt Facilities
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Facility ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Issuance (Q USD)</th>
                    <th className="pb-3 px-3">Coupon Rate</th>
                    <th className="pb-3 px-3">Collateral Void (Mpc³)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {debtFacilities.map((f) => (
                    <tr key={f.facility_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{f.facility_id}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{f.facility_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">${f.debt_issuance_quadrillion_usd.toFixed(1)}Q</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{f.coupon_rate_pct}%</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{(f.collateral_void_volume_mpc3 / 1e3).toFixed(0)}k Mpc³</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                          {f.status}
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

pos_tab109 = content.find(TAB109_END)
if pos_tab109 == -1:
    raise ValueError("Could not find TAB109_END anchor")

insert_pos = pos_tab109 + len(TAB109_END)
content = content[:insert_pos] + NEW_PANELS + content[insert_pos:]
print("Added Phase XXXVIII JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase XXXVIII!")
