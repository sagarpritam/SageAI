import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Interfaces before export default function
INTERFACES = """// Directive 113: Cosmic String Relativistic Gravitational Lensing & Spacetime Shear Sensor Network
interface CosmicStringLensTelemetry {
  lens_grid_id: string;
  string_tension_gmu: number;
  deficit_angle_arcsec: number;
  angular_magnification_factor: number;
  total_interferometer_baselines: number;
  shear_detection_sensitivity_pct: number;
  active_lensing_nodes: number;
  last_calibration_timestamp: string;
}

interface CosmicStringLensingNode {
  node_id: string;
  node_name: string;
  conical_deficit_arcsec: number;
  magnification_power: number;
  angular_resolution_microarcsec: number;
  status: string;
}

interface CosmicStringShearReceipt {
  event_id: string;
  node_id: string;
  target_quasar: string;
  deflection_arcsec: number;
  magnification_achieved: number;
  status: string;
  timestamp: string;
}

// Directive 114: Chronology Protection Conjecture Relativistic CTC Chrono-Firewall
interface CTCFirewallPosture {
  firewall_id: string;
  chronology_protection_index_pct: number;
  stress_energy_divergence_gev4: number;
  active_cauchy_horizons_monitored: number;
  sub_planckian_damping_arrays: number;
  causality_violation_quench_rate_pct: number;
  last_interception_timestamp: string;
}

interface CTCHorizonNode {
  horizon_id: string;
  horizon_name: string;
  sector: string;
  metric_strain_h: number;
  quantum_backreaction_gev: number;
  status: string;
}

interface CTCCauchyCollapseReceipt {
  event_id: string;
  horizon_id: string;
  violation_vector: string;
  backreaction_joules: number;
  instability_damping_pct: number;
  status: string;
  timestamp: string;
}

// Directive 115: Galactic Dark Matter Halo Gravitational Potential Securitization DAO
interface DarkMatterHaloDAOSummary {
  dao_id: string;
  total_underwritten_halo_mass_m_sun: number;
  virial_velocity_dispersion_km_s: number;
  total_securitized_capital_quadrillion_usd: number;
  gravitational_repo_yield_apy: number;
  active_halo_tranches: number;
  last_issuance_timestamp: string;
}

interface DarkMatterHaloTranche {
  tranche_id: string;
  tranche_name: string;
  securitized_quadrillion_usd: number;
  density_profile_rho0_msun_kpc3: number;
  yield_apy: number;
  jurisdiction: string;
  status: string;
}

interface DarkMatterHaloAuctionReceipt {
  auction_id: string;
  tranche_id: string;
  allocated_capital_quadrillion_usd: number;
  cleared_yield_apy: number;
  resulting_securitized_total_quadrillion_usd: number;
  status: string;
  timestamp: string;
}

"""

anchor_interfaces = "interface SyndicatedDebtIssuanceReceipt {"
pos_interfaces = content.find(anchor_interfaces)
if pos_interfaces == -1:
    raise ValueError("Could not find SyndicatedDebtIssuanceReceipt anchor")
end_of_sde_receipt = content.find("}", pos_interfaces) + 1
content = content[:end_of_sde_receipt] + "\n\n" + INTERFACES + content[end_of_sde_receipt:]
print("Added Phase XXXIX interfaces.")

# 2. Update activeTab union
OLD_UNION = """    | "stellar_nursery_plasma_crucible"
    | "gravitational_vacuum_decay_sentinel"
    | "intergalactic_syndicated_debt_exchange"
  >("cti");"""

NEW_UNION = """    | "stellar_nursery_plasma_crucible"
    | "gravitational_vacuum_decay_sentinel"
    | "intergalactic_syndicated_debt_exchange"
    | "cosmic_string_gravitational_lens_grid"
    | "closed_timelike_curve_firewall"
    | "dark_matter_halo_securitization_dao"
  >("cti");"""

if OLD_UNION in content:
    content = content.replace(OLD_UNION, NEW_UNION)
    print("Updated activeTab union.")
else:
    raise ValueError("Could not find activeTab union anchor")

