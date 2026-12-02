"use client";

import {
  Activity,
  Anchor,
  Award,
  CheckCircle2,
  Compass,
  Cpu,
  Crosshair,
  DollarSign,
  Eye,
  Flame,
  Globe,
  Key,
  Layers,
  Lock,
  Network,
  Radio,
  RefreshCw,
  Scale,
  Send,
  Server,
  ShieldCheck,
  SunMedium,
  Target,
  TrendingUp,
  Waves,
  Zap,
} from "lucide-react";
import type { SyndicateState } from "./useSyndicateState";

export function PanelGroup3({ s }: { s: SyndicateState }) {
  const {
    activeTab,
    stellaratorTelemetry,
    modularCoils,
    modulatingStellarator,
    stellaratorReceipt,
    carbonRepoSummary,
    repoFacilities,
    executingRepo,
    repoReceipt,
    sqmPosture,
    sqmNodes,
    bufferingKeys,
    sqmReceipt,
    geoSuperTelemetry,
    geoSuperWells,
    modulatingTurbine,
    geoSuperReceipt,
    goldSummary,
    goldVaults,
    settlingGoldDvp,
    goldReceipt,
    solitonPosture,
    solitonCables,
    recalibratingSoliton,
    solitonReceipt,
    cryoTelemetry,
    cadrStages,
    demagnetizingCryo,
    cryoReceipt,
    lithiumSummary,
    lithiumDepots,
    executingLithiumSwap,
    lithiumReceipt,
    gravRadarPosture,
    gravApertures,
    sweepingGravAirspace,
    gravRadarReceipt,
    hydroTelemetry,
    hydroFacilities,
    dispatchingHydroPower,
    hydroReceipt,
    he3Summary,
    he3Vaults,
    settlingHe3Forward,
    he3Receipt,
    clockPosture,
    clockNodes,
    syncingClockMesh,
    clockReceipt,
    co2Telemetry,
    co2Wells,
    injectingCo2,
    co2Receipt,
    neodymiumSummary,
    neodymiumVaults,
    settlingNeodymiumOfftake,
    neodymiumReceipt,
    neutrinoPosture,
    neutrinoObservatories,
    sweepingNeutrino,
    neutrinoReceipt,
    elevatorTelemetry,
    elevatorClimbers,
    hoistingElevator,
    elevatorReceipt,
    noduleSummary,
    noduleVaults,
    settlingNoduleHedging,
    noduleReceipt,
    topoPosture,
    topoWaveguides,
    routingTopoKey,
    topoReceipt,
    albedoTelemetry,
    albedoFleets,
    dispersingCalcite,
    albedoReceipt,
    pgmSummary,
    pgmVaults,
    settlingCatalyst,
    pgmReceipt,
    hfgwPosture,
    hfgwInterferometers,
    emittingBeacon,
    hfgwReceipt,
    waveriderTelemetry,
    waveriderCorridors,
    dispatchingFlight,
    waveriderReceipt,
    lunarIceSummary,
    lunarIceReserves,
    settlingHydration,
    lunarIceReceipt,
    graserPosture,
    graserEmitters,
    firingGraser,
    graserReceipt,
    laserPropulsionTelemetry,
    laserArrays,
    beamingLaser,
    laserReceipt,
    asteroidSummary,
    asteroids,
    settlingAsteroidVoucher,
    asteroidReceipt,
    casimirPosture,
    casimirCavities,
    samplingCasimir,
    casimirReceipt,
    magnetosphereTelemetry,
    magnetosphereCoils,
    modulatingMagnetosphere,
    magnetosphereReceipt,
    fusionSummary,
    fusionVaults,
    settlingFusionForward,
    fusionFuelReceipt,
    muonPosture,
    muonDetectors,
    scanningMantle,
    muonReceipt,
    handleModulateStellarator,
    handleExecuteCarbonRepo,
    handleBufferQuantumKeys,
    handleModulateSupercriticalTurbine,
    handleSettleGoldDvp,
    handleRecalibrateSoliton,
    handleDemagnetizeCryo,
    handleExecuteLithiumSwap,
    handleSweepGravitationalAirspace,
    handleDispatchPhesPower,
    handleSettleHe3Forward,
    handleSyncQuantumClock,
    handleInjectCo2Basalt,
    handleSettleNeodymiumOfftake,
    handleSweepNeutrinoTomography,
    handleHoistElevatorPayload,
    handleSettleCobaltNickelHedging,
    handleRouteTopologicalKey,
    handleDisperseCalciteAerosol,
    handleSettleCatalystHedging,
    handleGenerateSpacetimeBeacon,
    handleDispatchHypersonicFlight,
    handleSettleLunarHydrationForward,
    handleFireGraserPulse,
    handleBeamLaserPropulsion,
    handleSettleAsteroidVoucher,
    handleSampleCasimirEntropy,
    handleModulateMagnetosphereField,
    handleSettleFusionFuelForward,
    handleScanMantle,
  } = s;

  return (
    <>
      {/* TAB 62: Superconducting Stellarator Quasi-Isodynamic Reactor & Direct Magnetic Tap Mesh */}
      {activeTab === "stellarator_hypergrid" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                    DIRECTIVE 62: ANEUTRONIC FUSION HYPERGRID
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {stellaratorTelemetry?.status ?? "DISRUPTION_FREE_STEADY_STATE_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Zap className="w-5 h-5 text-amber-400" />
                  Superconducting Stellarator Quasi-Isodynamic Reactor &amp; Direct Magnetic Tap Mesh
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Quasi-isodynamic 3D magnetic twist stellarator with 50 superconducting modular coils at 16.2 Tesla sustaining continuous disruption-free steady-state hydrogen/boron-11 (p-11B) aneutronic fusion delivering 680 MW net electrical output via 72.4% direct MHD tap efficiency at 1.012 PUE.
                </p>
              </div>

              <button
                type="button"
                data-testid="modulate-stellarator-btn"
                onClick={() => handleModulateStellarator()}
                disabled={modulatingStellarator}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${modulatingStellarator ? "animate-spin" : ""}`} />
                {modulatingStellarator ? "Modulating 3D Coil Field..." : "Modulate Stellarator Magnetic Shear"}
              </button>
            </div>

            {/* Receipt Banner */}
            {stellaratorReceipt && (
              <div
                data-testid="stellarator-modulate-receipt"
                className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Stellarator Magnetic Field Modulation Receipt: {stellaratorReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Target Coil: <span className="font-mono text-amber-300 font-bold">{stellaratorReceipt.coil_name}</span> | Shear Correction: <span className="font-mono text-slate-200">+{stellaratorReceipt.magnetic_shear_correction_pct}%</span> | Net Output: <span className="font-mono text-emerald-300 font-bold">{stellaratorReceipt.mhd_tap_output_mw} MW</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Quasi-isodynamic drift surfaces aligned; omnigenous neoclassical transport loss suppressed to zero neoclassical drift.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                  {stellaratorReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-amber-400" /> Net Electrical Output
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {stellaratorTelemetry?.net_electrical_output_mw ?? 680.0} MW
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  MHD Tap: {stellaratorTelemetry?.direct_mhd_tap_efficiency_pct ?? 72.4}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Peak Magnetic Field
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {stellaratorTelemetry?.peak_magnetic_field_tesla ?? 16.2} Tesla
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  50 High-Tc Superconducting Coils
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Flame className="w-3.5 h-3.5 text-emerald-400" /> Aneutronic Fuel
                </span>
                <p className="text-base font-black text-emerald-300 font-sans">
                  Hydrogen / Boron-11 (p-11B)
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Zero Tritium Blanket Required
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Server className="w-3.5 h-3.5 text-violet-400" /> HyperGrid Datacenter PUE
                </span>
                <p className="text-2xl font-black text-violet-300 font-mono">
                  {stellaratorTelemetry?.datacenter_pue ?? 1.012}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Continuous Runtime: {stellaratorTelemetry?.steady_state_plasma_runtime_hours ?? 1440.0} hrs
                </span>
              </div>
            </div>

            {/* Coils Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Zap className="w-4 h-4 text-amber-400" />
                  Superconducting 3D Modular Coil Field Confinement Modules
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {modularCoils.length} High-Field Superconducting Modular Coils
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Coil ID</th>
                      <th className="pb-3 px-3">Module Name</th>
                      <th className="pb-3 px-3">Twist Order</th>
                      <th className="pb-3 px-3">Current</th>
                      <th className="pb-3 px-3">Magnetic Flux</th>
                      <th className="pb-3 px-3">Cryo Temp</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {modularCoils.map((c) => (
                      <tr key={c.coil_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{c.coil_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                        <td className="py-3 px-3 text-amber-300 font-sans text-[11px]">{c.current_density_ma_per_sq_m ?? 145.0} MA/m²</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{c.magnetic_field_tesla ?? 16.8} T</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">+{c.quench_margin_kelvin ?? 4.5} K</td>
                        <td className="py-3 px-3 text-blue-300 font-mono text-[10px]">{c.coolant ?? "Supercritical Liquid Helium (4.2K)"}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
      {/* TAB 63: Programmable Carbon Removal Repurchase (Repo) Facility */}
      {activeTab === "programmable_carbon_repo" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                    DIRECTIVE 63: SOVEREIGN CARBON REPO FACILITY
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {carbonRepoSummary?.status ?? "SOVEREIGN_CARBON_REPO_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Scale className="w-5 h-5 text-emerald-400" />
                  Programmable Carbon Removal Repurchase (Repo) Facility
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Institutional repo facility accepting certified permanent geological CO2 removal certificates as collateral ($12.4B eligible collateral, 15.5M metric tons), providing overnight liquidity financing ($3.85B volume, 4.12% repo rate, 2.5% haircut) under sovereign green capital accords for 24 Tier-1 global banks.
                </p>
              </div>

              <button
                type="button"
                data-testid="execute-repo-btn"
                onClick={() => handleExecuteCarbonRepo()}
                disabled={executingRepo}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${executingRepo ? "animate-spin" : ""}`} />
                {executingRepo ? "Financing Repo..." : "Execute Carbon Repo Overnight Liquidity"}
              </button>
            </div>

            {/* Receipt Banner */}
            {repoReceipt && (
              <div
                data-testid="carbon-repo-receipt"
                className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Carbon Repo Liquidity Disbursement Receipt: {repoReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Facility: <span className="font-mono text-emerald-300 font-bold">{repoReceipt.facility_name}</span> | Notional Financed: <span className="font-mono text-slate-200">${(repoReceipt.repo_notional_usd ?? 75000000).toLocaleString()} USD</span> | Pledged CO2: <span className="font-mono text-cyan-300 font-bold">{(repoReceipt.carbon_certificates_pledged_tons ?? 937500).toLocaleString()} Tons</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Overnight liquidity routed via central bank sovereign green window at 4.12% interest with 2.5% haircut applied.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                  {repoReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Eligible Collateral
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  ${((carbonRepoSummary?.total_eligible_carbon_collateral_usd || 1.24e10) / 1e9).toFixed(2)}B USD
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Pledged CO2: {((carbonRepoSummary?.verified_geological_co2_certificates_tons || 1.55e7) / 1e6).toFixed(1)}M Tons
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Active Overnight Repo
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  ${((carbonRepoSummary?.active_overnight_repo_volume_usd || 3.85e9) / 1e9).toFixed(2)}B USD
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  24 Tier-1 Counterparty Banks
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Scale className="w-3.5 h-3.5 text-amber-400" /> Overnight Repo Rate
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {carbonRepoSummary?.overnight_repo_rate_pct ?? 4.12}%
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Haircut Applied: {carbonRepoSummary?.haircut_pct ?? 2.5}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-teal-400" /> BIS Accord Status
                </span>
                <p className="text-sm font-black text-teal-300 font-sans">
                  Sovereign Green Reserve
                </p>
                <span className="text-[10px] text-emerald-400 font-mono">
                  Zero Risk-Weight Accord
                </span>
              </div>
            </div>

            {/* Facilities Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Scale className="w-4 h-4 text-emerald-400" />
                  Eligible Geological Carbon Collateral Repo Facilities
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {repoFacilities.length} Global Repo Financing Facilities
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Facility ID</th>
                      <th className="pb-3 px-3">Facility Name</th>
                      <th className="pb-3 px-3">Borrower Category</th>
                      <th className="pb-3 px-3">Credit Limit</th>
                      <th className="pb-3 px-3">Utilized Amount</th>
                      <th className="pb-3 px-3">Coverage</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {repoFacilities.map((fac) => (
                      <tr key={fac.facility_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{fac.facility_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{fac.name}</td>
                        <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{fac.borrower_type}</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">${((fac.credit_limit_usd ?? 4e9) / 1e9).toFixed(1)}B</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">${((fac.utilized_amount_usd ?? 3.1e9) / 1e9).toFixed(1)}B</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{fac.collateral_coverage_pct ?? 105.0}%</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                            {fac.status}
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
      {/* TAB 64: Orbital Quantum Memory Optical Buffer & Photonic Entanglement Repeater Array */}
      {activeTab === "space_quantum_memory" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                    DIRECTIVE 64: ORBITAL QUANTUM BUFFER
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {sqmPosture?.status ?? "ORBITAL_QUANTUM_BUFFER_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Cpu className="w-5 h-5 text-cyan-400" />
                  Orbital Quantum Memory Optical Buffer &amp; Photonic Entanglement Repeater Array
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Cryogenic rare-earth doped crystal memory constellation buffering 48.5B entangled photon pairs across orbital hops with 1,240ms optical coherence and 98.7% storage fidelity.
                </p>
              </div>

              <button
                type="button"
                data-testid="buffer-keys-btn"
                onClick={() => handleBufferQuantumKeys()}
                disabled={bufferingKeys}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-blue-700 hover:from-cyan-500 hover:to-blue-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${bufferingKeys ? "animate-spin" : ""}`} />
                {bufferingKeys ? "Buffering Entangled Keys..." : "Buffer Quantum Entanglement Keys"}
              </button>
            </div>

            {/* Receipt Banner */}
            {sqmReceipt && (
              <div
                data-testid="sqm-buffer-receipt"
                className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Orbital Quantum Memory Key Buffer Receipt: {sqmReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Target Node: <span className="font-mono text-cyan-300 font-bold">{sqmReceipt.node_name}</span> | Buffered: <span className="font-mono text-slate-200">{(sqmReceipt.buffered_bits ?? 4096).toLocaleString()} bits</span> | Fidelity: <span className="font-mono text-emerald-300 font-bold">{sqmReceipt.fidelity_pct}%</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Photonic spin-wave storage locked in cryogenic Y2SiO5 crystal; quantum bit error rate suppressed below 0.85%.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                  {sqmReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Optical Coherence
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {sqmPosture?.optical_coherence_time_ms ?? 1240.0} ms
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Fidelity: {sqmPosture?.photon_storage_fidelity_pct ?? 98.7}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-blue-400" /> Buffered Pairs
                </span>
                <p className="text-2xl font-black text-blue-300 font-mono">
                  {((sqmPosture?.buffered_entangled_pairs || 4.85e10) / 1e9).toFixed(1)}B Pairs
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Post-Buffer QBER: {sqmPosture?.qber_post_buffer_pct ?? 0.82}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Globe className="w-3.5 h-3.5 text-violet-400" /> Repeater Constellation
                </span>
                <p className="text-2xl font-black text-violet-300 font-mono">
                  {sqmPosture?.orbital_repeater_nodes ?? 18} Nodes
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Active Memory Cells: {sqmPosture?.active_optical_memory_cells ?? 72}
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Cpu className="w-3.5 h-3.5 text-emerald-400" /> Crystal Medium
                </span>
                <p className="text-sm font-black text-emerald-300 font-sans truncate">
                  Y2SiO5:Eu3+ Cryogenic
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Spin-Wave Photonic Buffer
                </span>
              </div>
            </div>

            {/* Nodes Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Cpu className="w-4 h-4 text-cyan-400" />
                  Orbital Quantum Memory Constellation Nodes
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {sqmNodes.length} Active Quantum Repeater Satellites
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Node ID</th>
                      <th className="pb-3 px-3">Satellite Name</th>
                      <th className="pb-3 px-3">Orbit Altitude</th>
                      <th className="pb-3 px-3">Coherence</th>
                      <th className="pb-3 px-3">Storage Fidelity</th>
                      <th className="pb-3 px-3">Buffered Pairs</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {sqmNodes.map((n) => (
                      <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{n.name}</td>
                        <td className="py-3 px-3 text-cyan-300">{(n.altitude_km ?? 650).toLocaleString()} km</td>
                        <td className="py-3 px-3 text-blue-300">{n.coherence_ms ?? 1250.0} ms</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{n.fidelity_pct ?? 98.9}%</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{n.buffered_pairs_m ?? 850.0}M</td>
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
      {/* TAB 65: Ultra-Deep Supercritical Geothermal Magma Tap & Closed-Loop Binary Turbine */}
      {activeTab === "geothermal_supercritical" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-orange-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-orange-500/20 text-orange-300 border border-orange-500/30">
                    DIRECTIVE 65: SUPERCRITICAL MAGMA TAP
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {geoSuperTelemetry?.status ?? "SUPERCRITICAL_THERMAL_TAP_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Flame className="w-5 h-5 text-orange-400" />
                  Ultra-Deep Supercritical Geothermal Magma Tap &amp; Closed-Loop Binary Turbine
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Ultra-deep 5.2 km supercritical rock thermal extraction at 512°C and 245 bar delivering 740 MW net electrical output via 42.8% closed-loop binary supercritical cycle at 1.008 PUE.
                </p>
              </div>

              <button
                type="button"
                data-testid="modulate-turbine-btn"
                onClick={() => handleModulateSupercriticalTurbine()}
                disabled={modulatingTurbine}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-orange-600 to-amber-700 hover:from-orange-500 hover:to-amber-600 text-white shadow-lg shadow-orange-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${modulatingTurbine ? "animate-spin" : ""}`} />
                {modulatingTurbine ? "Modulating Magma Cycle..." : "Modulate Supercritical Magma Turbine"}
              </button>
            </div>

            {/* Receipt Banner */}
            {geoSuperReceipt && (
              <div
                data-testid="geo-turbine-receipt"
                className="p-4 rounded-xl bg-orange-950/30 border border-orange-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-orange-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Supercritical Magma Turbine Modulation Receipt: {geoSuperReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Well: <span className="font-mono text-orange-300 font-bold">{geoSuperReceipt.well_name}</span> | Flow: <span className="font-mono text-slate-200">{geoSuperReceipt.flow_rate_kg_s} kg/s</span> | Net Power: <span className="font-mono text-emerald-300 font-bold">{geoSuperReceipt.net_power_mw} MW</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Supercritical fluid enthalpy converted through high-pressure isobutane binary cycle; thermal brine reinjected 100% closed-loop.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-orange-500/20 text-orange-300 border border-orange-500/30 whitespace-nowrap">
                  {geoSuperReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-orange-400" /> Net Electrical Output
                </span>
                <p className="text-2xl font-black text-orange-300 font-mono">
                  {geoSuperTelemetry?.net_electrical_output_mw ?? 740.0} MW
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Gross Thermal: {geoSuperTelemetry?.gross_thermal_power_mwt ?? 1850.0} MWt
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Flame className="w-3.5 h-3.5 text-amber-400" /> Rock Temperature
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {geoSuperTelemetry?.subsurface_rock_temperature_celsius ?? 512.0}°C
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Depth: {((geoSuperTelemetry?.well_drilling_depth_meters || 5200) / 1000).toFixed(1)} km
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Fluid Pressure
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {geoSuperTelemetry?.supercritical_fluid_pressure_bar ?? 245.0} Bar
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Binary Efficiency: {geoSuperTelemetry?.closed_loop_binary_efficiency_pct ?? 42.8}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Server className="w-3.5 h-3.5 text-emerald-400" /> Datacenter PUE
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {geoSuperTelemetry?.datacenter_pue ?? 1.008}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Active Wells: {geoSuperTelemetry?.active_supercritical_wells ?? 16}
                </span>
              </div>
            </div>

            {/* Wells Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Flame className="w-4 h-4 text-orange-400" />
                  Supercritical Deep Magma Wells &amp; Subsurface Heat Exchangers
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {geoSuperWells.length} Supercritical Deep Production Wells
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Well ID</th>
                      <th className="pb-3 px-3">Field Name</th>
                      <th className="pb-3 px-3">Depth</th>
                      <th className="pb-3 px-3">Temperature</th>
                      <th className="pb-3 px-3">Pressure</th>
                      <th className="pb-3 px-3">Net Output</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {geoSuperWells.map((w) => (
                      <tr key={w.well_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{w.well_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{w.name}</td>
                        <td className="py-3 px-3 text-cyan-300">{(w.depth_m ?? 5200).toLocaleString()} m</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{w.temp_c ?? 512.0}°C</td>
                        <td className="py-3 px-3 text-blue-300">{w.pressure_bar ?? 245.0} bar</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{w.output_mw ?? 185.0} MW</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                            {w.status}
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
      {/* TAB 66: Audited Sovereign Gold Physical Bullion Tokenization & Instant DvP Settlement Rail */}
      {activeTab === "sovereign_gold_tokenization" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-yellow-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-yellow-500/20 text-yellow-300 border border-yellow-500/30">
                    DIRECTIVE 66: SOVEREIGN GOLD TOKENIZATION
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {goldSummary?.status ?? "LBMA_ALLOCATED_BULLION_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Award className="w-5 h-5 text-yellow-400" />
                  Audited Sovereign Gold Physical Bullion Tokenization &amp; Instant DvP Settlement Rail
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Allocated LBMA Good Delivery physical gold bullion custody ledger ($116.0B backing, 1,450 metric tons) supporting sub-2.0s Delivery-versus-Payment (DvP) sovereign FX and interbank reserves clearing.
                </p>
              </div>

              <button
                type="button"
                data-testid="settle-dvp-btn"
                onClick={() => handleSettleGoldDvp()}
                disabled={settlingGoldDvp}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-yellow-600 to-amber-700 hover:from-yellow-500 hover:to-amber-600 text-white shadow-lg shadow-yellow-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${settlingGoldDvp ? "animate-spin" : ""}`} />
                {settlingGoldDvp ? "Settling Bullion DvP..." : "Execute Sovereign Gold Instant DvP"}
              </button>
            </div>

            {/* Receipt Banner */}
            {goldReceipt && (
              <div
                data-testid="gold-dvp-receipt"
                className="p-4 rounded-xl bg-yellow-950/30 border border-yellow-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-yellow-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Sovereign Gold DvP Settlement Receipt: {goldReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Vault: <span className="font-mono text-yellow-300 font-bold">{goldReceipt.vault_name}</span> | Value Settled: <span className="font-mono text-slate-200">${(goldReceipt.settlement_usd ?? 125000000).toLocaleString()} USD</span> | Transferred: <span className="font-mono text-emerald-300 font-bold">{(goldReceipt.allocated_oz_transferred ?? 50240).toLocaleString()} oz</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Atomic Delivery-versus-Payment completed in {goldReceipt.dvp_speed_sec}s; bar serials verified via cryptographic LBMA Good Delivery digital warehouse receipt.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-yellow-500/20 text-yellow-300 border border-yellow-500/30 whitespace-nowrap">
                  {goldReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-yellow-400" /> Gold Backing Notional
                </span>
                <p className="text-2xl font-black text-yellow-300 font-mono">
                  ${((goldSummary?.gold_backing_notional_usd || 1.16e11) / 1e9).toFixed(1)}B USD
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Allocated: {(goldSummary?.total_allocated_gold_metric_tons ?? 1450.0).toLocaleString()} Metric Tons
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Award className="w-3.5 h-3.5 text-amber-400" /> Tokenized Supply
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {((goldSummary?.tokenized_bullion_supply_oz || 4.66e7) / 1e6).toFixed(1)}M oz
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  100% Physical Allocation Backed
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> DvP Settlement SLA
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {goldSummary?.instant_dvp_settlement_sla_sec ?? 1.8}s
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Instant Sovereign FX Rail
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Audit Standard
                </span>
                <p className="text-xs font-black text-emerald-300 font-sans">
                  LBMA Good Delivery Attested
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  {goldSummary?.active_participating_central_banks ?? 32} Central Banks
                </span>
              </div>
            </div>

            {/* Vaults Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Award className="w-4 h-4 text-yellow-400" />
                  Allocated Sovereign Gold Bullion Custody Vaults
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {goldVaults.length} Inspected Deep Sovereign Vault Facilities
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Vault ID</th>
                      <th className="pb-3 px-3">Vault Facility</th>
                      <th className="pb-3 px-3">Jurisdiction</th>
                      <th className="pb-3 px-3">Allocated Tons</th>
                      <th className="pb-3 px-3">Standard Bars</th>
                      <th className="pb-3 px-3">Purity</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {goldVaults.map((v) => (
                      <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                        <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.location}</td>
                        <td className="py-3 px-3 text-yellow-300 font-bold">{v.allocated_tons ?? 520.0} t</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{(v.bar_serial_count ?? 41600).toLocaleString()} bars</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{v.purity_fineness ?? 0.9999} Fine</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-yellow-500/10 text-yellow-400 border border-yellow-500/30">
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
      {/* TAB 67: Subsea Transoceanic Dark-Fiber Soliton QKD & Dispersion-Managed Encryption Ring */}
      {activeTab === "dark_fiber_soliton" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-sky-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                    DIRECTIVE 67: TRANSOCEANIC SOLITON QKD
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {solitonPosture?.status ?? "OPTICAL_SOLITON_ENCRYPTION_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Waves className="w-5 h-5 text-sky-400" />
                  Subsea Transoceanic Dark-Fiber Soliton QKD &amp; Dispersion-Managed Encryption Ring
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Transoceanic dispersion-managed dark-fiber mesh spanning 24,500 km delivering continuous 1.8 ps optical soliton pulses at 800 Tbps with 99.98% polarization tracking and physical-layer quantum security.
                </p>
              </div>

              <button
                type="button"
                data-testid="recalibrate-soliton-btn"
                onClick={() => handleRecalibrateSoliton()}
                disabled={recalibratingSoliton}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${recalibratingSoliton ? "animate-spin" : ""}`} />
                {recalibratingSoliton ? "Recalibrating Soliton Bias..." : "Recalibrate Soliton Optical Bias"}
              </button>
            </div>

            {/* Receipt Banner */}
            {solitonReceipt && (
              <div
                data-testid="soliton-recalibrate-receipt"
                className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Soliton Dispersion Compensation Receipt: {solitonReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Subsea Cable: <span className="font-mono text-sky-300 font-bold">{solitonReceipt.cable_name}</span> | Bias Adjusted: <span className="font-mono text-slate-200">+{solitonReceipt.pulse_bias_mw} mW</span> | Soliton SNR: <span className="font-mono text-emerald-300 font-bold">{solitonReceipt.soliton_snr_db} dB</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Nonlinear Kerr phase shift balanced with anomalous chromatic dispersion; temporal envelope stabilized across transoceanic repeater chain.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                  {solitonReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-sky-400" /> Line-Rate Throughput
                </span>
                <p className="text-2xl font-black text-sky-300 font-mono">
                  {solitonPosture?.line_rate_throughput_tbps ?? 800.0} Tbps
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Pulse Width: {solitonPosture?.soliton_pulse_width_ps ?? 1.8} ps
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Globe className="w-3.5 h-3.5 text-cyan-400" /> Transoceanic Span
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {((solitonPosture?.total_route_length_km || 24500) / 1000).toFixed(1)}k km
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  8 Dark-Fiber Subsea Cables
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Waves className="w-3.5 h-3.5 text-blue-400" /> Optical Wavelength
                </span>
                <p className="text-2xl font-black text-blue-300 font-mono">
                  {solitonPosture?.optical_wavelength_nm ?? 1550.12} nm
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  144 Dispersion Repeaters
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Polarization Tracking
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {solitonPosture?.polarization_tracking_accuracy_pct ?? 99.98}%
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Sub-Nanosecond Auto-Alignment
                </span>
              </div>
            </div>

            {/* Cables Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Waves className="w-4 h-4 text-sky-400" />
                  Transoceanic Dark-Fiber Subsea Cable Conduits
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {solitonCables.length} Active Dispersion-Managed Subsea Pairs
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Cable ID</th>
                      <th className="pb-3 px-3">Subsea System</th>
                      <th className="pb-3 px-3">Transoceanic Route</th>
                      <th className="pb-3 px-3">Length</th>
                      <th className="pb-3 px-3">Throughput</th>
                      <th className="pb-3 px-3">QBER</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {solitonCables.map((c) => (
                      <tr key={c.cable_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{c.cable_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                        <td className="py-3 px-3 text-sky-300 font-sans text-[11px]">{c.route}</td>
                        <td className="py-3 px-3 text-cyan-300">{(c.length_km ?? 9600).toLocaleString()} km</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{c.throughput_tbps ?? 160.0} Tbps</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{c.qber_pct ?? 0.72}%</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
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
      {/* TAB 68: Magnetocaloric Sub-Kelvin Superconducting Cryo-Cooling Loop for Exascale Qubits */}
      {activeTab === "magnetocaloric_cryo" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                    DIRECTIVE 68: EXASCALE SUB-KELVIN CRYO
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {cryoTelemetry?.status ?? "CONTINUOUS_ADR_SUBKELVIN_LOCKED"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Cpu className="w-5 h-5 text-indigo-400" />
                  Magnetocaloric Sub-Kelvin Superconducting Cryo-Cooling Loop for Exascale Qubits
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Multi-stage Continuous Adiabatic Demagnetization Refrigerator (CADR) utilizing GGG and DGG magnetic refrigerants delivering continuous 15 mK base temperature and 120 μW cooling power for 100,000 topological AI qubits at 1.006 PUE.
                </p>
              </div>

              <button
                type="button"
                data-testid="demagnetize-cryo-btn"
                onClick={() => handleDemagnetizeCryo()}
                disabled={demagnetizingCryo}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-600 to-purple-700 hover:from-indigo-500 hover:to-purple-600 text-white shadow-lg shadow-indigo-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${demagnetizingCryo ? "animate-spin" : ""}`} />
                {demagnetizingCryo ? "Demagnetizing CADR Stage..." : "Demagnetize CADR Salt-Pill Stage"}
              </button>
            </div>

            {/* Receipt Banner */}
            {cryoReceipt && (
              <div
                data-testid="cadr-demag-receipt"
                className="p-4 rounded-xl bg-indigo-950/30 border border-indigo-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      CADR Demagnetization Entropy Reduction Receipt: {cryoReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Stage: <span className="font-mono text-indigo-300 font-bold">{cryoReceipt.stage_name}</span> | Ramp Rate: <span className="font-mono text-slate-200">-{cryoReceipt.field_ramp_t_per_s} T/s</span> | Base Temp: <span className="font-mono text-cyan-300 font-bold">{cryoReceipt.base_temp_mk} mK</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Magnetic dipole spin entropy removed via cyclic adiabatic demagnetization; zero liquid helium-3 consumable required.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 whitespace-nowrap">
                  {cryoReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-indigo-400" /> Base Temperature
                </span>
                <p className="text-2xl font-black text-indigo-300 font-mono">
                  {cryoTelemetry?.base_temperature_millikelvin ?? 15.0} mK
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  0.015 Kelvin Continuous
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-purple-400" /> Cooling Power
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {cryoTelemetry?.cryogenic_cooling_power_microwatts ?? 120.0} μW
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Continuous ADR Cycle
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Cpu className="w-3.5 h-3.5 text-cyan-400" /> Supported Qubits
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {(cryoTelemetry?.supported_exascale_qubits ?? 100000).toLocaleString()}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Exascale Topological Array
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Server className="w-3.5 h-3.5 text-emerald-400" /> Cryocooler PUE
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {cryoTelemetry?.cryocooler_pue ?? 1.006}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  6 CADR Thermal Stages
                </span>
              </div>
            </div>

            {/* Stages Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Cpu className="w-4 h-4 text-indigo-400" />
                  Multi-Stage Continuous Adiabatic Demagnetization (CADR) Stages
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {cadrStages.length} Thermal Demagnetization Pill Stages
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Stage ID</th>
                      <th className="pb-3 px-3">Stage Architecture</th>
                      <th className="pb-3 px-3">Operating Temp</th>
                      <th className="pb-3 px-3">Magnetic Field</th>
                      <th className="pb-3 px-3">Cooling Power</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {cadrStages.map((s) => (
                      <tr key={s.stage_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{s.stage_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{s.name}</td>
                        <td className="py-3 px-3 text-indigo-300 font-bold">{s.temp_k ?? 4.2} K</td>
                        <td className="py-3 px-3 text-cyan-300">{s.magnetic_field_t ?? 0.0} Tesla</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">
                          {(s.cooling_power_w ?? 1.5) >= 0.001 ? `${(s.cooling_power_w ?? 1.5)} W` : `${((s.cooling_power_w ?? 0.00012) * 1e6).toFixed(0)} μW`}
                        </td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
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
      {/* TAB 69: Sovereign Strategic Lithium Hydroxide Physical Reserve & Battery Capacity Swap Facility */}
      {activeTab === "sovereign_lithium_reserve" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                    DIRECTIVE 69: STRATEGIC LITHIUM RESERVE
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {lithiumSummary?.status ?? "BATTERY_GRADE_LIOH_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Zap className="w-5 h-5 text-emerald-400" />
                  Sovereign Strategic Lithium Hydroxide Physical Reserve &amp; Battery Capacity Swap Facility
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Allocated physical battery-grade lithium hydroxide (LiOH·H2O) reserve backing $18.48B in critical minerals collateral (240,000 metric tons) clearing forward battery cell capacity swaps for 18 participating gigafactories.
                </p>
              </div>

              <button
                type="button"
                data-testid="execute-lithium-swap-btn"
                onClick={() => handleExecuteLithiumSwap()}
                disabled={executingLithiumSwap}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${executingLithiumSwap ? "animate-spin" : ""}`} />
                {executingLithiumSwap ? "Clearing Lithium Swap..." : "Execute Strategic Lithium Swap"}
              </button>
            </div>

            {/* Receipt Banner */}
            {lithiumReceipt && (
              <div
                data-testid="lithium-swap-receipt"
                className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Lithium Reserve Capacity Swap Receipt: {lithiumReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Depot: <span className="font-mono text-emerald-300 font-bold">{lithiumReceipt.facility_name}</span> | Swap Notional: <span className="font-mono text-slate-200">${(lithiumReceipt.swap_amount_usd ?? 150000000).toLocaleString()} USD</span> | LiOH Allocated: <span className="font-mono text-cyan-300 font-bold">{(lithiumReceipt.lithium_tons_allocated ?? 1948).toLocaleString()} Tons</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Critical minerals forward warehouse warrant locked; physical battery-grade LiOH monohydrate purity certified at 99.5%.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                  {lithiumReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Reserve Market Value
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  ${((lithiumSummary?.reserve_market_value_usd || 1.848e10) / 1e9).toFixed(2)}B USD
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Stock: {(lithiumSummary?.total_physical_reserve_metric_tons ?? 240000).toLocaleString()} Metric Tons
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Active Swap Volume
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  ${((lithiumSummary?.active_battery_swap_volume_usd || 4.65e9) / 1e9).toFixed(2)}B USD
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  12-Month Rolling Tenor
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Server className="w-3.5 h-3.5 text-teal-400" /> Participating Gigafactories
                </span>
                <p className="text-2xl font-black text-teal-300 font-mono">
                  {lithiumSummary?.participating_gigafactories ?? 18} Plants
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  4 Global Strategic Depots
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Purity Grade Standard
                </span>
                <p className="text-xs font-black text-amber-300 font-sans">
                  99.5% LiOH·H2O Monohydrate
                </p>
                <span className="text-[10px] text-emerald-400 font-mono">
                  Independent Assay Certified
                </span>
              </div>
            </div>

            {/* Depots Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Zap className="w-4 h-4 text-emerald-400" />
                  Strategic Allocated Lithium Hydroxide Monohydrate Depots
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {lithiumDepots.length} Sovereign Critical Minerals Storage Facilities
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Depot ID</th>
                      <th className="pb-3 px-3">Facility Name</th>
                      <th className="pb-3 px-3">Jurisdiction</th>
                      <th className="pb-3 px-3">Physical Stock</th>
                      <th className="pb-3 px-3">GWh Equivalent</th>
                      <th className="pb-3 px-3">Audit Standard</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {lithiumDepots.map((d) => (
                      <tr key={d.facility_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{d.facility_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{d.name}</td>
                        <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{d.location}</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{(d.physical_stock_tons ?? 75000).toLocaleString()} t</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{d.capacity_gwh_equivalent ?? 60.0} GWh</td>
                        <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{d.warehouse_receipt_audit}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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
      {/* TAB 70: Deep-Space Laser Interferometric Gravitational Gradient Radar */}
      {activeTab === "gravitational_gradient_radar" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-violet-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  DIRECTIVE 70: GRAVITATIONAL GRADIENT RADAR
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {gravRadarPosture?.status ?? "GRAVITATIONAL_INTERFEROMETRIC_SURVEILLANCE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-violet-400" />
                Deep-Space Laser Interferometric Gravitational Gradient Active Radar &amp; Inertial Navigation Aperture
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                100,000 km baseline space laser interferometer constellation sensing micro-arcsecond gravitational mass gradients and detecting stealth orbital micro-debris with 1.2e-21 strain sensitivity.
              </p>
            </div>

            <button
              type="button"
              data-testid="sweep-grav-btn"
              onClick={() => handleSweepGravitationalAirspace()}
              disabled={sweepingGravAirspace}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${sweepingGravAirspace ? "animate-spin" : ""}`} />
              {sweepingGravAirspace ? "Scanning Grav-Gradients..." : "Sweep Gravitational Airspace"}
            </button>
          </div>

          {/* Receipt Banner */}
          {gravRadarReceipt && (
            <div
              data-testid="grav-sweep-receipt"
              className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Gravitational Gradient Sweep Receipt: {gravRadarReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Aperture: <span className="font-mono text-violet-300 font-bold">{gravRadarReceipt.aperture_name}</span> | Sector: <span className="font-mono text-slate-200">{gravRadarReceipt.sector}</span> | Resolved Signatures: <span className="font-mono text-cyan-300 font-bold">{gravRadarReceipt.mass_signatures_resolved} Vectors</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Mass gradient resolution confirmed at {gravRadarReceipt.gradient_resolution_eotvos} Eötvös; zero inertial navigation drift detected.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                {gravRadarReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-violet-400" /> Interferometer Arm Baseline
              </span>
              <p className="text-2xl font-black text-violet-300 font-mono">
                {(gravRadarPosture?.interferometer_arm_length_km ?? 100000).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Laser Wavelength: {gravRadarPosture?.laser_wavelength_nm ?? 1064.0} nm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-cyan-400" /> Strain Sensitivity Floor
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                1.2e-21 h/√Hz
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Micro-Arcsec Inertial Precision
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-indigo-400" /> Mass Gradient Resolution
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {gravRadarPosture?.mass_gradient_resolution_eotvos ?? 0.0014} Eötvös
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {gravRadarPosture?.active_interferometer_constellations ?? 3} Active Constellations
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Tracked Stealth Vectors
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {gravRadarPosture?.tracked_stealth_mass_vectors ?? 64} Targets
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Drift: {gravRadarPosture?.inertial_navigation_drift_arcsec_yr ?? 0.0004} arcsec/yr
              </span>
            </div>
          </div>

          {/* Apertures Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-violet-400" />
                Deep-Space Laser Interferometric Apertures
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {gravApertures.length} Phase-Locked Spacecraft Apertures
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Aperture ID</th>
                    <th className="pb-3 px-3">Aperture Name</th>
                    <th className="pb-3 px-3">Orbital Position</th>
                    <th className="pb-3 px-3">Baseline</th>
                    <th className="pb-3 px-3">Laser Power</th>
                    <th className="pb-3 px-3">Strain Floor</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {gravApertures.map((a) => (
                    <tr key={a.aperture_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{a.aperture_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{a.name}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{a.position}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(a.baseline_km ?? 100000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{a.laser_power_w ?? 12.0} W</td>
                      <td className="py-3 px-3 text-slate-300">{a.strain_floor ?? "1.2e-21"}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                          {a.status}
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
      {/* TAB 71: Distributed Closed-Loop Micro-Pumped Hydro Energy Storage */}
      {activeTab === "micro_hydro_pumped_storage" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  DIRECTIVE 71: MICRO-HYDRO PUMPED STORAGE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {hydroTelemetry?.status ?? "CLOSED_LOOP_PHES_DISPATCH_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Activity className="w-5 h-5 text-cyan-400" />
                Distributed Closed-Loop Micro-Pumped Hydro Energy Storage (PHES) HyperGrid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Modular subterranean ultra-high head (1,200 m) pumped hydro energy storage balancing 1.2 GW of transient data center AI training spikes at 84.5% round-trip efficiency in 45 milliseconds.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-phes-btn"
              onClick={() => handleDispatchPhesPower()}
              disabled={dispatchingHydroPower}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-blue-700 hover:from-cyan-500 hover:to-blue-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingHydroPower ? "animate-spin" : ""}`} />
              {dispatchingHydroPower ? "Ramping PHES Turbines..." : "Dispatch Transient Hydro Power"}
            </button>
          </div>

          {/* Receipt Banner */}
          {hydroReceipt && (
            <div
              data-testid="phes-dispatch-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Subterranean PHES Power Dispatch Receipt: {hydroReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Facility: <span className="font-mono text-cyan-300 font-bold">{hydroReceipt.facility_name}</span> | Transient Power Dispatched: <span className="font-mono text-emerald-300 font-bold">{hydroReceipt.dispatch_mw} MW</span> | Response Time: <span className="font-mono text-amber-300 font-bold">{hydroReceipt.response_time_ms} ms</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Closed-loop Pelton impulse hydro generator synchronized; AI data center transient grid frequency deviation suppressed.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {hydroReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-cyan-400" /> Total Installed Capacity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(hydroTelemetry?.total_installed_capacity_mw ?? 1200).toLocaleString()} MW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Stored Energy: {(hydroTelemetry?.stored_energy_gwh ?? 9.6).toFixed(1)} GWh
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-blue-400" /> Hydraulic Head
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {(hydroTelemetry?.hydraulic_head_meters ?? 1200).toLocaleString()} m
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Ultra-High Pressure Caverns
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Round-Trip Efficiency
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {(hydroTelemetry?.round_trip_efficiency_pct ?? 84.5).toFixed(1)}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Response: {hydroTelemetry?.response_time_milliseconds ?? 45.0} ms
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Datacenter Buffer PUE
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {hydroTelemetry?.datacenter_pue ?? 1.005} PUE
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Transient Protection: {hydroTelemetry?.datacenter_transient_buffer_pct ?? 99.99}%
              </span>
            </div>
          </div>

          {/* Caverns Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Activity className="w-4 h-4 text-cyan-400" />
                Subterranean Closed-Loop PHES Pressure Caverns
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {hydroFacilities.length} Ultra-High Head Storage Loops
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cavern ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Geological Basin</th>
                    <th className="pb-3 px-3">Head (m)</th>
                    <th className="pb-3 px-3">Capacity (MW)</th>
                    <th className="pb-3 px-3">Storage (MWh)</th>
                    <th className="pb-3 px-3">Efficiency</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {hydroFacilities.map((f) => (
                    <tr key={f.facility_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{f.facility_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{f.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{f.location}</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{f.head_m ?? 1200} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(f.capacity_mw ?? 300).toLocaleString()} MW</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{(f.storage_mwh ?? 2400).toLocaleString()} MWh</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{f.roundtrip_eff_pct ?? 84.5}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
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
      {/* TAB 72: Sovereign Lunar Helium-3 Extraterrestrial Depository */}
      {activeTab === "sovereign_helium3_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 72: LUNAR HELIUM-3 DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {he3Summary?.status ?? "LUNAR_REGOLITH_HE3_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-amber-400" />
                Sovereign Lunar Helium-3 Extraterrestrial Energy Commodity Depository &amp; Futures Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody ledger and forward physical contracts for certified lunar-regolith-extracted Helium-3 fuel backing $25.0B in next-generation fusion energy collateral.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-he3-btn"
              onClick={() => handleSettleHe3Forward()}
              disabled={settlingHe3Forward}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingHe3Forward ? "animate-spin" : ""}`} />
              {settlingHe3Forward ? "Clearing Helium-3 Forward..." : "Settle Helium-3 Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {he3Receipt && (
            <div
              data-testid="he3-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Lunar Helium-3 Forward Settlement Receipt: {he3Receipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Vault: <span className="font-mono text-amber-300 font-bold">{he3Receipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(he3Receipt.settlement_usd ?? 100000000).toLocaleString()} USD</span> | 3He Allocated: <span className="font-mono text-cyan-300 font-bold">{he3Receipt.he3_kg_allocated ?? 10.0} kg</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Cryogenic vacuum canister sealed at 2.1 K; IAEA safeguards and mass spectrometry isotopic purity confirmed.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {he3Receipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((he3Summary?.depository_valuation_usd || 2.5e10) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Futures: ${((he3Summary?.cleared_fusion_futures_volume_usd || 6.25e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-orange-400" /> Allocated Helium-3 Mass
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {(he3Summary?.total_allocated_he3_kg ?? 2500).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Fusion Equiv: {(he3Summary?.fusion_energy_equivalent_petajoules ?? 2150).toLocaleString()} PJ
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-yellow-400" /> Participating Fusion Grids
              </span>
              <p className="text-2xl font-black text-yellow-300 font-mono">
                {he3Summary?.participating_sovereign_fusion_grids ?? 16} Grids
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {he3Summary?.lunar_mining_surface_concessions ?? 6} Surface Concessions
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Isotopic Purity
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {he3Summary?.isotopic_purity_pct ?? 99.9995}%
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Cryogenic Depository Storage (2.1 K)
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Flame className="w-4 h-4 text-amber-400" />
                Physical Lunar Helium-3 Depository Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {he3Vaults.length} Cryogenic Custody Vault Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Depository Name</th>
                    <th className="pb-3 px-3">Facility Location</th>
                    <th className="pb-3 px-3">Allocated Mass</th>
                    <th className="pb-3 px-3">Cryo Temp</th>
                    <th className="pb-3 px-3">Canisters</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {he3Vaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{(v.allocated_kg ?? 500).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.cryo_temp_k ?? 2.1} K</td>
                      <td className="py-3 px-3 text-yellow-300 font-bold">{v.canister_serial_count ?? 50}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_status}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
      {/* TAB 73: Global Quantum-Entangled Atomic Clock Optical Comb Mesh */}
      {activeTab === "quantum_entangled_clock_network" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 73: QUANTUM ENTANGLED CLOCK MESH
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {clockPosture?.status ?? "OPTICAL_COMB_ENTANGLEMENT_LOCKED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Network className="w-5 h-5 text-emerald-400" />
                Global Quantum-Entangled Atomic Clock Optical Comb Mesh &amp; Relativistic Geodesy Reference
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Femtosecond-synchronized strontium optical lattice clock grid distributed over satellite free-space optical links, measuring Earth geopotential height variations at millimeter precision with 1.5e-18 frequency uncertainty.
              </p>
            </div>

            <button
              type="button"
              data-testid="sync-optical-clock-btn"
              onClick={() => handleSyncQuantumClock()}
              disabled={syncingClockMesh}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${syncingClockMesh ? "animate-spin" : ""}`} />
              {syncingClockMesh ? "Locking Optical Comb..." : "Synchronize Optical Clock Mesh"}
            </button>
          </div>

          {/* Receipt Banner */}
          {clockReceipt && (
            <div
              data-testid="optical-clock-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Optical Comb Synchronization Receipt: {clockReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Anchor Node: <span className="font-mono text-emerald-300 font-bold">{clockReceipt.node_name}</span> | Geoid Resolution: <span className="font-mono text-cyan-300 font-bold">{clockReceipt.target_geoid_height_mm} mm</span> | Timing Jitter: <span className="font-mono text-amber-300 font-bold">{clockReceipt.femtosecond_jitter_fs} fs</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Relativistic gravitational redshift calibrated; financial transaction timestamps sealed with sub-nanosecond non-repudiation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {clockReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-emerald-400" /> Frequency Uncertainty
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                1.5e-18 Δν/ν
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Strontium-87 3D Optical Lattice
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-cyan-400" /> Timing Jitter Floor
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {clockPosture?.femtosecond_timing_jitter_fs ?? 12.0} fs
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Geoid Resolution: {clockPosture?.relativistic_geodesy_height_res_mm ?? 1.5} mm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-teal-400" /> Satellite Optical Links
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {clockPosture?.satellite_free_space_optical_links ?? 12} Space Links
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {clockPosture?.active_optical_lattice_nodes ?? 8} Primary Metrology Nodes
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Sealed Timestamp Rate
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                1,000,000 /sec
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Relativistic Proof-of-Time
              </span>
            </div>
          </div>

          {/* Nodes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Network className="w-4 h-4 text-emerald-400" />
                Primary Strontium Optical Lattice Clock Anchor Nodes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {clockNodes.length} Phase-Coherent National Metrology Observatories
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Observatory Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Altitude (m)</th>
                    <th className="pb-3 px-3">Optical Freq</th>
                    <th className="pb-3 px-3">Allan Dev (1s)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {clockNodes.map((n) => (
                    <tr key={n.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{n.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{n.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{n.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{n.altitude_m ?? 50.0} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{n.optical_freq_thz ?? 429.228} THz</td>
                      <td className="py-3 px-3 text-slate-300">{n.allen_deviation_1s ?? "2.1e-17"}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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
      {/* TAB 74: Basaltic Subsea Carbon Mineralization & Geothermal Basalt Injection HyperLoop */}
      {activeTab === "subsea_co2_mineralization_grid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-teal-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-teal-500/20 text-teal-300 border border-teal-500/30">
                  DIRECTIVE 74: SUBSEA BASALT MINERALIZATION
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {co2Telemetry?.status ?? "OFFSHORE_BASALT_MINERALIZATION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-teal-400" />
                Basaltic Subsea Carbon Mineralization &amp; Geothermal Basalt Injection HyperLoop
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-pressure offshore reactive basalt mineralization loop permanently dissolving and mineralizing 50 Mt/yr of captured CO2 into solid subterranean carbonate rock with 100,000-year permanence guarantee.
              </p>
            </div>

            <button
              type="button"
              data-testid="inject-co2-btn"
              onClick={() => handleInjectCo2Basalt()}
              disabled={injectingCo2}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-cyan-700 hover:from-teal-500 hover:to-cyan-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${injectingCo2 ? "animate-spin" : ""}`} />
              {injectingCo2 ? "Injecting Dense CO2..." : "Inject Offshore CO2 Basalt Pulse"}
            </button>
          </div>

          {/* Receipt Banner */}
          {co2Receipt && (
            <div
              data-testid="co2-injection-receipt"
              className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Offshore Basaltic Injection Receipt: {co2Receipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Wellhead: <span className="font-mono text-teal-300 font-bold">{co2Receipt.well_name}</span> | CO2 Injected: <span className="font-mono text-emerald-300 font-bold">{(co2Receipt.injected_co2_metric_tons ?? 5000).toLocaleString()} Tons</span> | Mineralization Ratio: <span className="font-mono text-cyan-300 font-bold">{co2Receipt.mineralization_ratio_pct ?? 98.4}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical aqueous CO2 dissolved in porous oceanic basalt; rapid precipitation into solid calcite verified via downhole sonic logging.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                {co2Receipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-teal-400" /> Annual Mineralization Capacity
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {co2Telemetry?.total_annual_capacity_mt ?? 50.0} Mt/yr
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cumulative Stored: {co2Telemetry?.cumulative_mineralized_co2_mt ?? 12.4} Mt CO2
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-cyan-400" /> Dissolution Kinetics
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {co2Telemetry?.reaction_kinetics_dissolution_months ?? 2.0} Months
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Injection Pressure: {co2Telemetry?.injection_pressure_bar ?? 280.0} bar
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Seismic Integrity Index
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {co2Telemetry?.seismic_integrity_index ?? 0.9998}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {co2Telemetry?.active_offshore_wellheads ?? 16} Active Offshore Wellheads
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Geological Permanence
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                100,000+ Years
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Zero Outgassing Risk
              </span>
            </div>
          </div>

          {/* Wells Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Waves className="w-4 h-4 text-teal-400" />
                Subsea Basaltic Injection Wellheads
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {co2Wells.length} Offshore Subterranean Carbon Sinks
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Well ID</th>
                    <th className="pb-3 px-3">Wellhead Name</th>
                    <th className="pb-3 px-3">Ocean Basin</th>
                    <th className="pb-3 px-3">Depth (m)</th>
                    <th className="pb-3 px-3">Flow Rate (t/h)</th>
                    <th className="pb-3 px-3">Mineralization</th>
                    <th className="pb-3 px-3">Seismic Risk</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {co2Wells.map((w) => (
                    <tr key={w.well_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{w.well_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{w.name}</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px] font-bold">{w.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{w.depth_m ?? 2400} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{w.flow_rate_t_per_h ?? 600.0} t/h</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{w.mineralization_pct ?? 98.0}%</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{w.seismic_risk}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                          {w.status}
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
      {/* TAB 75: Sovereign Rare-Earth Neodymium Permanent Magnet Depository */}
      {activeTab === "sovereign_neodymium_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 75: STRATEGIC NEODYMIUM DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {neodymiumSummary?.status ?? "RARE_EARTH_PERMANENT_MAGNET_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-amber-400" />
                Sovereign Rare-Earth Neodymium-Dysprosium Permanent Magnet Physical Strategic Depository &amp; Offtake Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody warehouse network holding 12,000 metric tons of sintered NdFeB permanent magnet alloys backing $4.8B USD in sovereign clean-energy and defense turbine forward offtake commitments.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-neodymium-btn"
              onClick={() => handleSettleNeodymiumOfftake()}
              disabled={settlingNeodymiumOfftake}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingNeodymiumOfftake ? "animate-spin" : ""}`} />
              {settlingNeodymiumOfftake ? "Clearing Neodymium Offtake..." : "Settle Permanent Magnet Offtake"}
            </button>
          </div>

          {/* Receipt Banner */}
          {neodymiumReceipt && (
            <div
              data-testid="neodymium-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Permanent Magnet Offtake Settlement Receipt: {neodymiumReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Depository Vault: <span className="font-mono text-amber-300 font-bold">{neodymiumReceipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(neodymiumReceipt.settlement_usd ?? 85000000).toLocaleString()} USD</span> | NdFeB Allocated: <span className="font-mono text-cyan-300 font-bold">{neodymiumReceipt.ndfeb_metric_tons_allocated ?? 212.5} Tons</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    High-temperature sintered NdFeB magnet alloys sealed under inert gas; defense and wind turbine offtake warrant cross-attested.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {neodymiumReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((neodymiumSummary?.depository_valuation_usd || 4.8e9) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Forward Offtake: ${((neodymiumSummary?.allocated_forward_offtake_usd || 1.92e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-orange-400" /> Total Physical Stock
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {(neodymiumSummary?.total_stock_ndfeb_metric_tons ?? 12000).toLocaleString()} Tons
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Dy/Tb Heavy Fraction: {neodymiumSummary?.dysprosium_terbium_heavy_fraction_pct ?? 14.5}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-yellow-400" /> Participating OEMs
              </span>
              <p className="text-2xl font-black text-yellow-300 font-mono">
                {neodymiumSummary?.participating_turbine_defense_oems ?? 28} Defense &amp; Wind OEMs
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {neodymiumSummary?.licensed_strategic_vaults ?? 4} Sovereign Freeports
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Magnetic Coercivity
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {neodymiumSummary?.coercivity_hcj_ka_per_m ?? 2400.0} kA/m
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Remanence Br: {neodymiumSummary?.remanence_br_tesla ?? 1.48} Tesla
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Scale className="w-4 h-4 text-amber-400" />
                Physical Permanent Magnet Depository Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {neodymiumVaults.length} Sintered NdFeB Custody Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Stock (Tons)</th>
                    <th className="pb-3 px-3">Magnet Grade</th>
                    <th className="pb-3 px-3">Offtake Coverage</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {neodymiumVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{(v.stock_metric_tons ?? 3000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{v.grade}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{v.offtake_coverage_pct ?? 80.0}%</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_standard}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
      {/* TAB 76: Neutrino Flux Deep-Earth Tomography & Subterranean Sensor Mesh */}
      {activeTab === "neutrino_flux_deep_earth_tomography" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  DIRECTIVE 76: NEUTRINO FLUX TOMOGRAPHY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {neutrinoPosture?.status ?? "NEUTRINO_MANTLE_INVERSION_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Eye className="w-5 h-5 text-purple-400" />
                Neutrino Flux Deep-Earth Tomography &amp; Subterranean Geoneutrino Sensor Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Ultra-deep kiloton linear alkylbenzene scintillation detector array mapping mantle density anomalies, core-mantle boundary perturbations, and detecting unannounced subterranean mass shifts at 12.5 km spatial resolution.
              </p>
            </div>

            <button
              type="button"
              data-testid="sweep-neutrino-tomography-btn"
              onClick={() => handleSweepNeutrinoTomography()}
              disabled={sweepingNeutrino}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-500 hover:to-indigo-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${sweepingNeutrino ? "animate-spin" : ""}`} />
              {sweepingNeutrino ? "Inverting Mantle Flux..." : "Sweep Geoneutrino Tomography"}
            </button>
          </div>

          {/* Receipt Banner */}
          {neutrinoReceipt && (
            <div
              data-testid="neutrino-tomography-receipt"
              className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Mantle Density Inversion Receipt: {neutrinoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Observatory: <span className="font-mono text-purple-300 font-bold">{neutrinoReceipt.obs_name}</span> | Target Layer: <span className="font-mono text-cyan-300 font-bold">{neutrinoReceipt.target_mantle_layer}</span> | Resolved Anomalies: <span className="font-mono text-amber-300 font-bold">{neutrinoReceipt.anomalies_resolved}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Inverse beta decay coincident signal filtered; geoneutrino flux verified at 4.2e6 /cm²·s with 99.98% background muon rejection.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30 whitespace-nowrap">
                {neutrinoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-purple-400" /> Target Scintillator Mass
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {(neutrinoPosture?.total_target_mass_kilotons ?? 150.0).toLocaleString()} kt
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Ultra-Pure Linear Alkylbenzene
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-cyan-400" /> Spatial Resolution
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {neutrinoPosture?.spatial_resolution_km ?? 12.5} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Threshold: {neutrinoPosture?.energy_threshold_mev ?? 1.8} MeV
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Geoneutrino Event Rate
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {neutrinoPosture?.detected_geoneutrino_events_per_day ?? 420.0} /day
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {neutrinoPosture?.active_deep_cavern_observatories ?? 8} Underground Facilities
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Mapped Mantle Anomalies
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {neutrinoPosture?.subterranean_density_anomalies_mapped ?? 34} Zones
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Core-Mantle Boundary D'' Layer
              </span>
            </div>
          </div>

          {/* Observatories Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Eye className="w-4 h-4 text-purple-400" />
                Deep Subterranean Kiloton Neutrino Observatories
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {neutrinoObservatories.length} Ultra-Shielded Physics Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Observatory ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Depth (m.w.e.)</th>
                    <th className="pb-3 px-3">Target Mass</th>
                    <th className="pb-3 px-3">Muon Rejection</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {neutrinoObservatories.map((o) => (
                    <tr key={o.obs_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{o.obs_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{o.name}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{o.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(o.depth_mwe ?? 3000).toLocaleString()} mwe</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{o.scintillator_mass_kt ?? 30.0} kt</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{o.background_rejection_pct ?? 99.98}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                          {o.status}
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
      {/* TAB 77: Equatorial Carbon Nanotube Orbital Space Elevator Tether */}
      {activeTab === "orbital_kinetic_space_elevator_tether" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-sky-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                  DIRECTIVE 77: ORBITAL SPACE ELEVATOR
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {elevatorTelemetry?.status ?? "TETHER_DYNAMIC_TENSION_STABLE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-sky-400" />
                Equatorial Carbon Nanotube Orbital Elevator Tether &amp; High-Tensile Space Logistics HyperLoop
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                36,000 km continuous carbon nanotube-boron nitride composite tether dynamically anchored to an equatorial mobile ocean platform, hoisting 500 tons of orbital payload per day at 99.2% cost reduction over rocketry.
              </p>
            </div>

            <button
              type="button"
              data-testid="hoist-elevator-climber-btn"
              onClick={() => handleHoistElevatorPayload()}
              disabled={hoistingElevator}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${hoistingElevator ? "animate-spin" : ""}`} />
              {hoistingElevator ? "Accelerating MagLev Climber..." : "Hoist Orbital Space Payload"}
            </button>
          </div>

          {/* Receipt Banner */}
          {elevatorReceipt && (
            <div
              data-testid="elevator-hoist-receipt"
              className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Orbital Space Elevator Hoist Receipt: {elevatorReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Climber: <span className="font-mono text-sky-300 font-bold">{elevatorReceipt.climber_name}</span> | Payload Mass: <span className="font-mono text-emerald-300 font-bold">{elevatorReceipt.payload_metric_tons} Tons</span> | Destination: <span className="font-mono text-cyan-300 font-bold">{elevatorReceipt.orbital_destination}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Free-electron laser wireless power beaming locked; MagLev ascent efficiency verified at 99.2% over conventional launch.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                {elevatorReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-sky-400" /> Tether Continuous Length
              </span>
              <p className="text-2xl font-black text-sky-300 font-mono">
                {(elevatorTelemetry?.tether_length_km ?? 36000).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Tensile Strength: {elevatorTelemetry?.tensile_strength_gigapascals ?? 130.0} GPa
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-cyan-400" /> Daily Hoist Throughput
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {elevatorTelemetry?.payload_capacity_tons_per_day ?? 500.0} t/day
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Cost Reduction: {elevatorTelemetry?.cost_reduction_over_rocketry_pct ?? 99.2}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Climber Cruise Speed
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {elevatorTelemetry?.climber_cruise_speed_kmh ?? 450.0} km/h
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {elevatorTelemetry?.active_climber_carriages ?? 6} Active Carriages
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Apex Counterweight
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {(elevatorTelemetry?.geostationary_counterweight_mass_kt ?? 1500.0).toLocaleString()} kt
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Captured Asteroid Tether Anchor
              </span>
            </div>
          </div>

          {/* Climbers Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-sky-400" />
                Active MagLev Space Elevator Climbers
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {elevatorClimbers.length} Superconducting MagLev Transits
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Climber ID</th>
                    <th className="pb-3 px-3">Carriage Name</th>
                    <th className="pb-3 px-3">Current Altitude</th>
                    <th className="pb-3 px-3">Payload Mass</th>
                    <th className="pb-3 px-3">Power Mode</th>
                    <th className="pb-3 px-3">Ascent Velocity</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {elevatorClimbers.map((c) => (
                    <tr key={c.climber_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.climber_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-sky-300 font-bold">{(c.altitude_km ?? 10000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.payload_tons ?? 85.0} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{c.power_transmission}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.velocity_kmh ?? 450.0} km/h</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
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
      {/* TAB 78: Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository */}
      {activeTab === "sovereign_cobalt_nickel_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-blue-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-blue-500/20 text-blue-300 border border-blue-500/30">
                  DIRECTIVE 78: STRATEGIC COBALT-NICKEL DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {noduleSummary?.status ?? "SEABED_NODULE_CRITICAL_MINERALS_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Anchor className="w-5 h-5 text-blue-400" />
                Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository &amp; Forward Smelting Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional custody warehouse network holding 40,000 metric tons of battery-grade cobalt and Class 1 nickel extracted under ISA exploration regulations, clearing $3.2B USD in physical forward hedging for EV battery cell gigafactories.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-cobalt-nickel-btn"
              onClick={() => handleSettleCobaltNickelHedging()}
              disabled={settlingNoduleHedging}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-blue-600 to-indigo-700 hover:from-blue-500 hover:to-indigo-600 text-white shadow-lg shadow-blue-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingNoduleHedging ? "animate-spin" : ""}`} />
              {settlingNoduleHedging ? "Clearing Minerals Forward..." : "Settle Cobalt-Nickel Hedging"}
            </button>
          </div>

          {/* Receipt Banner */}
          {noduleReceipt && (
            <div
              data-testid="cobalt-nickel-settle-receipt"
              className="p-4 rounded-xl bg-blue-950/30 border border-blue-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-blue-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Polymetallic Nodule Hedging Settlement Receipt: {noduleReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Vault: <span className="font-mono text-blue-300 font-bold">{noduleReceipt.vault_name}</span> | Settlement Notional: <span className="font-mono text-emerald-300 font-bold">${(noduleReceipt.settlement_usd ?? 65000000).toLocaleString()} USD</span> | Cobalt: <span className="font-mono text-cyan-300 font-bold">{noduleReceipt.cobalt_tons_allocated ?? 75.0} t</span> | Nickel: <span className="font-mono text-amber-300 font-bold">{noduleReceipt.nickel_tons_allocated ?? 325.0} t</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    ISA environmental chain of custody attested; hydrometallurgical refining readiness verified for Class 1 sulfate production.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-blue-500/20 text-blue-300 border border-blue-500/30 whitespace-nowrap">
                {noduleReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-blue-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                ${((noduleSummary?.depository_valuation_usd || 3.2e9) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((noduleSummary?.cleared_hedging_volume_usd || 1.28e9) / 1e9).toFixed(2)}B USD
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Anchor className="w-3.5 h-3.5 text-cyan-400" /> Total Critical Metals
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(noduleSummary?.total_stock_cobalt_nickel_tons ?? 40000).toLocaleString()} Tons
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Nickel: {(noduleSummary?.nickel_class1_metric_tons ?? 31500).toLocaleString()} t | Cobalt: {(noduleSummary?.cobalt_metric_tons ?? 8500).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-indigo-400" /> Participating Gigafactories
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {noduleSummary?.participating_battery_gigafactories ?? 22} Battery Plants
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Clarion-Clipperton Zone (CCZ)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Average Combined Ore Grade
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {noduleSummary?.average_ore_grade_combined_pct ?? 3.25}% Ni+Co
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                ISA Environmental Traceability Certified
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Anchor className="w-4 h-4 text-blue-400" />
                Deep-Sea Polymetallic Nodule Custody Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {noduleVaults.length} Strategic Smelting Terminals
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Cobalt Stock</th>
                    <th className="pb-3 px-3">Nickel Stock</th>
                    <th className="pb-3 px-3">Smelting Readiness</th>
                    <th className="pb-3 px-3">Audit Protocol</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {noduleVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-blue-300 font-sans text-[11px] font-bold">{v.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.cobalt_tons ?? 2000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(v.nickel_tons ?? 8000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.smelting_readiness}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.audit_standard}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-blue-500/10 text-blue-400 border border-blue-500/30">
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
      {/* TAB 79: Photonic Topological Insulator Backscattering-Immune QKD Mesh */}
      {activeTab === "photonic_topological_insulator_qkd" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 79: TOPOLOGICAL PHOTONIC QKD
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {topoPosture?.status ?? "TOPOLOGICAL_EDGE_QKD_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Key className="w-5 h-5 text-emerald-400" />
                Photonic Topological Insulator Backscattering-Immune Quantum Key Distribution Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Silicon-on-insulator chiral edge-state optical waveguide fabric immune to sharp corner backscattering and structural impurities, routing 40.0 Gbps quantum cryptographic keys across metropolitan financial clusters.
              </p>
            </div>

            <button
              type="button"
              data-testid="route-topological-key-btn"
              onClick={() => handleRouteTopologicalKey()}
              disabled={routingTopoKey}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${routingTopoKey ? "animate-spin" : ""}`} />
              {routingTopoKey ? "Routing Chiral Photons..." : "Route Topological Quantum Key"}
            </button>
          </div>

          {/* Receipt Banner */}
          {topoReceipt && (
            <div
              data-testid="topological-qkd-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Topological Key Routing Receipt: {topoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Waveguide: <span className="font-mono text-emerald-300 font-bold">{topoReceipt.waveguide_name}</span> | Key Volume: <span className="font-mono text-cyan-300 font-bold">{topoReceipt.allocated_key_volume_gb} GB</span> | QBER: <span className="font-mono text-teal-300 font-bold">{topoReceipt.qber_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Chiral edge mode confirmed; zero backscattering reflection over 120° sharp bends; quantum entropy distributed to tier-1 settlement vault.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {topoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-emerald-400" /> Aggregate Key Rate
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {topoPosture?.aggregate_secret_key_rate_gbps ?? 40.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {topoPosture?.photonic_platform ?? "Silicon-on-Insulator Photonic Crystal"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Backscattering Suppression
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {topoPosture?.backscattering_suppression_db ?? -68.4} dB
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Invariant: {topoPosture?.topological_invariants ?? "Chern Number C=1 Edge State"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-teal-400" /> Quantum Bit Error Rate
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {topoPosture?.quantum_bit_error_rate_pct ?? 0.82}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Telecom C-Band: {topoPosture?.optical_fiber_wavelength_nm ?? 1550.0} nm
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-purple-400" /> Active Waveguide Nodes
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {topoPosture?.active_topological_waveguide_nodes ?? 64} Nodes
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Zero Reflection at Sharp Bends
              </span>
            </div>
          </div>

          {/* Waveguides Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Key className="w-4 h-4 text-emerald-400" />
                Metropolitan Topological Waveguide Optical Links
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {topoWaveguides.length} Inter-City Chiral Channels
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Waveguide ID</th>
                    <th className="pb-3 px-3">Route Name</th>
                    <th className="pb-3 px-3">Metropolitan Corridor</th>
                    <th className="pb-3 px-3">Length</th>
                    <th className="pb-3 px-3">Key Rate</th>
                    <th className="pb-3 px-3">Edge Mode</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {topoWaveguides.map((w) => (
                    <tr key={w.waveguide_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{w.waveguide_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{w.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{w.metropolitan_route}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{w.length_km} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{w.secret_key_rate_gbps} Gbps</td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[10px] font-bold">{w.backscattering_immunity}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {w.status}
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
      {/* TAB 80: Stratospheric Aerosol Injection Albedo Modification & Climate Risk Hypergrid */}
      {activeTab === "stratospheric_aerosol_albedo_hypergrid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 80: STRATOSPHERIC ALBEDO HYPERGRID
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {albedoTelemetry?.status ?? "STRATOSPHERIC_DISPERSAL_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-amber-400" />
                Autonomous Stratospheric Aerosol Injection Albedo Modification &amp; Climate Risk Platform
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-altitude solar-electric drone fleet dispersing sub-micron engineered calcite (CaCO3) aerosols at 22.0 km altitude, neutralizing -1.45 W/m² of radiative forcing with zero stratospheric ozone depletion.
              </p>
            </div>

            <button
              type="button"
              data-testid="disperse-calcite-aerosol-btn"
              onClick={() => handleDisperseCalciteAerosol()}
              disabled={dispersingCalcite}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispersingCalcite ? "animate-spin" : ""}`} />
              {dispersingCalcite ? "Dispersing Sub-Micron Aerosol..." : "Disperse Calcite Aerosol"}
            </button>
          </div>

          {/* Receipt Banner */}
          {albedoReceipt && (
            <div
              data-testid="aerosol-disperse-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Calcite Aerosol Dispersal Receipt: {albedoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Fleet: <span className="font-mono text-amber-300 font-bold">{albedoReceipt.fleet_name}</span> | Dispersed Calcite: <span className="font-mono text-cyan-300 font-bold">{albedoReceipt.dispersed_calcite_tons} t</span> | Radiative Forcing Reduction: <span className="font-mono text-emerald-300 font-bold">-{albedoReceipt.forcing_reduction_mw_per_m2} mW/m²</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Electrostatic aerosolization verified; sub-micron particles distributed into lower stratosphere without halogen catalytic ozone activation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {albedoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Radiative Cooling Forcing
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                -{albedoTelemetry?.global_cooling_forcing_mw_per_m2 ?? 1450.0} mW/m²
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Equates to -1.45 W/m² Net Albedo Flux
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-cyan-400" /> Cruising Injection Altitude
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {albedoTelemetry?.injection_altitude_km ?? 22.0} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Stratospheric Residence: {albedoTelemetry?.stratospheric_residence_time_months ?? 14.5} mo
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Ozone Depletion (ODP)
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {albedoTelemetry?.ozone_depletion_potential_odp ?? 0.0} ODP
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Material: {albedoTelemetry?.injection_material ?? "Engineered Calcite (CaCO3)"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-orange-400" /> Active High-Altitude Drones
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {albedoTelemetry?.active_stratospheric_uas_drones ?? 48} Wings
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Annual Rate: {albedoTelemetry?.annual_calcite_injection_megatons ?? 2.4} Mt/yr
              </span>
            </div>
          </div>

          {/* Fleet Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-amber-400" />
                Stratospheric Autonomous Drone Fleets
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {albedoFleets.length} High-Altitude Aerosol Wings
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Fleet ID</th>
                    <th className="pb-3 px-3">Wing Name</th>
                    <th className="pb-3 px-3">Stratospheric Station</th>
                    <th className="pb-3 px-3">Altitude</th>
                    <th className="pb-3 px-3">Aerosol Payload</th>
                    <th className="pb-3 px-3">Dispersal System</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {albedoFleets.map((f) => (
                    <tr key={f.fleet_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{f.fleet_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{f.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{f.stratospheric_station}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{f.cruising_altitude_km} km</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{f.aerosol_payload_tons} t</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{f.dispersion_nozzle_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
      {/* TAB 81: Sovereign Platinum-Group Green Hydrogen Catalyst Depository & Electrolyzer Hedging */}
      {activeTab === "sovereign_platinum_iridium_depository" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  DIRECTIVE 81: PLATINUM-GROUP CATALYST DEPOSITORY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {pgmSummary?.status ?? "GREEN_HYDROGEN_CATALYST_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Award className="w-5 h-5 text-purple-400" />
                Sovereign Platinum-Group Green Hydrogen Catalyst Depository &amp; Electrolyzer Hedging Facility
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Physical custodial reserve holding 15,000 oz Iridium and 65,000 oz Platinum backing $3.6B USD in proton exchange membrane (PEM) electrolyzer catalyst forward offtake commitments.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-catalyst-hedging-btn"
              onClick={() => handleSettleCatalystHedging()}
              disabled={settlingCatalyst}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-purple-600 to-pink-700 hover:from-purple-500 hover:to-pink-600 text-white shadow-lg shadow-purple-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingCatalyst ? "animate-spin" : ""}`} />
              {settlingCatalyst ? "Allocating PGM Bars..." : "Settle Catalyst Hedging Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {pgmReceipt && (
            <div
              data-testid="catalyst-settle-receipt"
              className="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-purple-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Catalyst Forward Settlement Receipt: {pgmReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Depository Vault: <span className="font-mono text-purple-300 font-bold">{pgmReceipt.vault_name}</span> | Allocated: <span className="font-mono text-cyan-300 font-bold">{pgmReceipt.iridium_oz_allocated} oz Ir</span> + <span className="font-mono text-amber-300 font-bold">{pgmReceipt.platinum_oz_allocated} oz Pt</span> | Cleared: <span className="font-mono text-emerald-300 font-bold">${(pgmReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    99.99% high-purity catalytic sponge &amp; ingot assigned; guaranteed physical supply hedging 1.2 GW of gigawatt-scale PEM electrolyzer cell stacks.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30 whitespace-nowrap">
                {pgmReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-purple-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                ${((pgmSummary?.depository_valuation_usd ?? 3600000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((pgmSummary?.cleared_pem_electrolyzer_hedging_usd ?? 1440000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Award className="w-3.5 h-3.5 text-cyan-400" /> Physical Iridium Reserve
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(pgmSummary?.total_iridium_troy_oz ?? 15000).toLocaleString()} oz
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Purity: {pgmSummary?.iridium_purity_pct ?? 99.99}% (9999 Pure)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> Physical Platinum Reserve
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {(pgmSummary?.total_platinum_troy_oz ?? 65000).toLocaleString()} oz
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Purity: {pgmSummary?.platinum_purity_pct ?? 99.995}% Fine Bullion
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-pink-400" /> Supported Green H2 Capacity
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {pgmSummary?.supported_green_h2_capacity_gw ?? 24.5} GW
              </p>
              <span className="text-[10px] text-purple-400 font-mono">
                {pgmSummary?.participating_electrolyzer_giga_grids ?? 18} Participating Giga-Grids
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Award className="w-4 h-4 text-purple-400" />
                Sovereign High-Security PGM Precious Metals Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {pgmVaults.length} Inspected Custodial Facilities
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Iridium Reserve</th>
                    <th className="pb-3 px-3">Platinum Reserve</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Hedged Capacity</th>
                    <th className="pb-3 px-3 text-right">Custodial Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {pgmVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.vault_name}</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[11px] font-bold">{v.jurisdiction}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.iridium_reserve_troy_oz ?? 5000).toLocaleString()} oz</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(v.platinum_reserve_troy_oz ?? 20000).toLocaleString()} oz</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((v.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{v.hedged_electrolyzer_gw} GW</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-500/10 text-purple-400 border border-purple-500/30">
                          {v.allocated_status}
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
      {/* TAB 82: High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter */}
      {activeTab === "hfgw_gravitational_wave_cryptographic_perimeter" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                  DIRECTIVE 82: HFGW CRYPTOGRAPHIC PERIMETER
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {hfgwPosture?.status ?? "RELATIVISTIC_SPACETIME_BEACON_SYNCHRONIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-indigo-400" />
                High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter &amp; Relativistic Spacetime Beacon
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Gigahertz-frequency microwave cavity interferometer network generating spacetime strain perturbation keys (h = 1.2e-31) immune to electromagnetic shielding, Faraday attenuation, and interstellar noise.
              </p>
            </div>

            <button
              type="button"
              data-testid="generate-spacetime-beacon-btn"
              onClick={() => handleGenerateSpacetimeBeacon()}
              disabled={emittingBeacon}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-600 to-purple-700 hover:from-indigo-500 hover:to-purple-600 text-white shadow-lg shadow-indigo-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${emittingBeacon ? "animate-spin" : ""}`} />
              {emittingBeacon ? "Modulating Spacetime Metric..." : "Emit Spacetime Cryptographic Beacon"}
            </button>
          </div>

          {/* Receipt Banner */}
          {hfgwReceipt && (
            <div
              data-testid="hfgw-beacon-receipt"
              className="p-4 rounded-xl bg-indigo-950/30 border border-indigo-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-indigo-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Spacetime Beacon Receipt: {hfgwReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Cavity Node: <span className="font-mono text-indigo-300 font-bold">{hfgwReceipt.node_name}</span> | Beacon Entropy: <span className="font-mono text-cyan-300 font-bold">{hfgwReceipt.beacon_entropy_bits} bits</span> | Metric Hash: <span className="font-mono text-emerald-300 font-bold">{hfgwReceipt.spacetime_metric_hash.slice(0, 18)}...</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Spacetime strain modulation confirmed; 100% penetration across underground Faraday shields; relativistic entropy broadcast across global nodes.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 whitespace-nowrap">
                {hfgwReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-indigo-400" /> Aggregate Beacon Entropy
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {hfgwPosture?.aggregate_beacon_entropy_gbps ?? 65.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Frequency: {hfgwPosture?.operating_frequency_ghz ?? 2.45} GHz Microwave Cavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Spacetime Strain Sensitivity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                h = 1.2e-31
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Superconducting Levitated Nanospheres
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Lock className="w-3.5 h-3.5 text-purple-400" /> EM Shielding Penetration
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {hfgwPosture?.electromagnetic_shielding_penetration_pct ?? 100.0}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Curvature Jitter: 4.1e-18 rad
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-pink-400" /> Active Cavity Nodes
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {hfgwPosture?.active_cavity_nodes ?? 16} Facilities
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Global Relativistic Mesh
              </span>
            </div>
          </div>

          {/* Interferometers Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-indigo-400" />
                Underground Resonant Microwave Cavity Interferometers
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {hfgwInterferometers.length} Synchronized Nodes
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Length</th>
                    <th className="pb-3 px-3">Frequency</th>
                    <th className="pb-3 px-3">Quality Factor (Q)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {hfgwInterferometers.map((i) => (
                    <tr key={i.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{i.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{i.name}</td>
                      <td className="py-3 px-3 text-indigo-300 font-sans text-[11px] font-bold">{i.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{i.cavity_length_meters} m</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{i.resonance_frequency_ghz} GHz</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{(i.q_factor ?? 4.8e10).toExponential(1)}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                          {i.status}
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
      {/* TAB 83: Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid */}
      {activeTab === "hypersonic_waverider_logistics_hypergrid" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-rose-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-rose-500/20 text-rose-300 border border-rose-500/30">
                  DIRECTIVE 83: HYPERSONIC WAVERIDER HYPER-GRID
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {waveriderTelemetry?.status ?? "SUB_ORBITAL_CORRIDORS_CLEAR"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Send className="w-5 h-5 text-rose-400" />
                Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Mach 14.2 scramjet wave-riding sub-orbital autonomous shuttle fleet cruising at 42.0 km altitude, delivering mission-critical quantum ASICs and emergency materials anywhere on Earth in under 45 minutes.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-waverider-flight-btn"
              onClick={() => handleDispatchHypersonicFlight()}
              disabled={dispatchingFlight}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-orange-700 hover:from-rose-500 hover:to-orange-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingFlight ? "animate-spin" : ""}`} />
              {dispatchingFlight ? "Launching Scramjet WaveRider..." : "Dispatch Hypersonic Flight"}
            </button>
          </div>

          {/* Receipt Banner */}
          {waveriderReceipt && (
            <div
              data-testid="waverider-flight-receipt"
              className="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-rose-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Hypersonic Flight Dispatch Receipt: {waveriderReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Corridor: <span className="font-mono text-rose-300 font-bold">{waveriderReceipt.corridor_name}</span> | Airframe: <span className="font-mono text-amber-300 font-bold">{waveriderReceipt.airframe_name}</span> | Velocity: <span className="font-mono text-cyan-300 font-bold">Mach {waveriderReceipt.mach_velocity}</span> | ETA: <span className="font-mono text-emerald-300 font-bold">{waveriderReceipt.flight_time_minutes} min</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Scramjet ignition nominal; compression lift boundary layer stabilized; sub-orbital trajectory locked to spaceport glidepath.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30 whitespace-nowrap">
                {waveriderReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Crosshair className="w-3.5 h-3.5 text-rose-400" /> Cruising Speed
              </span>
              <p className="text-2xl font-black text-rose-300 font-mono">
                Mach {waveriderTelemetry?.cruising_speed_mach ?? 14.2}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                ~17,400 km/h Sub-Orbital Cruise
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-cyan-400" /> Max Global Transit
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {waveriderTelemetry?.max_point_to_point_transit_minutes ?? 42.5} min
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Any Continental Point &lt; 45m
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Re-entry Success Rate
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {waveriderTelemetry?.successful_orbital_reentry_rate_pct ?? 100.0}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Thermal Shield: ZrB2-SiC Ultra-High Temp
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Send className="w-3.5 h-3.5 text-emerald-400" /> Active WaveRider Fleet
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {waveriderTelemetry?.active_waverider_airframes ?? 24} Airframes
              </p>
              <span className="text-[10px] text-rose-400 font-mono">
                Daily Capacity: {waveriderTelemetry?.daily_payload_capacity_metric_tons ?? 380.0} t/day
              </span>
            </div>
          </div>

          {/* Corridors Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Send className="w-4 h-4 text-rose-400" />
                Sub-Orbital WaveRider Point-to-Point Hyper-Corridors
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {waveriderCorridors.length} Verified Flight Trajectories
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Corridor ID</th>
                    <th className="pb-3 px-3">Corridor Name</th>
                    <th className="pb-3 px-3">Origin</th>
                    <th className="pb-3 px-3">Destination</th>
                    <th className="pb-3 px-3">Distance</th>
                    <th className="pb-3 px-3">Flight Time</th>
                    <th className="pb-3 px-3">Airframe</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {waveriderCorridors.map((c) => (
                    <tr key={c.corridor_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.corridor_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px] font-bold">{c.origin}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{c.destination}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(c.distance_km ?? 10000).toLocaleString()} km</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.flight_time_minutes} min</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[10px] font-bold">{c.assigned_airframe}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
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
      {/* TAB 84: Sovereign Lunar Volatile & Polar Ice Forward Hydration Syndicate */}
      {activeTab === "sovereign_lunar_ice_hydration_syndicate" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                  DIRECTIVE 84: LUNAR ICE HYDRATION SYNDICATE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {lunarIceSummary?.status ?? "POLAR_VOLATILE_CUSTODY_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Waves className="w-5 h-5 text-cyan-400" />
                Sovereign Lunar Volatile &amp; Polar Ice Forward Hydration Syndicate &amp; Propellant Depository
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Shackleton Crater Permanently Shadowed Region custodial ice reserve holding 85,000 metric tons of extracted volatile ice, underwriting $4.85B USD in orbital hydration liquidity and deep-space cryogenic propellant forward contracts.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-lunar-hydration-btn"
              onClick={() => handleSettleLunarHydrationForward()}
              disabled={settlingHydration}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-teal-700 hover:from-cyan-500 hover:to-teal-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingHydration ? "animate-spin" : ""}`} />
              {settlingHydration ? "Allocating Polar Volatiles..." : "Settle Lunar Hydration Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {lunarIceReceipt && (
            <div
              data-testid="lunar-ice-settle-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Lunar Hydration Forward Settlement Receipt: {lunarIceReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Reserve Silo: <span className="font-mono text-cyan-300 font-bold">{lunarIceReceipt.reserve_name}</span> | Allocated Ice: <span className="font-mono text-amber-300 font-bold">{lunarIceReceipt.water_ice_metric_tons_allocated} t</span> | Equivalent LH2: <span className="font-mono text-emerald-300 font-bold">{lunarIceReceipt.equivalent_lh2_tons} t</span> | Cleared: <span className="font-mono text-purple-300 font-bold">${(lunarIceReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Cryogenic containment verified at 38 Kelvin; physical custody assigned to orbital gateway propellant transfer manifold.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {lunarIceReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-cyan-400" /> Syndicate Valuation
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                ${((lunarIceSummary?.syndicate_valuation_usd ?? 4850000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((lunarIceSummary?.cleared_orbital_hydration_hedging_usd ?? 1920000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Waves className="w-3.5 h-3.5 text-teal-400" /> Extracted Polar Ice
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {(lunarIceSummary?.total_extracted_polar_ice_metric_tons ?? 85000).toLocaleString()} t
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Ice Purity: {lunarIceSummary?.ice_purity_pct ?? 99.85}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-pink-400" /> Cryogenic LH2 Propellant
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {(lunarIceSummary?.electrolyzed_propellant_reserve_lh2_tons ?? 9444).toLocaleString()} t
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                LOX Reserve: {(lunarIceSummary?.electrolyzed_propellant_reserve_lox_tons ?? 75556).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-indigo-400" /> Supported Deep Space Missions
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {lunarIceSummary?.supported_deep_space_missions ?? 36} Missions
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                {lunarIceSummary?.participating_lunar_orbital_gateways ?? 14} Orbital Gateways
              </span>
            </div>
          </div>

          {/* Reserves Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Waves className="w-4 h-4 text-cyan-400" />
                Shackleton &amp; South Pole Cryogenic Ice Silos
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {lunarIceReserves.length} PSR Mining Depots
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Reserve ID</th>
                    <th className="pb-3 px-3">Silo Name</th>
                    <th className="pb-3 px-3">Lunar Coordinates</th>
                    <th className="pb-3 px-3">Extracted Ice</th>
                    <th className="pb-3 px-3">Stored LH2</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Temp (K)</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {lunarIceReserves.map((r) => (
                    <tr key={r.reserve_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{r.reserve_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{r.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{r.location}</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{(r.extracted_water_ice_tons ?? 10000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(r.stored_lh2_tons ?? 1000).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((r.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{r.cryo_containment_temp_kelvin} K</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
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
      {/* TAB 85: Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh */}
      {activeTab === "antimatter_graser_directed_energy_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-red-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-red-500/20 text-red-300 border border-red-500/30">
                  DIRECTIVE 85: ANTIMATTER GRASER DEFENSE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {graserPosture?.status ?? "GAMMA_RAY_LASER_PERIMETER_ARMED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Crosshair className="w-5 h-5 text-red-400" />
                Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh &amp; Relativistic Interceptor
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Positronium Bose-Einstein Condensate annihilation producing coherent 511 keV monochromatic gamma-ray pulses at 145 Terawatts peak power, vaporizing hypersonic, orbital, and ballistic threats at light-speed over 12,500 km range.
              </p>
            </div>

            <button
              type="button"
              data-testid="fire-graser-pulse-btn"
              onClick={() => handleFireGraserPulse()}
              disabled={firingGraser}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-500 hover:to-rose-600 text-white shadow-lg shadow-red-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${firingGraser ? "animate-spin" : ""}`} />
              {firingGraser ? "Annihilating Positrons..." : "Fire Coherent Graser Pulse"}
            </button>
          </div>

          {/* Receipt Banner */}
          {graserReceipt && (
            <div
              data-testid="graser-pulse-receipt"
              className="p-4 rounded-xl bg-red-950/30 border border-red-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-red-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Graser Pulse Fire Receipt: {graserReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Defense Station: <span className="font-mono text-red-300 font-bold">{graserReceipt.emitter_name}</span> | Energy: <span className="font-mono text-cyan-300 font-bold">{graserReceipt.photon_energy_kev} keV</span> | Energy Yield: <span className="font-mono text-amber-300 font-bold">{graserReceipt.coherent_511kev_megajoules} MJ</span> | Target Status: <span className="font-mono text-emerald-300 font-bold">{graserReceipt.target_ablation_status}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Relativistic Bragg crystal reflection verified; sub-picosecond gamma burst delivered with zero atmospheric blooming.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-red-500/20 text-red-300 border border-red-500/30 whitespace-nowrap">
                {graserReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-red-400" /> Pulse Peak Power
              </span>
              <p className="text-2xl font-black text-red-300 font-mono">
                {graserPosture?.pulse_peak_power_terawatts ?? 145.0} TW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Photon Energy: {graserPosture?.photon_energy_kev ?? 511.0} keV Annihilation
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Crosshair className="w-3.5 h-3.5 text-cyan-400" /> Effective Range
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(graserPosture?.effective_range_km ?? 12500).toLocaleString()} km
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Atmospheric Bloom Suppression: {graserPosture?.atmospheric_penetration_bloom_suppression_pct ?? 99.4}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> Tracking Jitter
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {graserPosture?.targeting_tracking_jitter_microrad ?? 0.08} μrad
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Relativistic Bragg Crystal Cavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-purple-400" /> Active Graser Turrets
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {graserPosture?.active_graser_turrets ?? 12} Turrets
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Global High-Altitude Mountain Rings
              </span>
            </div>
          </div>

          {/* Emitters Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Crosshair className="w-4 h-4 text-red-400" />
                High-Altitude Antimatter Annihilation Graser Stations
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {graserEmitters.length} Fortified Surface Stations
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Emitter ID</th>
                    <th className="pb-3 px-3">Station Name</th>
                    <th className="pb-3 px-3">Location &amp; Altitude</th>
                    <th className="pb-3 px-3">Positron Mass</th>
                    <th className="pb-3 px-3">Flux Density</th>
                    <th className="pb-3 px-3">Resonator Optics</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {graserEmitters.map((e) => (
                    <tr key={e.emitter_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{e.emitter_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{e.name}</td>
                      <td className="py-3 px-3 text-red-300 font-sans text-[11px] font-bold">{e.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{e.storage_capacity_nanograms_positrons} ng</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{(e.coherent_flux_density_w_cm2 ?? 4.2e14).toExponential(1)} W/cm²</td>
                      <td className="py-3 px-3 text-purple-300 font-sans text-[10px] font-bold">{e.optical_cavity_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-red-500/10 text-red-400 border border-red-500/30">
                          {e.status}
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
      {/* TAB 86: Terrestrial-to-Orbital Laser Thermal Propulsion Highway */}
      {activeTab === "laser_thermal_propulsion_highway" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 86: LASER PROPULSION HIGHWAY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {laserPropulsionTelemetry?.status ?? "BEAM_POWERED_ORBITAL_LAUNCH_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <SunMedium className="w-5 h-5 text-amber-400" />
                Terrestrial-to-Orbital Laser Thermal Propulsion Highway &amp; Beamed Energy Launcher
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Multi-gigawatt phased fiber array coherent beam combination (CBC) beaming 8.5 GW of continuous infrared propulsion energy to hydrogen thermal rocket engines, achieving 1,250s Isp at $45/kg payload launch economics to LEO.
              </p>
            </div>

            <button
              type="button"
              data-testid="beam-laser-propulsion-btn"
              onClick={() => handleBeamLaserPropulsion()}
              disabled={beamingLaser}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${beamingLaser ? "animate-spin" : ""}`} />
              {beamingLaser ? "Beaming 8.5 GW Energy..." : "Beam Laser Propulsion Launch"}
            </button>
          </div>

          {/* Receipt Banner */}
          {laserReceipt && (
            <div
              data-testid="laser-propulsion-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Laser Propulsion Beaming Receipt: {laserReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Array Terminal: <span className="font-mono text-amber-300 font-bold">{laserReceipt.array_name}</span> | Beamed Power: <span className="font-mono text-cyan-300 font-bold">{laserReceipt.beamed_power_gw} GW</span> | Payload: <span className="font-mono text-emerald-300 font-bold">{laserReceipt.payload_metric_tons} t</span> | Specific Impulse: <span className="font-mono text-pink-300 font-bold">{laserReceipt.specific_impulse_s} s</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Adaptive optics wavefront locked at Strehl ratio 0.94; thermal heat exchanger reached 2,800 K; clean orbital insertion verified.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {laserReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Aggregate Beamed Power
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {laserPropulsionTelemetry?.aggregate_beamed_power_gigawatts ?? 8.5} GW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Wavelength: {laserPropulsionTelemetry?.operating_wavelength_microns ?? 1.064} μm Fiber Laser
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-cyan-400" /> Specific Impulse (Isp)
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {laserPropulsionTelemetry?.launcher_specific_impulse_seconds ?? 1250.0} s
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Pure Hydrogen Reaction Mass (No LOX)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> LEO Launch Cost
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${laserPropulsionTelemetry?.payload_to_leo_cost_usd_per_kg ?? 45.0} /kg
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Strehl Ratio: {laserPropulsionTelemetry?.adaptive_optics_strehl_ratio ?? 0.94}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-indigo-400" /> Daily Launch Capacity
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {laserPropulsionTelemetry?.daily_orbital_launch_capacity_metric_tons ?? 520.0} t/day
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                {laserPropulsionTelemetry?.active_ground_phased_arrays ?? 16} Phased Optical Terminals
              </span>
            </div>
          </div>

          {/* Arrays Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <SunMedium className="w-4 h-4 text-amber-400" />
                Coherent Fiber Phased Laser Ascent Arrays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {laserArrays.length} High-Power Optical Terminals
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Array ID</th>
                    <th className="pb-3 px-3">Terminal Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Power</th>
                    <th className="pb-3 px-3">Elements</th>
                    <th className="pb-3 px-3">LEO Inclination</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {laserArrays.map((a) => (
                    <tr key={a.array_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{a.array_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{a.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{a.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{a.beamed_power_gw} GW</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(a.emitter_elements_count ?? 50000).toLocaleString()}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{a.target_leo_inclination_deg}°</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                          {a.status}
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
      {/* TAB 87: Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse */}
      {activeTab === "sovereign_asteroid_platinum_nickel_clearing" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                  DIRECTIVE 87: ASTEROID COMMODITY CLEARINGHOUSE
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {asteroidSummary?.status ?? "ORBITAL_METALLIC_OFFTAKE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Scale className="w-5 h-5 text-emerald-400" />
                Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse &amp; Assay Custody
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Custodial clearinghouse backing 450M metric tons of surveyed metallic M-type near-Earth asteroid cores, guaranteeing forward smelter offtake contracts for 2,800 tons of platinum-group metals and 32M tons of Class-1 nickel.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-asteroid-voucher-btn"
              onClick={() => handleSettleAsteroidVoucher()}
              disabled={settlingAsteroidVoucher}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingAsteroidVoucher ? "animate-spin" : ""}`} />
              {settlingAsteroidVoucher ? "Allocating Asteroid Core..." : "Settle Asteroid Offtake Voucher"}
            </button>
          </div>

          {/* Receipt Banner */}
          {asteroidReceipt && (
            <div
              data-testid="asteroid-voucher-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Asteroid Offtake Voucher Receipt: {asteroidReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Asteroid: <span className="font-mono text-emerald-300 font-bold">{asteroidReceipt.asteroid_name}</span> | Platinum Allocated: <span className="font-mono text-cyan-300 font-bold">{asteroidReceipt.platinum_tons_allocated} t</span> | Nickel Allocated: <span className="font-mono text-amber-300 font-bold">{(asteroidReceipt.nickel_tons_allocated).toLocaleString()} t</span> | Cleared: <span className="font-mono text-purple-300 font-bold">${(asteroidReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Spectral optical polarimetry verified; orbital mining concession rights assigned to orbital manufacturing consortium.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {asteroidReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Clearinghouse Valuation
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${((asteroidSummary?.clearinghouse_valuation_usd ?? 7200000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Offtake: ${((asteroidSummary?.cleared_forward_settlements_usd ?? 2850000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-cyan-400" /> Custodial Asteroid Mass
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(asteroidSummary?.total_custodial_asteroid_mass_million_tons ?? 450).toLocaleString()} Mt
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Platinum Assayed: {(asteroidSummary?.assayed_platinum_group_tons ?? 2800).toLocaleString()} t
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> High-Purity Nickel Reserve
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {((asteroidSummary?.assayed_high_purity_nickel_tons ?? 32000000) / 1e6).toFixed(1)} Mt
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Standard: SmassII-M Type Optical Polarimetry
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-purple-400" /> Participating Smelters
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {asteroidSummary?.participating_aerospace_smelters ?? 16} Smelters
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                {asteroidSummary?.active_orbital_assay_drones ?? 32} Autonomous Assay Drones
              </span>
            </div>
          </div>

          {/* Asteroids Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Scale className="w-4 h-4 text-emerald-400" />
                Custodial Metallic M-Type Near-Earth Asteroid Offtake Concessions
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {asteroids.length} Surveyed Orbital Assets
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Asteroid ID</th>
                    <th className="pb-3 px-3">Concession Name</th>
                    <th className="pb-3 px-3">Spectral Class</th>
                    <th className="pb-3 px-3">Semi-Major Axis</th>
                    <th className="pb-3 px-3">Platinum Yield</th>
                    <th className="pb-3 px-3">Nickel Yield</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {asteroids.map((ast) => (
                    <tr key={ast.asteroid_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ast.asteroid_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{ast.name}</td>
                      <td className="py-3 px-3 text-cyan-300 font-sans text-[11px] font-bold">{ast.spectral_class}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{ast.semi_major_axis_au} AU</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{(ast.platinum_reserve_tons ?? 500).toLocaleString()} t</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{ast.nickel_reserve_million_tons} Mt</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">${((ast.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ast.status}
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
      {/* TAB 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon */}
      {activeTab === "casimir_cavity_vacuum_entropy_beacon" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-violet-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                  DIRECTIVE 88: CASIMIR VACUUM ENTROPY
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {casimirPosture?.status ?? "ZERO_POINT_FLUCTUATION_HARVESTING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Lock className="w-5 h-5 text-violet-400" />
                Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon &amp; Zero-Point Entropy Generator
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Sub-10nm dynamic Casimir microcavity arrays harvesting quantum electrodynamic zero-point vacuum fluctuations at 120.0 Gbps entropy rate with 99.99999% quantum indeterminacy purity and 84.5 dB thermal noise suppression.
              </p>
            </div>

            <button
              type="button"
              data-testid="sample-casimir-entropy-btn"
              onClick={() => handleSampleCasimirEntropy()}
              disabled={samplingCasimir}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${samplingCasimir ? "animate-spin" : ""}`} />
              {samplingCasimir ? "Sampling Zero-Point Field..." : "Sample Quantum Vacuum Entropy"}
            </button>
          </div>

          {/* Receipt Banner */}
          {casimirReceipt && (
            <div
              data-testid="casimir-sample-receipt"
              className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Vacuum Entropy Sampling Receipt: {casimirReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Cavity Die: <span className="font-mono text-violet-300 font-bold">{casimirReceipt.cavity_name}</span> | Sampled Bits: <span className="font-mono text-cyan-300 font-bold">{casimirReceipt.entropy_bits_sampled} bits</span> | Negative Energy: <span className="font-mono text-pink-300 font-bold">{casimirReceipt.vacuum_negative_energy_density_j_m3} J/m³</span> | Hash: <span className="font-mono text-emerald-300 font-bold">{casimirReceipt.quantum_entropy_hash.slice(0, 18)}...</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    True quantum indeterminacy harvested from zero-point ground state; thermal noise filtered below -84 dB floor.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                {casimirReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-violet-400" /> Entropy Sampling Rate
              </span>
              <p className="text-2xl font-black text-violet-300 font-mono">
                {casimirPosture?.entropy_sampling_rate_gbps ?? 120.0} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Gap: {casimirPosture?.operating_gap_nanometers ?? 7.4} nm Microcavity
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Quantum Purity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {casimirPosture?.quantum_indeterminacy_purity_pct ?? 99.99999}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Thermal Suppression: {casimirPosture?.thermal_noise_suppression_db ?? 84.5} dB
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Lock className="w-3.5 h-3.5 text-pink-400" /> Negative Energy Density
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                -1.85e-6 J/m³
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Dynamic Casimir Graphene-Gold
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-indigo-400" /> Active Cavity Dies
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {casimirPosture?.active_microcavity_dies ?? 64} Micro-Dies
              </p>
              <span className="text-[10px] text-violet-400 font-mono">
                Sub-Kelvin Cryogenic Standards
              </span>
            </div>
          </div>

          {/* Cavities Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Lock className="w-4 h-4 text-violet-400" />
                Cryogenic Casimir Quantum Metrology Micro-Dies
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {casimirCavities.length} Calibrated Quantum Dies
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cavity ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3">Cavity Gap</th>
                    <th className="pb-3 px-3">Modulation Frequency</th>
                    <th className="pb-3 px-3">Entropy Rate</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {casimirCavities.map((c) => (
                    <tr key={c.cavity_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.cavity_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px] font-bold">{c.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.gap_nm} nm</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.modulation_frequency_ghz} GHz</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.entropy_rate_gbps} Gbps</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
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
      {/* TAB 89: Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh */}
      {activeTab === "planetary_artificial_magnetosphere_mesh" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-sky-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                  DIRECTIVE 89: PLANETARY MAGNETOSPHERE MESH
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {magnetosphereTelemetry?.status ?? "GEO_MAGNETIC_INDUCTION_STABILIZED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Globe className="w-5 h-5 text-sky-400" />
                Geo-Engineering Planetary Artificial Magnetosphere Superconducting Induction Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Equatorial and polar orbital high-Tc YBCO superconducting current rings at 1,250 km altitude generating 4.8e15 T·m³ magnetic dipole moment, deflecting 98.6% of solar wind ion flux and reducing planetary atmospheric stripping by 99.1%.
              </p>
            </div>

            <button
              type="button"
              data-testid="modulate-magnetosphere-field-btn"
              onClick={() => handleModulateMagnetosphereField()}
              disabled={modulatingMagnetosphere}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${modulatingMagnetosphere ? "animate-spin" : ""}`} />
              {modulatingMagnetosphere ? "Modulating Superconducting Loops..." : "Modulate Magnetosphere Field"}
            </button>
          </div>

          {/* Receipt Banner */}
          {magnetosphereReceipt && (
            <div
              data-testid="magnetosphere-modulation-receipt"
              className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Magnetosphere Induction Receipt: {magnetosphereReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Superconducting Coil: <span className="font-mono text-sky-300 font-bold">{magnetosphereReceipt.coil_name}</span> | Current Delta: <span className="font-mono text-cyan-300 font-bold">+{magnetosphereReceipt.current_delta_megaamps} MA</span> | Deflection Boundary: <span className="font-mono text-emerald-300 font-bold">{magnetosphereReceipt.deflection_boundary_km} km</span> | Solar Wind Pressure: <span className="font-mono text-amber-300 font-bold">{magnetosphereReceipt.solar_wind_pressure_npa} nPa</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Equatorial Lorentz deflection stabilized; bow shock stand-off boundary verified against Coronal Mass Ejection proton flux.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                {magnetosphereReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-sky-400" /> Magnetic Dipole Moment
              </span>
              <p className="text-2xl font-black text-sky-300 font-mono">
                4.8e15 T·m³
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Induction Altitude: {magnetosphereTelemetry?.orbital_induction_altitude_km ?? 1250.0} km
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Solar Wind Deflection
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {magnetosphereTelemetry?.deflected_solar_wind_flux_pct ?? 98.6}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Atmosphere Stripping Loss: -{magnetosphereTelemetry?.atmospheric_loss_rate_reduction_pct ?? 99.1}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-amber-400" /> Stored Magnetic Energy
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {magnetosphereTelemetry?.stored_magnetic_energy_terajoules ?? 850.0} TJ
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cryo Temp: {magnetosphereTelemetry?.cryogenic_cooling_temp_kelvin ?? 65.0} K (High-Tc YBCO)
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-indigo-400" /> Active Induction Nodes
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {magnetosphereTelemetry?.active_superconducting_loop_nodes ?? 24} Coils
              </p>
              <span className="text-[10px] text-sky-400 font-mono">
                Full Planetary Shell Coverage
              </span>
            </div>
          </div>

          {/* Coils Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Globe className="w-4 h-4 text-sky-400" />
                Orbital Superconducting Magnetosphere Coils
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {magnetosphereCoils.length} Superconducting Ring Nodes
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Coil ID</th>
                    <th className="pb-3 px-3">Ring Node Name</th>
                    <th className="pb-3 px-3">Orbital Plane</th>
                    <th className="pb-3 px-3">Current Capacity</th>
                    <th className="pb-3 px-3">B-Field</th>
                    <th className="pb-3 px-3">Cryo COP</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {magnetosphereCoils.map((c) => (
                    <tr key={c.coil_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{c.coil_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{c.name}</td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{c.orbital_plane}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.current_capacity_megaamps} MA</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{c.magnetic_field_strength_tesla} T</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{c.cryocooling_efficiency_cop}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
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
      {/* TAB 90: Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse */}
      {activeTab === "sovereign_fusion_fuel_clearinghouse" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/20 to-slate-900 border border-slate-800 shadow-xl">
            <div>
              <div className="flex items-center gap-2 mb-2">
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                  DIRECTIVE 90: FUSION FUEL CLEARINGHOUSE (MILESTONE)
                </span>
                <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                  {fusionSummary?.status ?? "BASEL_III_FUSION_RESERVE_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-amber-400" />
                Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Physical custodial depository securing 18,000 kg of purified Deuterium (99.995%) and 7,000 kg of Helium-3 (99.999%) valued at $6.80B USD, clearing 18,500 Petajoules in forward power offtake commitments across 22 global fusion giga-reactors.
              </p>
            </div>

            <button
              type="button"
              data-testid="settle-fusion-fuel-btn"
              onClick={() => handleSettleFusionFuelForward()}
              disabled={settlingFusionForward}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-orange-700 hover:from-amber-500 hover:to-orange-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${settlingFusionForward ? "animate-spin" : ""}`} />
              {settlingFusionForward ? "Allocating Cryogenic Fuel..." : "Settle Fusion Fuel Forward"}
            </button>
          </div>

          {/* Receipt Banner */}
          {fusionFuelReceipt && (
            <div
              data-testid="fusion-fuel-settle-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Fusion Fuel Settlement Receipt: {fusionFuelReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Custodial Vault: <span className="font-mono text-amber-300 font-bold">{fusionFuelReceipt.vault_name}</span> | Deuterium Allocated: <span className="font-mono text-cyan-300 font-bold">{fusionFuelReceipt.deuterium_kg_allocated} kg</span> | Helium-3 Allocated: <span className="font-mono text-pink-300 font-bold">{fusionFuelReceipt.helium3_kg_allocated} kg</span> | Cleared: <span className="font-mono text-emerald-300 font-bold">${(fusionFuelReceipt.settlement_usd / 1e6).toFixed(1)}M USD</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical cryogenic magnetic suspension confirmed; physical molecular assay validated under Basel III Extra-Planetary Sovereign Fuel Accord.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {fusionFuelReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Depository Valuation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((fusionSummary?.clearinghouse_valuation_usd ?? 6800000000) / 1e9).toFixed(2)}B USD
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Cleared Hedging: ${((fusionSummary?.cleared_power_purchase_hedging_usd ?? 2450000000) / 1e9).toFixed(2)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-cyan-400" /> Custodial Deuterium
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(fusionSummary?.total_custodial_deuterium_kg ?? 18000).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Purity: {fusionSummary?.deuterium_purity_pct ?? 99.995}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-pink-400" /> Custodial Helium-3
              </span>
              <p className="text-2xl font-black text-pink-300 font-mono">
                {(fusionSummary?.total_custodial_helium3_kg ?? 7000).toLocaleString()} kg
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Purity: {fusionSummary?.helium3_purity_pct ?? 99.999}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5 text-purple-400" /> Thermal Energy Backing
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {(fusionSummary?.aggregate_thermal_energy_petajoules ?? 18500).toLocaleString()} PJ
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                {fusionSummary?.participating_fusion_giga_reactors ?? 22} Participating Giga-Reactors
              </span>
            </div>
          </div>

          {/* Vaults Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Flame className="w-4 h-4 text-amber-400" />
                Basel III Inspected Supercritical Fusion Fuel Vaults
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {fusionVaults.length} Inspected Depository Vaults
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Vault ID</th>
                    <th className="pb-3 px-3">Depository Name</th>
                    <th className="pb-3 px-3">Jurisdiction</th>
                    <th className="pb-3 px-3">Deuterium</th>
                    <th className="pb-3 px-3">Helium-3</th>
                    <th className="pb-3 px-3">Valuation</th>
                    <th className="pb-3 px-3">Containment</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {fusionVaults.map((v) => (
                    <tr key={v.vault_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{v.vault_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{v.name}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{v.jurisdiction}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{(v.deuterium_kg ?? 5000).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-pink-300 font-bold">{(v.helium3_kg ?? 2000).toLocaleString()} kg</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${((v.valuation_usd ?? 1000000000) / 1e9).toFixed(2)}B</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{v.containment_type}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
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
      {/* TAB 91: Relativistic Muon Collider Cryptographic Tomography Network */}
      {activeTab === "relativistic_muon_cryptographic_tomography" && (
        <div className="space-y-6 animate-in fade-in duration-300">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900/60 to-slate-950/80 border border-emerald-500/30 shadow-2xl backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-[10px] font-mono font-bold tracking-wider uppercase rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  Directive 91 • Relativistic Muon Tomography
                </span>
                <span className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                  {muonPosture?.status ?? "INELASTIC_MUON_SCATTERING_ACTIVE"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Activity className="w-5 h-5 text-emerald-400" />
                Relativistic Muon Collider Cryptographic Tomography Network &amp; Mantle Scanner
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Femtometer-scale deep inelastic muon scattering collider arrays providing sub-atomic non-destructive density tomography of subterranean installations and planetary mantle cavities at 1,500.0 GeV with 91.4 dB SNR.
              </p>
            </div>

            <button
              type="button"
              data-testid="scan-mantle-btn"
              onClick={() => handleScanMantle()}
              disabled={scanningMantle}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${scanningMantle ? "animate-spin" : ""}`} />
              {scanningMantle ? "Penetrating Mantle Strata..." : "Scan Mantle Strata"}
            </button>
          </div>

          {/* Receipt Banner */}
          {muonReceipt && (
            <div
              data-testid="muon-scan-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Muon Tomography Mantle Scan Receipt: {muonReceipt.scan_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Detector: <span className="font-mono text-emerald-300 font-bold">{muonReceipt.detector_name}</span> | Depth: <span className="font-mono text-cyan-300 font-bold">{muonReceipt.target_depth_km} km</span> | Scattering Angle: <span className="font-mono text-amber-300 font-bold">{muonReceipt.scattering_angle_milliradians} mrad</span> | Anomaly Sigma: <span className="font-mono text-emerald-400 font-bold">{muonReceipt.density_anomaly_sigma}σ</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Deep inelastic muon trajectories reconstructed; femtometer mantle density variation confirms subterranean cavity void volume {muonReceipt.cavity_volume_m3.toLocaleString()} m³.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {muonReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-emerald-400" /> Beam Energy
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {muonPosture?.muon_beam_energy_gev ?? 1500.0} GeV
              </p>
              <span className="text-[10px] text-emerald-400 font-mono">
                Relativistic Muon Storage Ring
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-cyan-400" /> Spatial Resolution
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {muonPosture?.spatial_resolution_femtometers ?? 0.85} fm
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Sub-Atomic Deep Density Resolution
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Compass className="w-3.5 h-3.5 text-amber-400" /> Scanned Mantle Depth
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {muonPosture?.scanned_mantle_depth_km ?? 42.5} km
              </p>
              <span className="text-[10px] text-amber-400 font-mono">
                Lithosphere-to-Asthenosphere Boundary
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-indigo-400" /> Tomographic SNR
              </span>
              <p className="text-2xl font-black text-indigo-300 font-mono">
                {muonPosture?.tomographic_snr_db ?? 91.4} dB
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Clusters: {muonPosture?.active_detector_clusters ?? 36} Calibrated Arrays
              </span>
            </div>
          </div>

          {/* Detectors Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Activity className="w-4 h-4 text-emerald-400" />
                Relativistic Muon Deep Cavity Detector Arrays
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {muonDetectors.length} Active Detector Rigs
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Detector ID</th>
                    <th className="pb-3 px-3">Facility Name</th>
                    <th className="pb-3 px-3">Geographic Location</th>
                    <th className="pb-3 px-3">Beam Energy</th>
                    <th className="pb-3 px-3">Detection Plane</th>
                    <th className="pb-3 px-3">Penetration Depth</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {muonDetectors.map((d) => (
                    <tr key={d.detector_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{d.detector_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{d.name}</td>
                      <td className="py-3 px-3 text-emerald-300 font-sans text-[11px] font-bold">{d.location}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{d.beam_energy_gev} GeV</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{d.detection_plane_m2} m²</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{d.penetration_depth_km} km</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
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
    </>
  );
}