# 3. Add States
OLD_STATES = """  // Tab 112: Syndicated Debt Exchange States
  const [debtExchangeSummary, setDebtExchangeSummary] = useState<SyndicatedDebtExchangeSummary | null>(null);
  const [debtFacilities, setDebtFacilities] = useState<SyndicatedDebtFacility[]>([]);
  const [issuingSyndicatedDebt, setIssuingSyndicatedDebt] = useState<boolean>(false);
  const [debtReceipt, setDebtReceipt] = useState<SyndicatedDebtIssuanceReceipt | null>(null);"""

NEW_STATES = """  // Tab 112: Syndicated Debt Exchange States
  const [debtExchangeSummary, setDebtExchangeSummary] = useState<SyndicatedDebtExchangeSummary | null>(null);
  const [debtFacilities, setDebtFacilities] = useState<SyndicatedDebtFacility[]>([]);
  const [issuingSyndicatedDebt, setIssuingSyndicatedDebt] = useState<boolean>(false);
  const [debtReceipt, setDebtReceipt] = useState<SyndicatedDebtIssuanceReceipt | null>(null);

  // Tab 113: Cosmic String Lens States
  const [lensTelemetry, setLensTelemetry] = useState<CosmicStringLensTelemetry | null>(null);
  const [lensingNodes, setLensingNodes] = useState<CosmicStringLensingNode[]>([]);
  const [mappingShear, setMappingShear] = useState<boolean>(false);
  const [shearReceipt, setShearReceipt] = useState<CosmicStringShearReceipt | null>(null);

  // Tab 114: CTC Firewall States
  const [ctcPosture, setCtcPosture] = useState<CTCFirewallPosture | null>(null);
  const [ctcHorizons, setCtcHorizons] = useState<CTCHorizonNode[]>([]);
  const [collapsingCauchy, setCollapsingCauchy] = useState<boolean>(false);
  const [ctcReceipt, setCtcReceipt] = useState<CTCCauchyCollapseReceipt | null>(null);

  // Tab 115: Dark Matter Halo DAO States
  const [dmhSummary, setDmhSummary] = useState<DarkMatterHaloDAOSummary | null>(null);
  const [dmhTranches, setDmhTranches] = useState<DarkMatterHaloTranche[]>([]);
  const [auctioningDmhNotes, setAuctioningDmhNotes] = useState<boolean>(false);
  const [dmhReceipt, setDmhReceipt] = useState<DarkMatterHaloAuctionReceipt | null>(null);"""

if OLD_STATES in content:
    content = content.replace(OLD_STATES, NEW_STATES)
    print("Added Phase XXXIX states.")
else:
    raise ValueError("Could not find states anchor")

# 4. Add Fetches in fetchCbdcLiquidity Promise.all
OLD_FETCHES = """        fetch("/api/finance/syndicated-debt-exchange/summary"),
        fetch("/api/finance/syndicated-debt-exchange/facilities"),
      ]);"""

NEW_FETCHES = """        fetch("/api/finance/syndicated-debt-exchange/summary"),
        fetch("/api/finance/syndicated-debt-exchange/facilities"),
        fetch("/api/infrastructure/cosmic-string-lens/telemetry"),
        fetch("/api/infrastructure/cosmic-string-lens/nodes"),
        fetch("/api/security/ctc-firewall/status"),
        fetch("/api/security/ctc-firewall/horizons"),
        fetch("/api/finance/dark-matter-halo-dao/summary"),
        fetch("/api/finance/dark-matter-halo-dao/tranches"),
      ]);"""

if OLD_FETCHES in content:
    content = content.replace(OLD_FETCHES, NEW_FETCHES)
    print("Updated Promise.all fetches.")
else:
    raise ValueError("Could not find fetch anchor")

# Update destructuring
OLD_DESTRUCT = "        sdeSumRes, sdeFacRes,"
NEW_DESTRUCT = """        sdeSumRes, sdeFacRes,
        cslTelRes, cslNodRes,
        ctcStatRes, ctcHorRes,
        dmhSumRes, dmhTrnRes,"""

if OLD_DESTRUCT in content:
    content = content.replace(OLD_DESTRUCT, NEW_DESTRUCT)
    print("Updated destructuring array.")
else:
    raise ValueError("Could not find destructuring anchor")

# Update data setters
OLD_ASSIGNMENTS = """      if (sdeFacRes && sdeFacRes.ok) {
        const data: SyndicatedDebtFacility[] = await sdeFacRes.json();
        setDebtFacilities(data);
      }"""

NEW_ASSIGNMENTS = """      if (sdeFacRes && sdeFacRes.ok) {
        const data: SyndicatedDebtFacility[] = await sdeFacRes.json();
        setDebtFacilities(data);
      }
      if (cslTelRes && cslTelRes.ok) {
        const data: CosmicStringLensTelemetry = await cslTelRes.json();
        setLensTelemetry(data);
      }
      if (cslNodRes && cslNodRes.ok) {
        const data: CosmicStringLensingNode[] = await cslNodRes.json();
        setLensingNodes(data);
      }
      if (ctcStatRes && ctcStatRes.ok) {
        const data: CTCFirewallPosture = await ctcStatRes.json();
        setCtcPosture(data);
      }
      if (ctcHorRes && ctcHorRes.ok) {
        const data: CTCHorizonNode[] = await ctcHorRes.json();
        setCtcHorizons(data);
      }
      if (dmhSumRes && dmhSumRes.ok) {
        const data: DarkMatterHaloDAOSummary = await dmhSumRes.json();
        setDmhSummary(data);
      }
      if (dmhTrnRes && dmhTrnRes.ok) {
        const data: DarkMatterHaloTranche[] = await dmhTrnRes.json();
        setDmhTranches(data);
      }"""

if OLD_ASSIGNMENTS in content:
    content = content.replace(OLD_ASSIGNMENTS, NEW_ASSIGNMENTS)
    print("Updated data setters.")
else:
    raise ValueError("Could not find data setters anchor")

# 5. Add Action Handlers
ACTION_HANDLERS = """
  // Action: Map Cosmic String Spacetime Shear
  const handleMapSpacetimeShear = async (nodeId: string = "CSLG-NODE-ALPHA", targetQuasar: string = "3C 273 Relativistic Jet Ingress", deflectionArcsec: number = 2.18) => {
    setMappingShear(true);
    try {
      const res = await fetch("/api/infrastructure/cosmic-string-lens/map-shear", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_quasar: targetQuasar, deflection_arcsec: deflectionArcsec }),
      });
      if (res.ok) {
        const data: CosmicStringShearReceipt = await res.json();
        setShearReceipt(data);
      }
    } catch (err) {
      console.error("Spacetime shear mapping failed", err);
    } finally {
      setMappingShear(false);
    }
  };

  // Action: Collapse CTC Cauchy Instability
  const handleCollapseCauchyInstability = async (horizonId: string = "CTC-HORIZON-TIPLER", vector: string = "Retrocausal Closed Geodesic Incursion", joules: number = 7.4e35) => {
    setCollapsingCauchy(true);
    try {
      const res = await fetch("/api/security/ctc-firewall/collapse", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ horizon_id: horizonId, violation_vector: vector, backreaction_joules: joules }),
      });
      if (res.ok) {
        const data: CTCCauchyCollapseReceipt = await res.json();
        setCtcReceipt(data);
      }
    } catch (err) {
      console.error("Cauchy instability collapse failed", err);
    } finally {
      setCollapsingCauchy(false);
    }
  };

  // Action: Auction Dark Matter Halo Notes
  const handleAuctionDmhNotes = async (trancheId: string = "DMH-CORE-NFW-01", capitalQuadrillion: number = 5.0) => {
    setAuctioningDmhNotes(true);
    try {
      const res = await fetch("/api/finance/dark-matter-halo-dao/auction", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, capital_quadrillion_usd: capitalQuadrillion }),
      });
      if (res.ok) {
        const data: DarkMatterHaloAuctionReceipt = await res.json();
        setDmhReceipt(data);
      }
    } catch (err) {
      console.error("Dark matter halo auction failed", err);
    } finally {
      setAuctioningDmhNotes(false);
    }
  };
"""

OLD_HANDLER_ANCHOR = """  // Action: Issue Multi-Cluster Syndicated Debt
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
  };"""

if OLD_HANDLER_ANCHOR in content:
    content = content.replace(OLD_HANDLER_ANCHOR, OLD_HANDLER_ANCHOR + ACTION_HANDLERS)
    print("Added Phase XXXIX action handlers.")
else:
    raise ValueError("Could not find action handlers anchor")

# 6. Tab Navigation Buttons
OLD_TAB_BTN = """        <button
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

NEW_TAB_BTNS = """        <button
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
        </button>

        <button
          type="button"
          data-testid="cosmic-string-tab"
          onClick={() => setActiveTab("cosmic_string_gravitational_lens_grid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_string_gravitational_lens_grid"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Eye className="w-4 h-4 text-cyan-400" />
          Cosmic String Relativistic Gravitational Lens &amp; Shear Grid
        </button>

        <button
          type="button"
          data-testid="ctc-firewall-tab"
          onClick={() => setActiveTab("closed_timelike_curve_firewall")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "closed_timelike_curve_firewall"
              ? "border-red-400 text-red-300 bg-red-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4 text-red-400" />
          Chronology Protection Conjecture Relativistic CTC Chrono-Firewall
        </button>

        <button
          type="button"
          data-testid="dark-matter-halo-tab"
          onClick={() => setActiveTab("dark_matter_halo_securitization_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dark_matter_halo_securitization_dao"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4 text-violet-400" />
          Galactic Dark Matter Halo Gravitational Potential Securitization DAO
        </button>"""

if OLD_TAB_BTN in content:
    content = content.replace(OLD_TAB_BTN, NEW_TAB_BTNS)
    print("Added Phase XXXIX tab buttons.")
else:
    raise ValueError("Could not find tab buttons anchor")

# 7. Add JSX Panels at the end of Tab 112
TAB112_END = """                      <td className="py-3 px-3 text-right">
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
      )}"""

NEW_PANELS = """

      {/* TAB 113: Cosmic String Relativistic Gravitational Lensing & Spacetime Shear Sensor Network */}
      {activeTab === "cosmic_string_gravitational_lens_grid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900/60 to-slate-950/80 border border-cyan-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  Directive 113 (CTO Infrastructure)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-cyan-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-cyan-400 animate-pulse" />
                  LENSING_COHERENT
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Eye className="w-5 h-5 text-cyan-400" />
                Cosmic String Relativistic Gravitational Lensing &amp; Spacetime Shear Sensor Network
              </h2>
              <p className="text-xs text-slate-400">
                Topological defect conical spacetime lensing harnessing Gμ = 1.25e-7 string tension for multi-gigaparsec imaging.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="map-spacetime-shear-btn"
                onClick={() => handleMapSpacetimeShear()}
                disabled={mappingShear}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-blue-700 hover:from-cyan-500 hover:to-blue-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {mappingShear ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Eye className="w-4 h-4" />
                )}
                {mappingShear ? "Aligning Conical Metric..." : "Map Spacetime Shear"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {shearReceipt && (
            <div data-testid="cosmic-string-receipt" className="p-4 rounded-xl bg-cyan-500/10 border border-cyan-500/30 flex items-center justify-between text-xs font-mono text-cyan-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-cyan-400" />
                <span>
                  Shear Mapped: {shearReceipt.event_id} — {shearReceipt.node_id} ({shearReceipt.target_quasar}, Deflection: {shearReceipt.deflection_arcsec}\", Magnification: {shearReceipt.magnification_achieved}x)
                </span>
              </div>
              <span className="text-slate-400">{shearReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Deficit Angle</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {lensTelemetry?.deficit_angle_arcsec ?? 2.15}\"
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Conical Deflection Arc</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">String Tension Gμ</span>
              <p className="text-lg font-bold text-blue-400 mt-1 font-mono">
                {lensTelemetry?.string_tension_gmu != null ? lensTelemetry.string_tension_gmu.toExponential(2) : "1.25e-7"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Relativistic Linear Mass</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Magnification Power</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {lensTelemetry?.angular_magnification_factor ?? 450.0}x
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Interferometer Amplification</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Shear Sensitivity</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {lensTelemetry?.shear_detection_sensitivity_pct ?? 99.98}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Baselines Synchronized</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Eye className="w-4 h-4 text-cyan-400" />
              Cosmic String Relativistic Lensing Nodes &amp; Deflection Baselines
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Lensing Node Name</th>
                    <th className="pb-3 px-3">Deficit (\")</th>
                    <th className="pb-3 px-3">Magnification</th>
                    <th className="pb-3 px-3">Resolution (μas)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {lensingNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{n.node_name}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{n.conical_deficit_arcsec.toFixed(3)}\"</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{n.magnification_power}x</td>
                      <td className="py-3 px-3 text-blue-400 font-bold">{n.angular_resolution_microarcsec} μas</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {n.status}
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

      {/* TAB 114: Chronology Protection Conjecture Relativistic CTC Chrono-Firewall */}
      {activeTab === "closed_timelike_curve_firewall" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-red-950/40 via-slate-900/60 to-slate-950/80 border border-red-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-red-500/10 text-red-400 border border-red-500/30">
                  Directive 114 (CISO Security)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-red-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-red-400 animate-pulse" />
                  PROTECTION_LOCKED
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <ShieldAlert className="w-5 h-5 text-red-400" />
                Chronology Protection Conjecture Relativistic CTC Chrono-Firewall
              </h2>
              <p className="text-xs text-slate-400">
                Hawking Chronology Protection enforcement driving divergent quantum stress-energy to collapse closed timelike curves.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="collapse-cauchy-btn"
                onClick={() => handleCollapseCauchyInstability()}
                disabled={collapsingCauchy}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-500 hover:to-rose-600 text-white shadow-lg shadow-red-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {collapsingCauchy ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <ShieldAlert className="w-4 h-4" />
                )}
                {collapsingCauchy ? "Diverging Stress Tensor..." : "Collapse Cauchy Instability"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {ctcReceipt && (
            <div data-testid="ctc-firewall-receipt" className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 flex items-center justify-between text-xs font-mono text-red-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-red-400" />
                <span>
                  Cauchy Instability Collapsed: {ctcReceipt.event_id} — {ctcReceipt.horizon_id} ({ctcReceipt.violation_vector}, Backreaction: {ctcReceipt.backreaction_joules.toExponential(1)} J @ {ctcReceipt.instability_damping_pct}% Damping)
                </span>
              </div>
              <span className="text-slate-400">{ctcReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Chronology Protection</span>
              <p className="text-lg font-bold text-red-400 mt-1 font-mono">
                {ctcPosture?.chronology_protection_index_pct ?? 99.9999}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Hawking Invariance Standard</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Stress Divergence</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {ctcPosture?.stress_energy_divergence_gev4 != null ? `${ctcPosture.stress_energy_divergence_gev4.toExponential(2)} GeV⁴` : "8.45e32 GeV⁴"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Renormalized &lt;T_μν&gt; Divergence</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Cauchy Horizons</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {ctcPosture?.active_cauchy_horizons_monitored ?? 16} Horizons
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Monitored Singularity Perimeters</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Quench Reliability</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {ctcPosture?.causality_violation_quench_rate_pct ?? 99.995}%
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Sub-Planckian Backreaction</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <ShieldAlert className="w-4 h-4 text-red-400" />
              Monitored Cauchy Horizons &amp; Closed Geodesic Ergosurfaces
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Horizon ID</th>
                    <th className="pb-3 px-3">Horizon Name</th>
                    <th className="pb-3 px-3">Sector</th>
                    <th className="pb-3 px-3">Metric Strain (h)</th>
                    <th className="pb-3 px-3">Backreaction (GeV)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {ctcHorizons.map((h) => (
                    <tr key={h.horizon_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{h.horizon_id}</td>
                      <td className="py-3 px-3 text-red-300 font-sans text-[11px] font-bold">{h.horizon_name}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px] font-bold">{h.sector}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{h.metric_strain_h.toExponential(1)}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{h.quantum_backreaction_gev.toExponential(1)} GeV</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-red-500/10 text-red-400 border border-red-500/30">
                          {h.status}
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

      {/* TAB 115: Galactic Dark Matter Halo Gravitational Potential Securitization DAO */}
      {activeTab === "dark_matter_halo_securitization_dao" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900/60 to-slate-950/80 border border-violet-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 115 (CFO Finance)
                </span>
                <span className="flex items-center gap-1 text-[11px] text-violet-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-violet-400 animate-pulse" />
                  SECURITIZATION_ONLINE
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Layers className="w-5 h-5 text-violet-400" />
                Galactic Dark Matter Halo Gravitational Potential Securitization DAO
              </h2>
              <p className="text-xs text-slate-400">
                Sovereign DAO clearinghouse issuing zero-coupon notes collateralized by dark matter halo virial mass distributions.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="auction-dmh-notes-btn"
                onClick={() => handleAuctionDmhNotes()}
                disabled={auctioningDmhNotes}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-purple-700 hover:from-violet-500 hover:to-purple-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                {auctioningDmhNotes ? (
                  <RefreshCw className="w-4 h-4 animate-spin" />
                ) : (
                  <Layers className="w-4 h-4" />
                )}
                {auctioningDmhNotes ? "Auctioning Halo Notes..." : "Auction Halo Notes"}
              </button>
            </div>
          </div>

          {/* Receipt Banner */}
          {dmhReceipt && (
            <div data-testid="dark-matter-halo-receipt" className="p-4 rounded-xl bg-violet-500/10 border border-violet-500/30 flex items-center justify-between text-xs font-mono text-violet-300">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-violet-400" />
                <span>
                  Halo Notes Auctioned: {dmhReceipt.auction_id} — {dmhReceipt.tranche_id} (+${dmhReceipt.allocated_capital_quadrillion_usd}Q USD @ {dmhReceipt.cleared_yield_apy}% APY, Total Securitized: ${dmhReceipt.resulting_securitized_total_quadrillion_usd}Q)
                </span>
              </div>
              <span className="text-slate-400">{dmhReceipt.timestamp}</span>
            </div>
          )}

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Securitized Capital</span>
              <p className="text-lg font-bold text-violet-400 mt-1 font-mono">
                ${dmhSummary?.total_securitized_capital_quadrillion_usd ?? 210.5}Q USD
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Virial Halo Reserve Peg</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Underwritten Mass</span>
              <p className="text-lg font-bold text-cyan-400 mt-1 font-mono">
                {dmhSummary?.total_underwritten_halo_mass_m_sun != null ? `${dmhSummary.total_underwritten_halo_mass_m_sun.toExponential(2)} M☉` : "1.45e12 M☉"}
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Milky Way Virial Mass</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Velocity Dispersion</span>
              <p className="text-lg font-bold text-amber-400 mt-1 font-mono">
                {dmhSummary?.virial_velocity_dispersion_km_s ?? 225.0} km/s
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Jeans Equilibrium Dispersion</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/50 border border-slate-800">
              <span className="text-xs text-slate-400 uppercase font-mono">Gravitational Repo Yield</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {dmhSummary?.gravitational_repo_yield_apy ?? 11.45}% APY
              </p>
              <span className="text-[10px] text-slate-500 font-mono">Cosmic Virial Accretion</span>
            </div>
          </div>

          {/* Table */}
          <div className="p-5 rounded-2xl bg-slate-900/40 border border-slate-800/80 backdrop-blur-sm">
            <h3 className="text-sm font-semibold text-white mb-4 flex items-center gap-2">
              <Layers className="w-4 h-4 text-violet-400" />
              Galactic Virial Dark Matter Halo Density Tranches
            </h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 font-mono">
                    <th className="pb-3 px-3">Tranche ID</th>
                    <th className="pb-3 px-3">Tranche Name</th>
                    <th className="pb-3 px-3">Securitized (Q USD)</th>
                    <th className="pb-3 px-3">Core Density (M☉/kpc³)</th>
                    <th className="pb-3 px-3">Yield (APY)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dmhTranches.map((t) => (
                    <tr key={t.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{t.tranche_id}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{t.tranche_name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">${t.securitized_quadrillion_usd.toFixed(1)}Q</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(t.density_profile_rho0_msun_kpc3 / 1e6).toFixed(1)}M</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{t.yield_apy}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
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
"""

pos_tab112 = content.find(TAB112_END)
if pos_tab112 == -1:
    raise ValueError("Could not find TAB112_END anchor")

insert_pos = pos_tab112 + len(TAB112_END)
content = content[:insert_pos] + NEW_PANELS + content[insert_pos:]
print("Added Phase XXXIX JSX panels.")

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated GlobalScaleSyndicateStudio.tsx for Phase XXXIX!")
