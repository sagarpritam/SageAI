"use client";

import {
  Activity,
  AlertTriangle,
  Anchor,
  ArrowRightLeft,
  Award,
  Building,
  CheckCircle2,
  Compass,
  Cpu,
  Crosshair,
  DollarSign,
  Eye,
  FileCheck2,
  Flame,
  Globe,
  Key,
  Layers,
  Lock,
  Radio,
  RefreshCw,
  Scale,
  Server,
  Shield,
  ShieldAlert,
  ShieldCheck,
  SunMedium,
  Target,
  TrendingUp,
  Users,
  Waves,
  Zap,
} from "lucide-react";
import type { SyndicateState } from "./useSyndicateState";

export function PanelGroup2({ s }: { s: SyndicateState }) {
  const {
    activeTab,
    compliancePosture,
    complianceFrameworks,
    collectingEvidence,
    complianceReceipt,
    satelliteTelemetry,
    satelliteConstellations,
    switchingUplink,
    satelliteReceipt,
    buybackSummary,
    buybackOrders,
    executingBuyback,
    buybackReceipt,
    quantumEntropy,
    quantumDevices,
    reseedingPool,
    quantumReceipt,
    thermalTelemetry,
    immersionPods,
    optimizingCooling,
    coolingReceipt,
    exchangeMarket,
    exchangeOrders,
    executingCross,
    exchangeReceipt,
    govcloudPosture,
    govcloudControls,
    generatingProof,
    govcloudReceipt,
    spaceQuantumTelemetry,
    spaceGroundStations,
    aligningLaser,
    spaceAlignmentReceipt,
    ipoMarket,
    ipoBids,
    clearingIpo,
    ipoReceipt,
    confidentialAiPosture,
    confidentialClusters,
    attestingAiEnclave,
    confidentialAiReceipt,
    orbitalTelemetry,
    orbitalNodes,
    dispatchingOrbitalJob,
    orbitalReceipt,
    sovereignFxSummary,
    sovereignFxPositions,
    rebalancingFx,
    sovereignFxReceipt,
    pufPosture,
    pufDevices,
    challengingPufDevice,
    pufReceipt,
    fsoTelemetry,
    fsoLinks,
    calibratingFsoOptics,
    fsoReceipt,
    carbonSummary,
    carbonTranches,
    retiringCarbonCredits,
    carbonReceipt,
    dronePosture,
    dronePerimeters,
    neutralizingDrone,
    droneReceipt,
    geothermalTelemetry,
    geothermalBoreholes,
    modulatingReactor,
    geothermalReceipt,
    catBondSummary,
    catBonds,
    triggeringParametric,
    catBondReceipt,
    subseaPosture,
    subseaCables,
    neutralizingSubsea,
    subseaReceipt,
    mhdTelemetry,
    mhdPods,
    modulatingMhd,
    mhdReceipt,
    cdsSummary,
    cdsSwaps,
    rebalancingCds,
    cdsReceipt,
    hapsPosture,
    hapsPlatforms,
    taskingHaps,
    hapsReceipt,
    fusionTelemetry,
    fusionReactors,
    modulatingFusion,
    fusionReceipt,
    cbdcSummary,
    cbdcCorridors,
    settlingCbdc,
    cbdcReceipt,
    lidarPosture,
    lidarStations,
    compensatingLidar,
    lidarReceipt,
    antimatterTelemetry,
    antimatterTraps,
    pulsingAntimatter,
    antimatterReceipt,
    swfSummary,
    swfAllocations,
    rebalancingSwf,
    swfReceipt,
    spaceSolarTelemetry,
    rectennaArrays,
    steeringRectenna,
    rectennaReceipt,
    pqcPosture,
    pqcAlgorithms,
    reratchetingPqc,
    pqcReceipt,
    synFuelSummary,
    synFuelRefineries,
    settlingFuel,
    synFuelReceipt,
    thzPosture,
    thzApertures,
    scanningThz,
    thzReceipt,
    handleCollectEvidence,
    handleSwitchSatelliteUplink,
    handleExecuteBuybackTranche,
    handleReseedEntropyPool,
    handleOptimizeCooling,
    handleExecuteCrossAuction,
    handleGenerateZkProof,
    handleAlignSpaceLaser,
    handleClearIpoAuction,
    handleAttestConfidentialEnclave,
    handleDispatchOrbitalJob,
    handleRebalanceFxCarry,
    handleChallengePufDevice,
    handleCalibrateFsoOptics,
    handleRetireCarbonCredits,
    handleNeutralizeDroneTarget,
    handleModulateGeothermalReactor,
    handleTriggerParametricPayout,
    handleNeutralizeSubseaThreat,
    handleModulateMhdPump,
    handleRebalanceCdsMargin,
    handleTaskHapsOrbit,
    handleModulateTokamakPlasma,
    handleSettleCbdcTransfer,
    handleCompensateLidarBeam,
    handlePulseAntimatterTurbine,
    handleRebalanceSwfPortfolio,
    handleSteerRectennaBeam,
    handleReratchetPqcKeys,
    handleSettleFuelContract,
    handleScanTerahertzAirspace,
  } = s;

  return (
    <>
      {/* TAB 31: Continuous SOC 2, ISO 27001 & FedRAMP Automated Evidence Auditor */}
      {activeTab === "compliance_auditor" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Directive 31 &bull; Continuous Evidence &bull; Zero Screenshots
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  Live Cryptographic Room
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Continuous SOC 2 Type II, ISO 27001 &amp; FedRAMP High Automated Evidence Auditor
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Autonomous real-time cryptographic audit log collectors synthesizing evidence bundles for AICPA,
                ISO 27001:2022, and FedRAMP High with zero manual screenshots and instant auditor read-only verification.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="collect-evidence-btn"
                onClick={() => handleCollectEvidence("soc2-type2")}
                disabled={collectingEvidence}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-teal-600 hover:bg-teal-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <FileCheck2 className={`w-4 h-4 ${collectingEvidence ? "animate-spin" : ""}`} />
                Collect Audit Evidence
              </button>
            </div>
          </div>

          {/* Compliance Receipt Alert */}
          {complianceReceipt && (
            <div
              data-testid="compliance-receipt"
              className="p-4 rounded-xl bg-teal-500/10 border border-teal-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldCheck className="w-5 h-5 text-teal-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-teal-200">
                    Compliance Evidence Bundle Sealed:{" "}
                    <span className="font-mono text-white">{complianceReceipt.collection_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Framework: <span className="font-mono text-white">{complianceReceipt.framework_name}</span> &bull; Verified:{" "}
                    <span className="font-mono text-teal-300">{complianceReceipt.controls_verified} Controls</span> &bull; Auditor Room:{" "}
                    <span className="font-mono text-emerald-400">READ_ONLY_SEALED</span>
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1 truncate max-w-xl">
                    Merkle Root: {complianceReceipt.merkle_verification_root}
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-teal-500/20 text-teal-300 border border-teal-500/40">
                {complianceReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Overall Compliance Score</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                {compliancePosture?.overall_compliance_score_pct ?? 99.85}%
              </p>
              <span className="text-[11px] text-teal-400 font-mono">411 / 412 Passing Controls</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Active Frameworks</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {compliancePosture?.frameworks_evaluated_count ?? 4} Certified
              </p>
              <span className="text-[11px] text-slate-400 font-mono">AICPA &bull; ISO &bull; FedRAMP</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Automated Collectors</span>
              <p className="text-xl font-bold text-teal-400 mt-1 font-mono">
                {compliancePosture?.continuous_evidence_collectors_active ?? 48} Streams
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Zero Screenshot Policy</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Auditor Access Room</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                PwC / EY Trust
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">Zero-Trust Attestation</span>
            </div>
          </div>

          {/* Frameworks Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <FileCheck2 className="w-4 h-4 text-teal-400" />
                Continuous Compliance Framework Matrix &amp; External Auditor Clearances
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {complianceFrameworks.length} Frameworks Monitored
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Framework Identifier</th>
                    <th className="pb-3 px-3">Standard &amp; Issuing Body</th>
                    <th className="pb-3 px-3">Controls Count</th>
                    <th className="pb-3 px-3">Compliance Rate</th>
                    <th className="pb-3 px-3">Accredited Auditor</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {complianceFrameworks.map((frm) => (
                    <tr key={frm.framework_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{frm.framework_name}</span>
                        <p className="text-[11px] text-teal-400">{frm.framework_id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {frm.issuing_body}
                        <p className="text-[10px] text-slate-500 font-mono">Renewal: {frm.next_renewal_date}</p>
                      </td>
                      <td className="py-3 px-3 text-white font-bold">{frm.controls_count} controls</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{frm.compliance_rate_pct}%</td>
                      <td className="py-3 px-3 text-slate-400 text-[11px]">{frm.auditor}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {frm.status}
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
      {/* TAB 32: Low Earth Orbit (LEO) Satellite Interconnect & Direct-to-Cell Sovereign Uplink Mesh */}
      {activeTab === "satellite_uplink" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Directive 32 &bull; Starlink &bull; Kuiper &bull; Optical Lasers
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  64 Satellites Linked
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Low Earth Orbit (LEO) Satellite Interconnect &amp; Sovereign Uplink Mesh
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Redundant out-of-band communication mesh routing critical telemetry over Starlink and Kuiper LEO constellations
                with automatic optical inter-satellite laser handoffs during terrestrial fiber cuts.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="switch-uplink-btn"
                onClick={() => handleSwitchSatelliteUplink("starlink-direct-gen2")}
                disabled={switchingUplink}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-violet-600 hover:bg-violet-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Radio className={`w-4 h-4 ${switchingUplink ? "animate-spin" : ""}`} />
                Switch Satellite Uplink
              </button>
            </div>
          </div>

          {/* Satellite Switch Receipt Alert */}
          {satelliteReceipt && (
            <div
              data-testid="satellite-receipt"
              className="p-4 rounded-xl bg-violet-500/10 border border-violet-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Activity className="w-5 h-5 text-violet-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-violet-200">
                    Orbital Laser Crosslink Converged:{" "}
                    <span className="font-mono text-white">{satelliteReceipt.switch_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Constellation: <span className="font-mono text-white">{satelliteReceipt.constellation_id}</span> ({satelliteReceipt.operator}) &bull; Handover:{" "}
                    <span className="font-mono text-emerald-400">{satelliteReceipt.switch_duration_ms}ms</span> &bull; Loss:{" "}
                    <span className="font-mono text-emerald-400">{satelliteReceipt.packet_loss_pct}%</span>
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1">
                    Encryption Seal: {satelliteReceipt.encryption_seal} &bull; Verified Lasers: {satelliteReceipt.laser_crosslinks_verified}
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-violet-500/20 text-violet-300 border border-violet-500/40">
                {satelliteReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Total Linked Satellites</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {satelliteTelemetry?.total_satellites_linked ?? 64} Orbiters
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">128 Laser Crosslinks</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Uplink Bandwidth</span>
              <p className="text-xl font-bold text-violet-400 mt-1 font-mono">
                {satelliteTelemetry?.uplink_bandwidth_gbps ?? 40.0} Gbps
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Across 3 Constellations</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">LEO Mean Latency</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                {satelliteTelemetry?.leo_mean_latency_ms ?? 18.2}ms
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Terrestrial Fiber Parity</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">PQC Mesh Encryption</span>
              <p className="text-xl font-bold text-amber-300 mt-1 font-mono">
                ML-KEM-1024
              </p>
              <span className="text-[11px] text-slate-400 font-mono">AES-256-GCM Direct</span>
            </div>
          </div>

          {/* Constellations Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-violet-400" />
                Orbital Constellation Mesh &amp; Crosslink Routing Matrix
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {satelliteConstellations.length} Active Constellations
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Constellation ID</th>
                    <th className="pb-3 px-3">Operator &amp; Orbit</th>
                    <th className="pb-3 px-3">Laser Crosslinks</th>
                    <th className="pb-3 px-3">Downlink Speed</th>
                    <th className="pb-3 px-3">RTT Latency</th>
                    <th className="pb-3 px-3">Signal Quality</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {satelliteConstellations.map((con) => (
                    <tr key={con.constellation_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{con.constellation_id}</span>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {con.operator}
                        <p className="text-[10px] text-slate-500 font-mono">Alt: {con.altitude_km} km</p>
                      </td>
                      <td className="py-3 px-3 text-violet-300 font-bold">{con.laser_crosslinks_active} links</td>
                      <td className="py-3 px-3 text-white font-bold">{con.downlink_speed_gbps} Gbps</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{con.rtt_latency_ms}ms</td>
                      <td className="py-3 px-3 text-slate-400">{con.signal_quality_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {con.status}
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
      {/* TAB 33: Programmatic Share Buyback, Treasury Liquidity Yield & Capital Return */}
      {activeTab === "share_buyback" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Directive 33 &bull; SEC Rule 10b-18 &bull; Algorithmic VWAP
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  Safe Harbor Compliant
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Programmatic Share Buyback &amp; Capital Return Optimization Engine
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Automated SEC Rule 10b-18 compliant stock repurchase facility executing algorithmic VWAP limit orders
                against secondary liquidity pools to maximize EPS and return surplus cash to shareholders.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="execute-buyback-btn"
                onClick={() => handleExecuteBuybackTranche("bb-ord-03")}
                disabled={executingBuyback}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-amber-600 hover:bg-amber-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <DollarSign className={`w-4 h-4 ${executingBuyback ? "animate-spin" : ""}`} />
                Execute Buyback Order
              </button>
            </div>
          </div>

          {/* Buyback Receipt Alert */}
          {buybackReceipt && (
            <div
              data-testid="buyback-receipt"
              className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-amber-200">
                    Share Buyback Executed &amp; Retired:{" "}
                    <span className="font-mono text-white">{buybackReceipt.receipt_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Tranche: <span className="font-mono text-white">{buybackReceipt.order_id}</span> &bull; Shares:{" "}
                    <span className="font-mono text-amber-300">{buybackReceipt.shares_repurchased.toLocaleString()}</span> &bull; Value:{" "}
                    <span className="font-mono text-emerald-400">${buybackReceipt.amount_spent_usd.toLocaleString()}</span> (@ ${buybackReceipt.avg_price_usd}/sh)
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1">
                    Cap Table Seal: {buybackReceipt.shares_cancelled_ledger_seal} &bull; Safe Harbor Volume: {buybackReceipt.safe_harbor_volume_cap_pct}%
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                {buybackReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Total Buyback Facility</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                ${(buybackSummary?.total_authorized_buyback_usd ?? 10000000) / 1e6}M
              </p>
              <span className="text-[11px] text-amber-400 font-mono">Board Authorized</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Executed Repurchases</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                ${(buybackSummary?.executed_repurchases_usd ?? 4250000) / 1e6}M
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Remaining: ${(buybackSummary?.remaining_facility_usd ?? 5750000) / 1e6}M</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Shares Retired Count</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {buybackSummary?.shares_retired_count.toLocaleString() ?? "142,857"}
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">EPS Accretion: +{buybackSummary?.eps_accretion_pct ?? 3.42}%</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">SEC Rule 10b-18 Status</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                SAFE_HARBOR
              </p>
              <span className="text-[11px] text-slate-400 font-mono">VWAP Imprv: +{buybackSummary?.vwap_price_improvement_pct ?? 2.15}%</span>
            </div>
          </div>

          {/* Orders Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <DollarSign className="w-4 h-4 text-amber-400" />
                Institutional Share Repurchase Tranches &amp; Execution Schedule
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {buybackOrders.length} Execution Tranches
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Order ID</th>
                    <th className="pb-3 px-3">Tranche Name</th>
                    <th className="pb-3 px-3">Authorized Amount</th>
                    <th className="pb-3 px-3">Shares Acquired</th>
                    <th className="pb-3 px-3">Venue &amp; Algorithm</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {buybackOrders.map((ord) => (
                    <tr key={ord.order_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{ord.order_id}</span>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {ord.tranche_name}
                      </td>
                      <td className="py-3 px-3 text-white font-bold">${ord.authorized_amount_usd.toLocaleString()}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{ord.shares_acquired.toLocaleString()} shares</td>
                      <td className="py-3 px-3 text-slate-400 text-[11px]">
                        {ord.execution_venue}
                        <p className="text-[10px] text-slate-500 font-mono">{ord.algorithm}</p>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ord.status}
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
      {/* TAB 34: Quantum Hardware RNG & Entropy Pool Sentinel */}
      {activeTab === "quantum_rng" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-cyan-950/40 to-slate-900/80 border border-cyan-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 uppercase tracking-wider">
                  NIST SP 800-90B &amp; FIPS 203/204 Certified
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Pool ID: {quantumEntropy?.pool_id || "qrng-entropy-pool-alpha"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <Key className="w-5 h-5 text-cyan-400" />
                Quantum Hardware Random Number Generator (QRNG) &amp; True Entropy Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Continuous photonic vacuum phase-fluctuation entropy harvesting with sub-nanosecond hardware injection, powering post-quantum Kyber/Dilithium key exchanges and ZK nonce generation.
              </p>
            </div>

            <button
              type="button"
              data-testid="reseed-entropy-btn"
              onClick={() => handleReseedEntropyPool()}
              disabled={reseedingPool}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${reseedingPool ? "animate-spin" : ""}`} />
              {reseedingPool ? "Harvesting Photons..." : "Reseed Entropy Pool (256MB)"}
            </button>
          </div>

          {/* Receipt Banner */}
          {quantumReceipt && (
            <div
              data-testid="reseed-receipt"
              className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{quantumReceipt.reseed_id}</span>
                    <span className="text-cyan-400 font-semibold">{quantumReceipt.pool_status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Injected {(quantumReceipt.bytes_injected / 1024 / 1024).toFixed(0)}MB true quantum entropy from {quantumReceipt.source_device} (Min-Entropy: {quantumReceipt.min_entropy} bits/byte).
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    SHA-256 Digest: {quantumReceipt.digest_sha256}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                {new Date(quantumReceipt.timestamp).toLocaleTimeString()}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Min-Entropy Score
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {quantumEntropy?.min_entropy_bits_per_byte || 7.9998} / 8.0
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">NIST SP 800-90B Compliant</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-blue-400" /> Harvesting Rate
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {quantumEntropy?.entropy_generation_rate_gbps || 12.8} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Continuous Photonic Sampling</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Layers className="w-3.5 h-3.5 text-purple-400" /> Buffered Entropy Pool
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {((quantumEntropy?.buffered_entropy_bytes || 1073741824) / 1024 / 1024).toFixed(0)} MB
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Instant Sub-ns Dispatch</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-teal-400" /> Hardware QRNG Fleet
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {quantumEntropy?.active_devices || 4} Nodes
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">100% Operational Health</span>
            </div>
          </div>

          {/* Consumer Allocation Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Shield className="w-4 h-4 text-cyan-400" />
                Active Cryptographic Consumers &amp; Post-Quantum Dispatch Streams
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {quantumEntropy?.consumers?.length || 4} Active Streams
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cryptographic Service</th>
                    <th className="pb-3 px-3">Consumption Rate</th>
                    <th className="pb-3 px-3">Standard / Specification</th>
                    <th className="pb-3 px-3 text-right">Drain State</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {quantumEntropy?.consumers?.map((c, idx) => (
                    <tr key={idx} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold font-sans text-xs">{c.service}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{c.consumption_rate_mbps} Mbps</td>
                      <td className="py-3 px-3 text-slate-400">{c.entropy_standard}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          STREAMING
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Hardware Device Grid Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Cpu className="w-4 h-4 text-cyan-400" />
                Global Photonic QRNG Hardware Nodes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {quantumDevices.length} Hardware Accelerators
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Device ID</th>
                    <th className="pb-3 px-3">Model</th>
                    <th className="pb-3 px-3">Physical Source</th>
                    <th className="pb-3 px-3">Sampling / Output</th>
                    <th className="pb-3 px-3">Location</th>
                    <th className="pb-3 px-3 text-right">Health</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {quantumDevices.map((dev) => (
                    <tr key={dev.device_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{dev.device_id}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">{dev.model}</td>
                      <td className="py-3 px-3 text-cyan-400 text-[11px]">{dev.source_physics}</td>
                      <td className="py-3 px-3 text-slate-300">{dev.sampling_rate_ghz} GHz | {dev.entropy_rate_gbps} Gbps</td>
                      <td className="py-3 px-3 text-slate-400 text-[11px] font-sans">{dev.location}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {dev.health_state}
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
      {/* TAB 35: Subsea & Liquid Immersion Datacenter Thermal Governor */}
      {activeTab === "datacenter_thermal" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-teal-950/40 to-slate-900/80 border border-teal-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 uppercase tracking-wider">
                  Closed-Loop Dielectric Immersion
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Fleet: {thermalTelemetry?.fleet_id || "dc-hyperscale-thermal-mesh"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <Flame className="w-5 h-5 text-teal-400" />
                Subsea &amp; Liquid Immersion Datacenter Thermal Power Governor
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Autonomous two-phase liquid immersion and subsea capsule thermal regulation achieving 1.028 aggregate PUE with zero evaporative freshwater consumption and geothermal microgrid load shedding.
              </p>
            </div>

            <button
              type="button"
              data-testid="optimize-cooling-btn"
              onClick={() => handleOptimizeCooling()}
              disabled={optimizingCooling}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-500 to-emerald-600 hover:from-teal-400 hover:to-emerald-500 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${optimizingCooling ? "animate-spin" : ""}`} />
              {optimizingCooling ? "Balancing Pumps..." : "Optimize Cooling Loops (+15% Flow)"}
            </button>
          </div>

          {/* Receipt Banner */}
          {coolingReceipt && (
            <div
              data-testid="cooling-receipt"
              className="p-4 rounded-xl bg-teal-950/40 border border-teal-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-teal-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{coolingReceipt.opt_id}</span>
                    <span className="text-teal-400 font-semibold">{coolingReceipt.status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Optimized {coolingReceipt.target_pod}: PUE reduced from {coolingReceipt.previous_pue.toFixed(3)} to {coolingReceipt.optimized_pue.toFixed(3)} (Fluid Temp: {coolingReceipt.new_fluid_temp_c}°C).
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    Fleet Aggregate PUE: {coolingReceipt.fleet_aggregate_pue.toFixed(3)}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                Just now
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-teal-400" /> Aggregate Fleet PUE
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {thermalTelemetry?.aggregate_pue?.toFixed(3) || "1.028"}
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Target: 1.025 PUE</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-cyan-400" /> Mean Fluid Temp
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {thermalTelemetry?.average_fluid_temp_c || 38.4}°C
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Dielectric Fluorochemical</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-emerald-400" /> Renewable Microgrid
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {thermalTelemetry?.renewable_mix_percentage || 96.4}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Geothermal + Subsea Hydro</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Server className="w-3.5 h-3.5 text-blue-400" /> Hyperscale Fleet Servers
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {(thermalTelemetry?.total_subsea_servers || 10000).toLocaleString()}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">4 Subsea &amp; Immersion Pods</span>
            </div>
          </div>

          {/* Pods Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Server className="w-4 h-4 text-teal-400" />
                Active Hyperscale Immersion &amp; Subsea Pod Nodes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {immersionPods.length} Thermal Pods
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Pod ID &amp; Name</th>
                    <th className="pb-3 px-3">Location &amp; Cooling Type</th>
                    <th className="pb-3 px-3">Servers</th>
                    <th className="pb-3 px-3">Power</th>
                    <th className="pb-3 px-3">Fluid Temp</th>
                    <th className="pb-3 px-3">PUE</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {immersionPods.map((pod) => (
                    <tr key={pod.pod_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{pod.name}</span>
                        <p className="text-[10px] text-slate-500">{pod.pod_id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {pod.location}
                        <p className="text-[10px] text-teal-400">{pod.cooling_technology}</p>
                      </td>
                      <td className="py-3 px-3 text-white">{pod.server_count.toLocaleString()}</td>
                      <td className="py-3 px-3 text-slate-300">{pod.power_draw_mw} MW</td>
                      <td className="py-3 px-3 text-teal-300 font-bold">{pod.fluid_temp_c}°C</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{pod.pue.toFixed(3)}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {pod.status}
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
      {/* TAB 36: Institutional ATS Dark Pool Secondary Crossing */}
      {activeTab === "secondary_exchange" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-emerald-950/40 to-slate-900/80 border border-emerald-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 uppercase tracking-wider">
                  SEC Rule 301 Reg ATS &amp; Rule 144 Compliant
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  CRD: {exchangeMarket?.sec_crd_number || "318492"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <ArrowRightLeft className="w-5 h-5 text-emerald-400" />
                Institutional ATS Dark Pool, Cap Table Crossing &amp; Secondary Liquidity
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Algorithmic zero-market-impact midpoint crossing engine enabling sovereign funds, employees, and venture syndicates to execute secondary block transfers with instant Merkle cap table settlement.
              </p>
            </div>

            <button
              type="button"
              data-testid="cross-auction-btn"
              onClick={() => handleExecuteCrossAuction()}
              disabled={executingCross}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${executingCross ? "animate-spin" : ""}`} />
              {executingCross ? "Clearing Auction..." : "Execute Midpoint Cross Auction"}
            </button>
          </div>

          {/* Receipt Banner */}
          {exchangeReceipt && (
            <div
              data-testid="cross-receipt"
              className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{exchangeReceipt.cross_id}</span>
                    <span className="text-emerald-400 font-semibold">{exchangeReceipt.settlement_status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Crossed {exchangeReceipt.shares_cleared.toLocaleString()} shares @ ${exchangeReceipt.clearing_price_usd.toFixed(2)} (Gross Notional: ${exchangeReceipt.gross_notional_usd.toLocaleString()}).
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    Merkle Cap Table Root: {exchangeReceipt.merkle_root}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                {new Date(exchangeReceipt.timestamp).toLocaleTimeString()}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Crossed Volume (USD)
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                ${((exchangeMarket?.total_notional_volume_crossed_usd || 68450000) / 1e6).toFixed(2)}M
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {exchangeMarket?.settled_blocks_count || 42} Settled Blocks
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-blue-400" /> Midpoint Reference Price
              </span>
              <p className="text-2xl font-black text-white font-mono">
                ${exchangeMarket?.midpoint_reference_price_usd?.toFixed(2) || "31.25"}
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">0.0 bps Spread (Zero Impact)</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-purple-400" /> Settlement Latency
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {exchangeMarket?.clearing_latency_ms || 1.45} ms
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Merkle Cap Table Lock</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Users className="w-3.5 h-3.5 text-teal-400" /> Market Depth Ratio
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {((exchangeMarket?.market_depth_match_ratio || 0.808) * 100).toFixed(1)}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                ${((exchangeMarket?.total_buy_interest_usd || 24500000) / 1e6).toFixed(1)}M Buy / ${((exchangeMarket?.total_sell_interest_usd || 19800000) / 1e6).toFixed(1)}M Sell
              </span>
            </div>
          </div>

          {/* Institutional Order Book */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <DollarSign className="w-4 h-4 text-emerald-400" />
                Institutional ATS Dark Pool Order Book
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {exchangeOrders.length} Resting Block Orders
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Order ID</th>
                    <th className="pb-3 px-3">Side</th>
                    <th className="pb-3 px-3">Participant Type</th>
                    <th className="pb-3 px-3">Shares</th>
                    <th className="pb-3 px-3">Price Limit</th>
                    <th className="pb-3 px-3">Notional USD</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {exchangeOrders.map((ord) => (
                    <tr key={ord.order_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ord.order_id}</td>
                      <td className="py-3 px-3">
                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                          ord.side === "BUY" ? "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30" : "bg-rose-500/20 text-rose-300 border border-rose-500/30"
                        }`}>
                          {ord.side}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">{ord.participant_type}</td>
                      <td className="py-3 px-3 text-white">{ord.shares.toLocaleString()}</td>
                      <td className="py-3 px-3 text-slate-300">${ord.price_limit_usd.toFixed(2)}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">${ord.notional_usd.toLocaleString()}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ord.status}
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
      {/* TAB 37: FedRAMP High ZK GovCloud Attestation Gateway */}
      {activeTab === "zk_govcloud" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-blue-950/40 to-slate-900/80 border border-blue-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-blue-500/20 text-blue-300 border border-blue-500/30 uppercase tracking-wider">
                  FedRAMP High &amp; DoD IL 5/6 Continuous ConMon
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Gateway: {govcloudPosture?.gateway_id || "zk-govcloud-gateway-01"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <ShieldCheck className="w-5 h-5 text-blue-400" />
                FedRAMP High Continuous ConMon &amp; Zero-Knowledge 3PAO Attestation Gateway
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Automated recursive Plonk/Groth16 SNARK validity generation proving 325 NIST SP 800-53 Rev. 5 controls without exposing confidential payloads or network topologies to 3PAO auditors.
              </p>
            </div>

            <button
              type="button"
              data-testid="generate-zk-proof-btn"
              onClick={() => handleGenerateZkProof()}
              disabled={generatingProof}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-blue-500 to-indigo-600 hover:from-blue-400 hover:to-indigo-500 text-white shadow-lg shadow-blue-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${generatingProof ? "animate-spin" : ""}`} />
              {generatingProof ? "Synthesizing SNARK..." : "Generate ConMon ZK-SNARK Proof"}
            </button>
          </div>

          {/* Receipt Banner */}
          {govcloudReceipt && (
            <div
              data-testid="zk-proof-receipt"
              className="p-4 rounded-xl bg-blue-950/40 border border-blue-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-blue-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{govcloudReceipt.proof_id}</span>
                    <span className="text-blue-400 font-semibold">{govcloudReceipt.status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Proved {govcloudReceipt.target_control} via Recursive SNARK (Curve BN254) — {govcloudReceipt.verification_result}.
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    Public Input: {govcloudReceipt.public_input_hash} | Proof Hex: {govcloudReceipt.zk_proof_hex.slice(0, 32)}...
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                {new Date(govcloudReceipt.timestamp).toLocaleTimeString()}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-blue-400" /> Continuous Attestation
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {govcloudPosture?.continuous_attestation_score_pct || 99.94}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">NIST SP 800-53 Certified</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <FileCheck2 className="w-3.5 h-3.5 text-indigo-400" /> High Baseline Controls
              </span>
              <p className="text-2xl font-black text-white font-mono">
                {govcloudPosture?.total_nist_controls_certified || 325} / 325
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">100% Automated Sampling</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <AlertTriangle className="w-3.5 h-3.5 text-teal-400" /> Open PO&amp;M Items
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {govcloudPosture?.open_poam_items_count || 0} Critical
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Zero Outstanding Deficiencies</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-purple-400" /> SNARK Proof Latency
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {govcloudPosture?.proof_generation_latency_ms || 320} ms
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Sub-Second ConMon Telemetry</span>
            </div>
          </div>

          {/* Controls Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Shield className="w-4 h-4 text-blue-400" />
                FedRAMP High Automated NIST SP 800-53 Control Posture
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {govcloudControls.length} Monitored Control Families
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Control ID</th>
                    <th className="pb-3 px-3">Name &amp; Family</th>
                    <th className="pb-3 px-3">Telemetry Feed</th>
                    <th className="pb-3 px-3">Cadence</th>
                    <th className="pb-3 px-3 text-right">ZK Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {govcloudControls.map((ctrl) => (
                    <tr key={ctrl.control_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ctrl.control_id}</td>
                      <td className="py-3 px-3 font-sans">
                        <span className="text-slate-200 font-bold">{ctrl.name}</span>
                        <p className="text-[10px] text-slate-500 font-mono">{ctrl.family}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-400 text-[11px]">{ctrl.telemetry_stream}</td>
                      <td className="py-3 px-3 text-blue-300">{ctrl.sampling_cadence}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ctrl.zk_proof_status}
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
      {/* TAB 38: Deep-Space Optical Laser Mesh & Entanglement QKD */}
      {activeTab === "space_quantum_link" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-violet-950/40 to-slate-900/80 border border-violet-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 uppercase tracking-wider">
                  Adaptive Optics &amp; Free-Space QKD Interconnect
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Mesh: {spaceQuantumTelemetry?.mesh_id || "space-fso-qkd-interconnect"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <Radio className="w-5 h-5 text-violet-400" />
                Deep-Space Optical Ground Station &amp; Satellite Entanglement QKD Repeater Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-altitude astronomical optical terminals interconnecting LEO quantum satellites and lunar relays with adaptive optics deformable mirrors and photon-pair entanglement distribution.
              </p>
            </div>

            <button
              type="button"
              data-testid="align-laser-btn"
              onClick={() => handleAlignSpaceLaser()}
              disabled={aligningLaser}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-500 to-purple-600 hover:from-violet-400 hover:to-purple-500 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${aligningLaser ? "animate-spin" : ""}`} />
              {aligningLaser ? "Tracking Satellite..." : "Align Optical Laser & Lock QKD"}
            </button>
          </div>

          {/* Receipt Banner */}
          {spaceAlignmentReceipt && (
            <div
              data-testid="laser-align-receipt"
              className="p-4 rounded-xl bg-violet-950/40 border border-violet-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-violet-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{spaceAlignmentReceipt.alignment_id}</span>
                    <span className="text-violet-400 font-semibold">{spaceAlignmentReceipt.status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Station {spaceAlignmentReceipt.station_id} locked to {spaceAlignmentReceipt.target_satellite} (QBER: {spaceAlignmentReceipt.qber_pct}% | SNR: {spaceAlignmentReceipt.snr_db} dB).
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    Adaptive Optics Deformable Mirror: Converged at 0.08 µrad offset.
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                {new Date(spaceAlignmentReceipt.timestamp).toLocaleTimeString()}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-violet-400" /> Optical FSO Bandwidth
              </span>
              <p className="text-2xl font-black text-violet-300 font-mono">
                {spaceQuantumTelemetry?.optical_bandwidth_gbps || 2.5} Gbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">1550nm Downlink Carrier</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-emerald-400" /> Quantum Bit Error Rate
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {spaceQuantumTelemetry?.mean_quantum_ber_pct || 0.42}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">Threshold: &lt; 1.00% QBER</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-cyan-400" /> Max Link Distance
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {(spaceQuantumTelemetry?.max_link_distance_km || 1420).toLocaleString()} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">LEO to Mountain Apex FSO</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Key className="w-3.5 h-3.5 text-amber-400" /> Secret Key Generation
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {spaceQuantumTelemetry?.secret_key_rate_kbps || 380} kbps
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">10M Entangled Pairs/sec</span>
            </div>
          </div>

          {/* Ground Stations Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-violet-400" />
                Astronomical Optical Ground Stations &amp; Deep-Space Terminals
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {spaceGroundStations.length} Optical Ground Terminals
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Station ID</th>
                    <th className="pb-3 px-3">Observatory &amp; Location</th>
                    <th className="pb-3 px-3">Aperture</th>
                    <th className="pb-3 px-3">QBER</th>
                    <th className="pb-3 px-3">SNR</th>
                    <th className="pb-3 px-3 text-right">Channel Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {spaceGroundStations.map((station) => (
                    <tr key={station.station_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{station.station_id}</td>
                      <td className="py-3 px-3 font-sans">
                        <span className="text-slate-200 font-bold">{station.name}</span>
                        <p className="text-[10px] text-slate-500">{station.location}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300">{station.telescope_aperture_m}m Telescope</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{station.qber_pct}%</td>
                      <td className="py-3 px-3 text-cyan-300">{station.snr_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {station.optical_channel_status}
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
      {/* TAB 39: Synthetic IPO Dutch Auction & Greenshoe Engine */}
      {activeTab === "synthetic_ipo_auction" && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900/80 via-amber-950/40 to-slate-900/80 border border-amber-500/20 backdrop-blur-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 uppercase tracking-wider">
                  SEC-Compliant Dutch Auction &amp; Direct Listing
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Ticker: {ipoMarket?.ticker_symbol || "SAGE"} | {ipoMarket?.exchange_target || "NASDAQ Global Select"}
                </span>
              </div>
              <h2 className="text-xl font-black text-white tracking-tight flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-amber-400" />
                Synthetic IPO Dutch Auction, Direct Listing &amp; Greenshoe Stabilization Engine
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Public market direct listing price discovery facility allocating primary and secondary float via algorithmic Dutch auction clearing with real-time DTCC Merkle float reconciliation.
              </p>
            </div>

            <button
              type="button"
              data-testid="clear-ipo-auction-btn"
              onClick={() => handleClearIpoAuction()}
              disabled={clearingIpo}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-orange-600 hover:from-amber-400 hover:to-orange-500 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${clearingIpo ? "animate-spin" : ""}`} />
              {clearingIpo ? "Clearing Auction..." : "Clear Dutch Auction & Finalize IPO"}
            </button>
          </div>

          {/* Receipt Banner */}
          {ipoReceipt && (
            <div
              data-testid="ipo-clear-receipt"
              className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/30 flex items-start justify-between gap-4"
            >
              <div className="flex items-center gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 shrink-0" />
                <div className="space-y-0.5">
                  <div className="flex items-center gap-2 font-mono text-xs">
                    <span className="font-bold text-white">{ipoReceipt.receipt_id}</span>
                    <span className="text-amber-400 font-semibold">{ipoReceipt.status}</span>
                  </div>
                  <p className="text-xs text-slate-300">
                    Priced at ${ipoReceipt.clearing_price_usd.toFixed(2)} / share — Distributed {ipoReceipt.shares_distributed.toLocaleString()} shares for ${ipoReceipt.gross_capital_raised_usd.toLocaleString()} gross proceeds.
                  </p>
                  <p className="text-[10px] text-slate-500 font-mono">
                    DTCC FAST Merkle Root: {ipoReceipt.merkle_root}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 font-mono shrink-0">
                {new Date(ipoReceipt.timestamp).toLocaleTimeString()}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> IPO Clearing Price
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${ipoMarket?.clearing_price_usd?.toFixed(2) || "34.50"}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Implied Valuation: ${((ipoMarket?.implied_market_cap_usd || 1200000000) / 1e9).toFixed(1)}B
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-emerald-400" /> Book Oversubscription
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {ipoMarket?.oversubscription_ratio?.toFixed(2) || "2.50"}x
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                {(ipoMarket?.total_demand_shares || 10869565).toLocaleString()} Shares Demanded
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Award className="w-3.5 h-3.5 text-purple-400" /> Gross Proceeds Raised
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                ${((ipoMarket?.gross_proceeds_usd || 150000000) / 1e6).toFixed(1)}M
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {(ipoMarket?.shares_offered_count || 4347826).toLocaleString()} Float Shares
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-teal-400" /> Greenshoe Stabilization
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {(ipoMarket?.greenshoe_overallotment_shares || 652174).toLocaleString()}
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">15% Greenshoe Armed</span>
            </div>
          </div>

          {/* Institutional Order Book */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <DollarSign className="w-4 h-4 text-amber-400" />
                Institutional Dutch Auction Bids &amp; Syndicate Allocation Ledger
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {ipoBids.length} Institutional Syndicate Bids
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Bid ID</th>
                    <th className="pb-3 px-3">Institutional Bidder</th>
                    <th className="pb-3 px-3">Shares Requested</th>
                    <th className="pb-3 px-3">Bid Price</th>
                    <th className="pb-3 px-3">Final Allocation</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {ipoBids.map((bid) => (
                    <tr key={bid.bid_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{bid.bid_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{bid.bidder_name}</td>
                      <td className="py-3 px-3 text-white">{bid.shares_requested.toLocaleString()}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">${bid.bid_price_usd.toFixed(2)}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">
                        {bid.allocation_shares.toLocaleString()} shares (${bid.allocation_value_usd.toLocaleString()})
                      </td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {bid.status}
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
      {/* TAB 40: NVIDIA H100 Confidential AI Enclave & Sovereign MPC Guard */}
      {activeTab === "confidential_ai" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 border border-emerald-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                  Hardware AP-TEE &amp; Shamir (t, n) MPC
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Lock className="w-3 h-3 text-emerald-400" />
                  PCIe Gen5 Memory AES-256-XTS
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Cpu className="w-5 h-5 text-emerald-400" />
                NVIDIA H100/H200 Confidential AI Enclave &amp; Sovereign MPC Guard
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Hardware-isolated GPU execution enclaves safeguarding proprietary weights and private inferences. Cryptographically verified against side-channel memory snooping and host OS compromise.
              </p>
            </div>

            <button
              type="button"
              data-testid="attest-enclave-btn"
              onClick={() => handleAttestConfidentialEnclave()}
              disabled={attestingAiEnclave}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${attestingAiEnclave ? "animate-spin" : ""}`} />
              {attestingAiEnclave ? "Attesting Enclave..." : "Attest Enclave Hardware & MPC"}
            </button>
          </div>

          {/* Receipt Banner */}
          {confidentialAiReceipt && (
            <div
              data-testid="enclave-attest-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Hardware Attestation Receipt: {confidentialAiReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Cluster: <span className="font-mono text-emerald-300 font-bold">{confidentialAiReceipt.cluster_id}</span> | Verdict: <span className="text-emerald-400 font-bold">{confidentialAiReceipt.attestation_verdict}</span> | SPDM Cert Chain Hash: <span className="font-mono text-slate-300">{confidentialAiReceipt.spdm_cert_chain_hash}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Zero Plaintext Exposure verified via PCIe AP-TEE hardware cryptographic barrier.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {confidentialAiReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-emerald-400" /> Confidential GPUs
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {confidentialAiPosture?.total_confidential_gpus ?? 64}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {confidentialAiPosture?.gpu_architecture ?? "NVIDIA Hopper H100 SXM5"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Enclave Integrity
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {confidentialAiPosture?.enclave_integrity_score_pct ?? 99.98}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {confidentialAiPosture?.hardware_attestation_standard ?? "DMTF SPDM 1.2"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Lock className="w-3.5 h-3.5 text-purple-400" /> MPC Secret Sharing
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                Shamir (t, n)
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {confidentialAiPosture?.mpc_secret_sharing_scheme ?? "Threshold Cryptography"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Shield className="w-3.5 h-3.5 text-amber-400" /> Plaintext Exposure
              </span>
              <p className="text-2xl font-black text-emerald-400 font-mono">
                0 Tokens
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                {confidentialAiPosture?.memory_encryption_cipher ?? "AES-256-XTS Active"}
              </span>
            </div>
          </div>

          {/* Confidential Clusters Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Cpu className="w-4 h-4 text-emerald-400" />
                Confidential Compute GPU Cluster Enclaves
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {confidentialClusters.length} Active Enclaves
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cluster ID</th>
                    <th className="pb-3 px-3">Region</th>
                    <th className="pb-3 px-3">GPU Count</th>
                    <th className="pb-3 px-3">Hosted Model</th>
                    <th className="pb-3 px-3">PCIe Encryption</th>
                    <th className="pb-3 px-3">MPC Quorum</th>
                    <th className="pb-3 px-3 text-right">Attestation Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {confidentialClusters.map((cluster) => (
                    <tr key={cluster.cluster_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{cluster.cluster_id}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans">{cluster.region}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{cluster.gpu_count}x H100</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{cluster.model_hosted}</td>
                      <td className="py-3 px-3 text-purple-300">{cluster.pci_encryption_state}</td>
                      <td className="py-3 px-3 text-slate-200">{cluster.mpc_participants_online} nodes online</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {cluster.attestation_status}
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
      {/* TAB 41: Sun-Synchronous Polar Orbit (SSPO) Micro-Datacenter Satellite Grid */}
      {activeTab === "orbital_datacenter" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900 to-slate-950 border border-cyan-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-400 border border-cyan-500/30">
                  Deep-Space Radiative Cooling &amp; 100% Solar
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Radio className="w-3 h-3 text-cyan-400" />
                  Sun-Synchronous Polar Orbit (SSPO 650km)
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Radio className="w-5 h-5 text-cyan-400" />
                Sun-Synchronous Polar Orbit (SSPO) Micro-Datacenter Satellite Grid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                In-orbit autonomous compute clusters leveraging perpetual unattenuated solar radiation and deep-space cooling for radiation-hardened edge inference.
              </p>
            </div>

            <button
              type="button"
              data-testid="dispatch-orbital-job-btn"
              onClick={() => handleDispatchOrbitalJob()}
              disabled={dispatchingOrbitalJob}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${dispatchingOrbitalJob ? "animate-spin" : ""}`} />
              {dispatchingOrbitalJob ? "Dispatching Job..." : "Dispatch Orbital Inference Job"}
            </button>
          </div>

          {/* Receipt Banner */}
          {orbitalReceipt && (
            <div
              data-testid="orbital-job-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Orbital Dispatch Receipt: {orbitalReceipt.job_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Satellite: <span className="font-mono text-cyan-300 font-bold">{orbitalReceipt.target_node}</span> | Workload: <span className="text-slate-200 font-bold">{orbitalReceipt.workload}</span> | Tokens Processed: <span className="font-mono text-cyan-400 font-bold">{orbitalReceipt.tokens_processed.toLocaleString()}</span> | Downlink Latency: <span className="font-mono text-emerald-400 font-bold">{orbitalReceipt.latency_downlink_ms} ms</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Job executed under zero-carbon radiative equilibrium and downlinked via optical ISL mesh.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {orbitalReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Radio className="w-3.5 h-3.5 text-cyan-400" /> Active Satellites
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {orbitalTelemetry?.total_satellite_nodes ?? 16} Nodes
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {orbitalTelemetry?.orbit_type ?? "SSPO (98.2° Inclination)"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-blue-400" /> Compute Capacity
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {orbitalTelemetry?.orbital_compute_capacity_pflops ?? 128} PFLOPS
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                FP8 Matrix Compute Clustered
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-amber-400" /> Solar Efficiency
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {orbitalTelemetry?.solar_power_efficiency_pct ?? 100.0}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                {orbitalTelemetry?.carbon_footprint_g_co2_per_kwh ?? 0.0} g CO2/kWh Zero-Carbon
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-emerald-400" /> Optical ISL Latency
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {orbitalTelemetry?.optical_isl_latency_ms ?? 2.4} ms
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {orbitalTelemetry?.cooling_sink ?? "Deep Space Radiative"}
              </span>
            </div>
          </div>

          {/* Orbital Nodes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Radio className="w-4 h-4 text-cyan-400" />
                Orbital Micro-Datacenter Satellite Nodes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {orbitalNodes.length} Satellites in Sun-Synchronous Polar Orbit
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node ID</th>
                    <th className="pb-3 px-3">Satellite Name</th>
                    <th className="pb-3 px-3">Altitude</th>
                    <th className="pb-3 px-3">Solar Power</th>
                    <th className="pb-3 px-3">Active GPUs</th>
                    <th className="pb-3 px-3">Inference Throughput</th>
                    <th className="pb-3 px-3">Laser Crosslinks</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {orbitalNodes.map((node) => (
                    <tr key={node.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{node.node_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{node.name}</td>
                      <td className="py-3 px-3 text-slate-300">{node.altitude_km} km</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{node.solar_power_generation_kw} kW</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{node.active_gpus} GPUs</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{node.inference_throughput_tps.toLocaleString()} TPS</td>
                      <td className="py-3 px-3 text-purple-300">{node.laser_crosslinks_online} links</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {node.status}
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
      {/* TAB 42: Sovereign Wealth FX Carry Arbitrage & Central Bank Repo Syndicate */}
      {activeTab === "sovereign_fx_carry" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-950 border border-amber-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-400 border border-amber-500/30">
                  Algorithmic Sovereign Carry Trade &amp; FX Netting
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <DollarSign className="w-3 h-3 text-amber-400" />
                  Continuous Forward Hedged Yield
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                Sovereign Wealth FX Carry Arbitrage &amp; Central Bank Repo Syndicate
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Multi-currency algorithmic liquidity engine exploiting central bank interest rate differentials with delta-hedged forward currency swaps and CLS Bank multilateral netting.
              </p>
            </div>

            <button
              type="button"
              data-testid="rebalance-fx-btn"
              onClick={() => handleRebalanceFxCarry()}
              disabled={rebalancingFx}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-orange-600 hover:from-amber-400 hover:to-orange-500 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${rebalancingFx ? "animate-spin" : ""}`} />
              {rebalancingFx ? "Rebalancing Carry..." : "Rebalance Sovereign FX Carry Pool"}
            </button>
          </div>

          {/* Receipt Banner */}
          {sovereignFxReceipt && (
            <div
              data-testid="fx-rebalance-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    FX Carry Rebalance Receipt: {sovereignFxReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Action: <span className="text-amber-300 font-bold">{sovereignFxReceipt.rebalance_action}</span> | Notional Rolled: <span className="font-mono text-emerald-300 font-bold">${(sovereignFxReceipt.notional_rolled_usd / 1e6).toFixed(1)}M USD</span> | FX Delta: <span className="font-mono text-amber-400 font-bold">{sovereignFxReceipt.net_fx_delta}</span> | CLS Seal: <span className="font-mono text-slate-300">{sovereignFxReceipt.cls_seal}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Settled under zero currency delta risk via multilateral payment-versus-payment (PvP).
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {sovereignFxReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Building className="w-3.5 h-3.5 text-amber-400" /> Facility Pool Size
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((sovereignFxSummary?.total_facility_size_usd || 250000000) / 1e6).toFixed(0)}M
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                ${((sovereignFxSummary?.active_capital_deployed_usd || 185000000) / 1e6).toFixed(1)}M Active Deployed
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-emerald-400" /> Annual Carry Yield
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                +{sovereignFxSummary?.annualized_carry_yield_pct ?? 4.85}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                ${((sovereignFxSummary?.daily_carry_income_usd || 24582) / 1000).toFixed(1)}k Daily Carry Cashflow
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> FX Delta Exposure
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {sovereignFxSummary?.fx_delta_exposure_bps ?? 0} bps
              </p>
              <span className="text-[10px] text-cyan-400 font-semibold">
                {sovereignFxSummary?.forward_hedge_ratio_pct ?? 100.0}% Forward Delta Hedged
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-purple-400" /> Repo Facilities
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {sovereignFxSummary?.central_bank_repo_facilities ?? 5} Central Banks
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                CLS Bank Multilateral Netting
              </span>
            </div>
          </div>

          {/* Carry Positions Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <DollarSign className="w-4 h-4 text-amber-400" />
                Sovereign Carry Trade Portfolios &amp; Forward Swaps
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {sovereignFxPositions.length} Cross-Currency Pairs
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Position ID</th>
                    <th className="pb-3 px-3">Currency Pair</th>
                    <th className="pb-3 px-3">Notional (USD)</th>
                    <th className="pb-3 px-3">Rate Spread</th>
                    <th className="pb-3 px-3">Hedge Status</th>
                    <th className="pb-3 px-3">Net Carry Yield</th>
                    <th className="pb-3 px-3 text-right">Settlement Venue</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {sovereignFxPositions.map((pos) => (
                    <tr key={pos.position_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{pos.position_id}</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px] font-bold">{pos.currency_pair}</td>
                      <td className="py-3 px-3 text-white">${(pos.notional_usd / 1e6).toFixed(1)}M</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">+{pos.base_rate_spread_bps} bps</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{pos.forward_hedge_status}</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">+{pos.annualized_yield_pct.toFixed(2)}%</td>
                      <td className="py-3 px-3 text-right text-slate-300">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-slate-800 text-slate-300 border border-slate-700">
                          {pos.settlement_venue}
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
      {/* TAB 43: Quantum Neuromorphic PUF Silicon Sentinel */}
      {activeTab === "neuromorphic_puf" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 border border-emerald-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                  Sub-Nanometer Silicon Entropy Barrier
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Key className="w-3 h-3 text-emerald-400" />
                  3nm GAA-FET Memristive PUF (4096-bit CRP)
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Key className="w-5 h-5 text-emerald-400" />
                Quantum Neuromorphic Physical Unclonable Function (PUF) Silicon Sentinel
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Cryptographic hardware die authentication utilizing atomic manufacturing variations and memristive physical entropy to prevent ASIC cloning, counterfeit dies, and hardware supply-chain interdiction.
              </p>
            </div>

            <button
              type="button"
              data-testid="challenge-puf-btn"
              onClick={() => handleChallengePufDevice()}
              disabled={challengingPufDevice}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${challengingPufDevice ? "animate-spin" : ""}`} />
              {challengingPufDevice ? "Challenging PUF Die..." : "Challenge Neuromorphic Silicon PUF"}
            </button>
          </div>

          {/* Receipt Banner */}
          {pufReceipt && (
            <div
              data-testid="puf-challenge-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    PUF Challenge-Response Receipt: {pufReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Device: <span className="font-mono text-emerald-300 font-bold">{pufReceipt.device_id}</span> | Challenge Nonce: <span className="font-mono text-slate-300">{pufReceipt.challenge_nonce}</span> | Response Digest: <span className="font-mono text-emerald-400">{pufReceipt.response_digest}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Verdict: <span className="text-emerald-400 font-bold">{pufReceipt.authenticity_verdict}</span> — Zero cloning verified via sub-nanometer atomic memristive variance.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {pufReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Key className="w-3.5 h-3.5 text-emerald-400" /> Enrolled Silicon Dies
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {pufPosture?.total_enrolled_devices ?? 48} Chips
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {pufPosture?.silicon_technology_node ?? "3nm GAA-FET Memristive PUF"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Silicon Uniqueness
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {pufPosture?.silicon_uniqueness_score_pct ?? 99.99}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Inter-Chip Hamming Distance: 49.98%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Cpu className="w-3.5 h-3.5 text-purple-400" /> CRP Entropy Space
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {pufPosture?.crp_entropy_bits ?? 4096} Bits
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Intra-Chip Jitter: {pufPosture?.intra_chip_hamming_distance_pct ?? 0.02}%
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Shield className="w-3.5 h-3.5 text-amber-400" /> Anti-Tamper Barrier
              </span>
              <p className="text-2xl font-black text-emerald-400 font-mono">
                Zero Cloning
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                {pufPosture?.anti_tamper_sensor_state ?? "ACTIVE_QUANTUM_BARRIER"}
              </span>
            </div>
          </div>

          {/* Enrolled Silicon Dies Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Key className="w-4 h-4 text-emerald-400" />
                Enrolled Neuromorphic PUF Hardware Silicon Dies
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {pufDevices.length} Hardware Cryptographic Dies Active
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Device ID</th>
                    <th className="pb-3 px-3">Device Name</th>
                    <th className="pb-3 px-3">Silicon Lot</th>
                    <th className="pb-3 px-3">PUF Cores</th>
                    <th className="pb-3 px-3">Challenge Latency</th>
                    <th className="pb-3 px-3">Hamming Stability</th>
                    <th className="pb-3 px-3 text-right">Physical Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {pufDevices.map((dev) => (
                    <tr key={dev.device_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{dev.device_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{dev.device_name}</td>
                      <td className="py-3 px-3 text-slate-300">{dev.silicon_lot}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{dev.puf_cores_count} cores</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{dev.challenge_latency_ms} ms</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{dev.hamming_stability_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {dev.status}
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
      {/* TAB 44: Terabit Terrestrial Free-Space Optical (FSO) Urban Backbone Mesh */}
      {activeTab === "fso_urban_mesh" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900 to-slate-950 border border-cyan-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-400 border border-cyan-500/30">
                  Adaptive Optics &amp; Sub-Microradian Steering
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Zap className="w-3 h-3 text-cyan-400" />
                  1550nm Laser Urban Line-of-Sight Mesh
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Zap className="w-5 h-5 text-cyan-400" />
                Terabit Terrestrial Free-Space Optical (FSO) Urban Backbone Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Atmospheric turbulence-compensated laser communications interconnecting metro exchanges and primary datacenters at the speed of light in air (c_air &gt; c_fiber) with zero fiber-trenching delay.
              </p>
            </div>

            <button
              type="button"
              data-testid="calibrate-fso-btn"
              onClick={() => handleCalibrateFsoOptics()}
              disabled={calibratingFsoOptics}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${calibratingFsoOptics ? "animate-spin" : ""}`} />
              {calibratingFsoOptics ? "Calibrating Wavefront..." : "Calibrate FSO Adaptive Optics"}
            </button>
          </div>

          {/* Receipt Banner */}
          {fsoReceipt && (
            <div
              data-testid="fso-calibration-receipt"
              className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Adaptive Optics Calibration Receipt: {fsoReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Link: <span className="font-mono text-cyan-300 font-bold">{fsoReceipt.link_id}</span> | Calibrated SNR: <span className="font-mono text-emerald-400 font-bold">{fsoReceipt.calibrated_snr_db} dB</span> | Residual Jitter: <span className="font-mono text-purple-300">{fsoReceipt.residual_jitter_urad} µrad</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Closed-loop deformable mirror correction active at 10,000 Hz suppressing atmospheric scintillation.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                {fsoReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-cyan-400" /> Aggregate Bandwidth
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {fsoTelemetry?.aggregate_bandwidth_tbps ?? 19.2} Tbps
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {fsoTelemetry?.total_optical_transceivers ?? 24} Optical Transceivers
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-emerald-400" /> Urban Air Latency
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {fsoTelemetry?.average_urban_latency_us ?? 12.8} µs
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                31% Faster than Fiber Core
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Radio className="w-3.5 h-3.5 text-purple-400" /> AO Correction Rate
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {(fsoTelemetry?.adaptive_optics_correction_hz ?? 10000) / 1000} kHz
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {fsoTelemetry?.laser_wavelength_nm ?? 1550}nm C-Band DWDM
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-blue-400" /> Availability SLA
              </span>
              <p className="text-2xl font-black text-blue-300 font-mono">
                {fsoTelemetry?.atmospheric_availability_pct ?? 99.999}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                +{fsoTelemetry?.weather_degradation_margin_db ?? 38.5} dB Rain/Fog Margin
              </span>
            </div>
          </div>

          {/* FSO Optical Links Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Zap className="w-4 h-4 text-cyan-400" />
                Metro Terabit Free-Space Optical Links
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {fsoLinks.length} Active Metro Optical Links
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Link ID</th>
                    <th className="pb-3 px-3">Link Topology</th>
                    <th className="pb-3 px-3">Distance</th>
                    <th className="pb-3 px-3">Capacity</th>
                    <th className="pb-3 px-3">One-Way Latency</th>
                    <th className="pb-3 px-3">Optical SNR</th>
                    <th className="pb-3 px-3 text-right">Alignment Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {fsoLinks.map((link) => (
                    <tr key={link.link_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{link.link_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{link.link_name}</td>
                      <td className="py-3 px-3 text-slate-300">{link.distance_km} km</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{link.link_capacity_tbps} Tbps</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{link.measured_latency_us} µs</td>
                      <td className="py-3 px-3 text-purple-300 font-bold">{link.optical_snr_db} dB</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                          {link.beam_steering_status}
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
      {/* TAB 45: Tokenized Sovereign Carbon Credit & Clean Energy Arbitrage Exchange */}
      {activeTab === "carbon_credit_exchange" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 border border-emerald-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                  UNFCCC Article 6.4 / Verra Dual-Pillar Registry
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Globe className="w-3 h-3 text-emerald-400" />
                  Immutable Sovereign Retirement Proof
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Globe className="w-5 h-5 text-emerald-400" />
                Tokenized Sovereign Carbon Credit &amp; Clean Energy Arbitrage Exchange
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Algorithmic carbon offset matching datacenter thermal and compute energy dissipation against certified sovereign Paris Agreement Article 6 credits with cryptographic anti-double-counting guarantees.
              </p>
            </div>

            <button
              type="button"
              data-testid="retire-carbon-btn"
              onClick={() => handleRetireCarbonCredits()}
              disabled={retiringCarbonCredits}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${retiringCarbonCredits ? "animate-spin" : ""}`} />
              {retiringCarbonCredits ? "Retiring Credits..." : "Retire 2,500 tCO2e Carbon Credits"}
            </button>
          </div>

          {/* Receipt Banner */}
          {carbonReceipt && (
            <div
              data-testid="carbon-retire-receipt"
              className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    UNFCCC Article 6 Retirement Certificate: {carbonReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Tranche: <span className="font-mono text-emerald-300 font-bold">{carbonReceipt.tranche_id}</span> | Volume Retired: <span className="font-mono text-emerald-400 font-bold">{carbonReceipt.tons_retired.toLocaleString()} tCO2e</span> (${carbonReceipt.total_value_usd.toLocaleString()} USD)
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Serial: <span className="font-mono text-slate-300">{carbonReceipt.unfccc_retirement_serial}</span> — Cryptographically retired with zero dual-counting.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                {carbonReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Globe className="w-3.5 h-3.5 text-emerald-400" /> Credit Pool Size
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {((carbonSummary?.total_credit_pool_tco2e || 500000) / 1000).toFixed(0)}k tCO2e
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {((carbonSummary?.active_credits_available_tco2e || 375000) / 1000).toFixed(0)}k tCO2e Available
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <CheckCircle2 className="w-3.5 h-3.5 text-teal-400" /> Retired Cumulative
              </span>
              <p className="text-2xl font-black text-teal-300 font-mono">
                {((carbonSummary?.retired_credits_cumulative_tco2e || 125000) / 1000).toFixed(0)}k tCO2e
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                100% Datacenter Power Offset
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Carbon Spot Price
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${carbonSummary?.credit_spot_price_usd_per_ton?.toFixed(2) ?? "42.50"}
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Per Metric Ton CO2 Equivalent
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-purple-400" /> Registry Pillar
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                Article 6.4
              </p>
              <span className="text-[10px] text-purple-300 font-mono">
                Dual-Counting Prevented
              </span>
            </div>
          </div>

          {/* Carbon Credit Tranches Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Globe className="w-4 h-4 text-emerald-400" />
                Sovereign Certified Carbon Offset Project Tranches
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {carbonTranches.length} Active Article 6 Offset Tranches
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Tranche ID</th>
                    <th className="pb-3 px-3">Project Name</th>
                    <th className="pb-3 px-3">Host Nation</th>
                    <th className="pb-3 px-3">Volume (tCO2e)</th>
                    <th className="pb-3 px-3">Spot Price</th>
                    <th className="pb-3 px-3">Vintage</th>
                    <th className="pb-3 px-3 text-right">Registry Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {carbonTranches.map((trn) => (
                    <tr key={trn.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{trn.tranche_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{trn.project_name}</td>
                      <td className="py-3 px-3 text-slate-300">{trn.host_nation}</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{trn.volume_tco2e.toLocaleString()}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">${trn.price_per_ton_usd.toFixed(2)}</td>
                      <td className="py-3 px-3 text-cyan-300">{trn.vintage_year}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {trn.status}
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
      {/* TAB 46: Autonomous Drone Kinetic Countermeasure & RF Jamming Grid */}
      {activeTab === "drone_defense" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-red-950/40 via-slate-900 to-slate-950 border border-red-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-red-500/20 text-red-400 border border-red-500/30">
                  X-Band 3D AESA &amp; Passive RF Holography
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Crosshair className="w-3 h-3 text-red-400" />
                  Sub-Meter Geofenced Interdiction
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Crosshair className="w-5 h-5 text-red-400" />
                Autonomous Drone Kinetic Countermeasure &amp; RF Jamming Perimeter Grid
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Low-altitude airspace defense system protecting physical datacenter campuses against unauthorized aerial surveillance, RF interception, and kinetic drone payloads via directional microwave spoofing and net-capture interceptors.
              </p>
            </div>

            <button
              type="button"
              data-testid="neutralize-drone-btn"
              onClick={() => handleNeutralizeDroneTarget()}
              disabled={neutralizingDrone}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-red-600 to-rose-700 hover:from-red-500 hover:to-rose-600 text-white shadow-lg shadow-red-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${neutralizingDrone ? "animate-spin" : ""}`} />
              {neutralizingDrone ? "Neutralizing Target..." : "Neutralize Drone Incursion"}
            </button>
          </div>

          {/* Receipt Banner */}
          {droneReceipt && (
            <div
              data-testid="drone-neutralize-receipt"
              className="p-4 rounded-xl bg-red-950/30 border border-red-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-red-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Airspace Interception Receipt: {droneReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Perimeter: <span className="font-mono text-red-300 font-bold">{droneReceipt.perimeter_id}</span> | Target: <span className="font-mono text-slate-200">{droneReceipt.target_class}</span> | Countermeasure: <span className="font-mono text-red-400">{droneReceipt.countermeasure_type}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Threat neutralized and forced to controlled descent in designated containment recovery zone.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-red-500/20 text-red-300 border border-red-500/30 whitespace-nowrap">
                {droneReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Crosshair className="w-3.5 h-3.5 text-red-400" /> Sensor Turrets
              </span>
              <p className="text-2xl font-black text-red-300 font-mono">
                {dronePosture?.total_sensor_turrets ?? 32} Units
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {dronePosture?.radar_detection_band ?? "X-Band 3D AESA Radar"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Interdiction Rate
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {dronePosture?.airspace_interdiction_rate_pct ?? 99.97}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Average Lock: {dronePosture?.average_target_lock_latency_ms ?? 28.4} ms
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Radio className="w-3.5 h-3.5 text-purple-400" /> RF Jamming Channels
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                {dronePosture?.rf_jamming_channels ?? 64} Channels
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {dronePosture?.gps_spoofing_containment ?? "Sub-Meter Geocaged"}
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Target className="w-3.5 h-3.5 text-amber-400" /> Interceptor Drones
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {dronePosture?.kinetic_interceptor_drones ?? 16} Drones
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                Autonomous Launch Armed
              </span>
            </div>
          </div>

          {/* Defense Perimeters Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Crosshair className="w-4 h-4 text-red-400" />
                Airspace Defense Campus Perimeters &amp; Sensor Clusters
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {dronePerimeters.length} Protected Datacenter Campuses
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Perimeter ID</th>
                    <th className="pb-3 px-3">Campus Name</th>
                    <th className="pb-3 px-3">Coverage Radius</th>
                    <th className="pb-3 px-3">Sensor Turrets</th>
                    <th className="pb-3 px-3">Interceptors</th>
                    <th className="pb-3 px-3">RF Emitter Power</th>
                    <th className="pb-3 px-3 text-right">Defense Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dronePerimeters.map((perim) => (
                    <tr key={perim.perimeter_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{perim.perimeter_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{perim.campus_name}</td>
                      <td className="py-3 px-3 text-slate-300">{perim.coverage_radius_km} km</td>
                      <td className="py-3 px-3 text-red-300 font-bold">{perim.turrets_online} online</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{perim.active_interceptors} armed</td>
                      <td className="py-3 px-3 text-purple-300">{perim.rf_emitter_power_kw} kW</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {perim.status}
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
      {/* TAB 47: Geothermal Supercritical Steam HyperCore Datacenter Reactor */}
      {activeTab === "geothermal_datacenter" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-orange-950/40 via-slate-900 to-slate-950 border border-orange-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-orange-500/20 text-orange-400 border border-orange-500/30">
                  450°C Supercritical Magma-Boundary Borehole
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <Flame className="w-3 h-3 text-orange-400" />
                  Closed-Loop Thermodynamic Binary Cycle
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <Flame className="w-5 h-5 text-orange-400" />
                Geothermal Supercritical Steam HyperCore Datacenter Reactor
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Baseload zero-carbon energy harvesting and thermodynamic phase-change cooling powered directly by 4.8 km deep supercritical magma fracture boreholes, achieving an industry-leading 1.028 PUE.
              </p>
            </div>

            <button
              type="button"
              data-testid="modulate-geothermal-btn"
              onClick={() => handleModulateGeothermalReactor()}
              disabled={modulatingReactor}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-orange-500 to-amber-600 hover:from-orange-400 hover:to-amber-500 text-white shadow-lg shadow-orange-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${modulatingReactor ? "animate-spin" : ""}`} />
              {modulatingReactor ? "Modulating Reactor..." : "Modulate Borehole Turbine"}
            </button>
          </div>

          {/* Receipt Banner */}
          {geothermalReceipt && (
            <div
              data-testid="geothermal-modulate-receipt"
              className="p-4 rounded-xl bg-orange-950/30 border border-orange-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-orange-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Reactor Modulation Receipt: {geothermalReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Borehole: <span className="font-mono text-orange-300 font-bold">{geothermalReceipt.borehole_id}</span> | Throttle: <span className="font-mono text-emerald-400 font-bold">{geothermalReceipt.turbine_throttle_pct}%</span> | Generator Output: <span className="font-mono text-amber-300 font-bold">{geothermalReceipt.generator_output_mw} MW</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Supercritical steam pressure equilibrium maintained across deep subterranean loop.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-orange-500/20 text-orange-300 border border-orange-500/30 whitespace-nowrap">
                {geothermalReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Zap className="w-3.5 h-3.5 text-orange-400" /> Electrical Generation
              </span>
              <p className="text-2xl font-black text-orange-300 font-mono">
                {geothermalTelemetry?.total_electrical_generation_mw ?? 250} MW
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {geothermalTelemetry?.active_compute_load_mw ?? 195} MW Compute Load
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Activity className="w-3.5 h-3.5 text-emerald-400" /> Datacenter PUE
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {geothermalTelemetry?.power_usage_effectiveness_pue ?? 1.028}
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                0.0g CO2/kWh Zero-Carbon Baseload
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Flame className="w-3.5 h-3.5 text-amber-400" /> Steam Temperature
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                {geothermalTelemetry?.borehole_steam_temp_c ?? 450}°C
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                {geothermalTelemetry?.borehole_pressure_bar ?? 220.5} Bar Supercritical
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Deep Borehole Depth
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {geothermalTelemetry?.thermal_source_depth_km ?? 4.8} km
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Closed-Loop Binary Phase Change
              </span>
            </div>
          </div>

          {/* Boreholes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Flame className="w-4 h-4 text-orange-400" />
                Active Supercritical Geothermal Production Boreholes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {geothermalBoreholes.length} High-Enthalpy Deep Wells
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Borehole ID</th>
                    <th className="pb-3 px-3">Well Name</th>
                    <th className="pb-3 px-3">Depth</th>
                    <th className="pb-3 px-3">Steam Flow</th>
                    <th className="pb-3 px-3">Wellhead Temp</th>
                    <th className="pb-3 px-3">Turbine Output</th>
                    <th className="pb-3 px-3 text-right">Operational Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {geothermalBoreholes.map((bh) => (
                    <tr key={bh.borehole_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{bh.borehole_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{bh.name}</td>
                      <td className="py-3 px-3 text-slate-300">{bh.depth_m} m</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{bh.flow_rate_kg_s} kg/s</td>
                      <td className="py-3 px-3 text-orange-300 font-bold">{bh.wellhead_temp_c}°C</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{bh.turbine_output_mw} MW</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-500/10 text-orange-400 border border-orange-500/30">
                          {bh.status}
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
      {/* TAB 48: Decentralized Reinsurance Catastrophe Bond (Cat Bond) Syndicate */}
      {activeTab === "cat_bond_syndicate" && (
        <div className="space-y-6">
          {/* Header Action Banner */}
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-950 border border-amber-800/40 shadow-xl">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-400 border border-amber-500/30">
                  Parametric Smart Contract Underwriting
                </span>
                <span className="flex items-center gap-1 text-[11px] text-slate-400">
                  <ShieldAlert className="w-3 h-3 text-amber-400" />
                  Dual Space-Weather / USGS Consensus Oracles
                </span>
              </div>
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <ShieldAlert className="w-5 h-5 text-amber-400" />
                Decentralized Reinsurance Catastrophe Bond (Cat Bond) Syndicate
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Collateralized parametric catastrophe bond facility underwriting severe subsea cable cuts, G5 solar geomagnetic disturbances, and regional grid blackouts with instant oracle verification and zero loss ratio.
              </p>
            </div>

            <button
              type="button"
              data-testid="trigger-cat-bond-btn"
              onClick={() => handleTriggerParametricPayout()}
              disabled={triggeringParametric}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-500 to-orange-600 hover:from-amber-400 hover:to-orange-500 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${triggeringParametric ? "animate-spin" : ""}`} />
              {triggeringParametric ? "Evaluating Oracles..." : "Evaluate Parametric Triggers"}
            </button>
          </div>

          {/* Receipt Banner */}
          {catBondReceipt && (
            <div
              data-testid="cat-bond-receipt"
              className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                <div>
                  <h4 className="text-sm font-semibold text-white">
                    Parametric Evaluation Certificate: {catBondReceipt.receipt_id}
                  </h4>
                  <p className="text-xs text-slate-300 mt-0.5">
                    Target Bond: <span className="font-mono text-amber-300 font-bold">{catBondReceipt.bond_id}</span> | Action: <span className="text-slate-200 font-bold">{catBondReceipt.settlement_action}</span> | Net Drawdown: <span className="font-mono text-emerald-400 font-bold">${catBondReceipt.net_drawdown_usd.toFixed(2)}</span>
                  </p>
                  <p className="text-[11px] text-slate-400 mt-1">
                    Multi-vendor oracle consensus verified all sensor streams within nominal safety envelope. Principal collateral locked.
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                {catBondReceipt.status}
              </span>
            </div>
          )}

          {/* Metric Cards Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Underwriting Pool
              </span>
              <p className="text-2xl font-black text-amber-300 font-mono">
                ${((catBondSummary?.total_underwriting_capacity_usd || 350000000) / 1e6).toFixed(0)}M
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                100% Collateralized Sovereign Escrow
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <TrendingUp className="w-3.5 h-3.5 text-emerald-400" /> Coupon Yield
              </span>
              <p className="text-2xl font-black text-emerald-300 font-mono">
                {catBondSummary?.weighted_coupon_yield_pct ?? 6.25}%
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Weighted Sovereign Yield
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Historical Loss Ratio
              </span>
              <p className="text-2xl font-black text-cyan-300 font-mono">
                {catBondSummary?.loss_ratio_pct ?? 0.0}%
              </p>
              <span className="text-[10px] text-emerald-400 font-semibold">
                $0.00 Cumulative Claims Paid
              </span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
              <span className="text-xs text-slate-400 flex items-center gap-1.5">
                <Radio className="w-3.5 h-3.5 text-purple-400" /> Oracle Standard
              </span>
              <p className="text-2xl font-black text-purple-300 font-mono">
                ISDA Digital
              </p>
              <span className="text-[10px] text-slate-400 font-mono">
                Dual Space-Weather &amp; USGS Consensus
              </span>
            </div>
          </div>

          {/* Cat Bonds Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <ShieldAlert className="w-4 h-4 text-amber-400" />
                Collateralized Parametric Catastrophe Reinsurance Notes
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {catBonds.length} Active Parametric Tranches
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Bond ID</th>
                    <th className="pb-3 px-3">Peril Name</th>
                    <th className="pb-3 px-3">Principal (USD)</th>
                    <th className="pb-3 px-3">Coupon</th>
                    <th className="pb-3 px-3">Trigger Condition</th>
                    <th className="pb-3 px-3">Underwriter</th>
                    <th className="pb-3 px-3 text-right">Pool Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {catBonds.map((bond) => (
                    <tr key={bond.bond_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{bond.bond_id}</td>
                      <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{bond.peril_name}</td>
                      <td className="py-3 px-3 text-white font-bold">${(bond.principal_usd / 1e6).toFixed(0)}M</td>
                      <td className="py-3 px-3 text-emerald-300 font-bold">{bond.coupon_pct.toFixed(2)}%</td>
                      <td className="py-3 px-3 text-amber-300 font-sans text-[11px]">{bond.trigger_condition}</td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">{bond.underwriting_lead}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {bond.status}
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
      {/* TAB 49: Subsea Acoustic Sonar & Quantum Magnetometer Intrusion Grid */}
      {activeTab === "subsea_sonar" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900 to-slate-950 border border-cyan-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-cyan-500/20 text-cyan-400 border border-cyan-500/30">
                    Coherent Rayleigh DAS &amp; SQUID Magnetometers
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <Waves className="w-3 h-3 text-cyan-400" />
                    Deep-Abyssal Acoustic Sentinel
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Waves className="w-5 h-5 text-cyan-400" />
                  Subsea Acoustic Sonar &amp; Quantum Magnetometer Intrusion Grid
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Deep-ocean fiber optic cable surveillance and intrusion protection utilizing coherent Rayleigh distributed acoustic sensing (DAS) and quantum scalar magnetometers to detect submersibles, trawlers, and hostile physical tampering.
                </p>
              </div>

              <button
                type="button"
                data-testid="neutralize-subsea-btn"
                onClick={() => handleNeutralizeSubseaThreat()}
                disabled={neutralizingSubsea}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-cyan-600 to-blue-700 hover:from-cyan-500 hover:to-blue-600 text-white shadow-lg shadow-cyan-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${neutralizingSubsea ? "animate-spin" : ""}`} />
                {neutralizingSubsea ? "Neutralizing Threat..." : "Neutralize Subsea Threat"}
              </button>
            </div>

            {/* Receipt Banner */}
            {subseaReceipt && (
              <div
                data-testid="subsea-neutralize-receipt"
                className="p-4 rounded-xl bg-cyan-950/30 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Subsea Acoustic Mitigation Receipt: {subseaReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Protected Cable: <span className="font-mono text-cyan-300 font-bold">{subseaReceipt.cable_id}</span> | Signature: <span className="font-mono text-slate-200">{subseaReceipt.acoustic_signature}</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Acoustic repulsive array engaged and fiber optic distributed sensing locked in nominal equilibrium.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 whitespace-nowrap">
                  {subseaReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Waves className="w-3.5 h-3.5 text-cyan-400" /> Monitored Cables
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {((subseaPosture?.monitored_subsea_cables_km || 42500) / 1000).toFixed(1)}k km
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  {subseaPosture?.sensor_technology ? "Rayleigh DAS Fiber" : "42,500 km Coverage"}
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-emerald-400" /> Detection Probability
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {subseaPosture?.threat_detection_probability_pct ?? 99.98}%
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Localization: ±{subseaPosture?.mean_acoustic_localization_error_m ?? 1.4}m
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-purple-400" /> Acoustic Hydrophones
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {subseaPosture?.acoustic_hydrophone_nodes ?? 1280} Nodes
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Continuous Beamforming
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Target className="w-3.5 h-3.5 text-amber-400" /> Quantum Magnetometers
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {subseaPosture?.quantum_magnetometer_buoys ?? 320} Buoys
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  SQUID Anomaly Sentinel
                </span>
              </div>
            </div>

            {/* Subsea Cables Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Waves className="w-4 h-4 text-cyan-400" />
                  Monitored Subsea Optical Fiber Corridors
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {subseaCables.length} Strategic Global Trunks
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Cable ID</th>
                      <th className="pb-3 px-3">Corridor Name</th>
                      <th className="pb-3 px-3">Length</th>
                      <th className="pb-3 px-3">Hydrophones</th>
                      <th className="pb-3 px-3">Quantum Mag</th>
                      <th className="pb-3 px-3">Noise Floor</th>
                      <th className="pb-3 px-3 text-right">Shield Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {subseaCables.map((cable) => (
                      <tr key={cable.cable_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{cable.cable_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{cable.corridor_name}</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{cable.length_km} km</td>
                        <td className="py-3 px-3 text-purple-300">{cable.hydrophones_online} Nodes</td>
                        <td className="py-3 px-3 text-amber-300">{cable.quantum_mag_online} Sensors</td>
                        <td className="py-3 px-3 text-slate-300">{cable.acoustic_noise_floor_db} dB</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                            {cable.status}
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
      {/* TAB 50: Superconducting Magnetohydrodynamic (MHD) Seawater Cryo-Datacenter */}
      {activeTab === "mhd_cryo" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900 to-slate-950 border border-teal-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-teal-500/20 text-teal-400 border border-teal-500/30">
                    8.5 Tesla Superconducting Lorentz Convection
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <Anchor className="w-3 h-3 text-teal-400" />
                    Zero Mechanical Moving Parts
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Anchor className="w-5 h-5 text-teal-400" />
                  Superconducting Magnetohydrodynamic (MHD) Seawater Cryo-Datacenter
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Deep ocean-floor hypercompute clusters submerged at 3,200m depth cooled by silent superconducting magnetohydrodynamic seawater convection pumps, achieving 1.012 PUE with zero surface land usage.
                </p>
              </div>

              <button
                type="button"
                data-testid="modulate-mhd-btn"
                onClick={() => handleModulateMhdPump()}
                disabled={modulatingMhd}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-emerald-700 hover:from-teal-500 hover:to-emerald-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${modulatingMhd ? "animate-spin" : ""}`} />
                {modulatingMhd ? "Modulating Pump..." : "Modulate MHD Cryo Pump"}
              </button>
            </div>

            {/* Receipt Banner */}
            {mhdReceipt && (
              <div
                data-testid="mhd-modulate-receipt"
                className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      MHD Pump Modulation Receipt: {mhdReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Pod: <span className="font-mono text-teal-300 font-bold">{mhdReceipt.pod_id}</span> | Magnetic Field: <span className="font-mono text-emerald-400 font-bold">{mhdReceipt.target_magnetic_field_tesla} T</span> | Volumetric Flow: <span className="font-mono text-cyan-300 font-bold">{mhdReceipt.seawater_volumetric_flow_m3_s.toFixed(1)} m³/s</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Superconducting Lorentz force flux aligned. Cryogenic phase-change convection verified.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                  {mhdReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Anchor className="w-3.5 h-3.5 text-teal-400" /> Ocean Floor Depth
                </span>
                <p className="text-2xl font-black text-teal-300 font-mono">
                  {mhdTelemetry?.ocean_depth_m ?? 3200} m
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Ambient Sea Temp: {mhdTelemetry?.ambient_seawater_temp_c ?? 1.8}°C
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-emerald-400" /> Cooling PUE
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {mhdTelemetry?.cooling_pue ?? 1.012}
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Zero Moving Mechanical Parts
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-cyan-400" /> Coolant Temp
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {mhdTelemetry?.cryo_coolant_temp_c ?? -42.5}°C
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  MHD Flow: {mhdTelemetry?.seawater_volumetric_flow_m3_s ?? 1450} m³/s
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-purple-400" /> Magnetic Induction
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {mhdTelemetry?.mhd_pump_magnetic_field_tesla ?? 8.5} Tesla
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Stealth: {mhdTelemetry?.acoustic_stealth_db ?? 14.2} dB
                </span>
              </div>
            </div>

            {/* Abyssal Pods Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Anchor className="w-4 h-4 text-teal-400" />
                  Abyssal Ocean-Floor Cryo-Compute Pods
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {mhdPods.length} Superconducting Submerged Pods
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Pod ID</th>
                      <th className="pb-3 px-3">Pod Name</th>
                      <th className="pb-3 px-3">Depth</th>
                      <th className="pb-3 px-3">Capacity</th>
                      <th className="pb-3 px-3">Coolant Temp</th>
                      <th className="pb-3 px-3">Lorentz B-Field</th>
                      <th className="pb-3 px-3 text-right">Cooling State</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {mhdPods.map((pod) => (
                      <tr key={pod.pod_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{pod.pod_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{pod.name}</td>
                        <td className="py-3 px-3 text-slate-300">{pod.depth_m} m</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{pod.compute_capacity_mw} MW</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{pod.coolant_temp_c}°C</td>
                        <td className="py-3 px-3 text-purple-300 font-bold">{pod.magnetic_field_t} T</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                            {pod.status}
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
      {/* TAB 51: Algorithmic Sovereign Debt Restructuring & Bilateral CDS Clearinghouse */}
      {activeTab === "sovereign_cds" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900 to-slate-950 border border-indigo-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-indigo-500/20 text-indigo-400 border border-indigo-500/30">
                    2014 ISDA Sovereign Protocol ZK-Clearing
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <Scale className="w-3 h-3 text-indigo-400" />
                    Multilateral Netting Compression
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Scale className="w-5 h-5 text-indigo-400" />
                  Algorithmic Sovereign Debt Restructuring &amp; Bilateral CDS Clearinghouse
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Cross-border credit default swap multilateral netting clearinghouse providing institutional risk hedging against sovereign debt restructuring events with algorithmic mark-to-market collateral rebalancing.
                </p>
              </div>

              <button
                type="button"
                data-testid="rebalance-cds-btn"
                onClick={() => handleRebalanceCdsMargin()}
                disabled={rebalancingCds}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-indigo-600 to-violet-700 hover:from-indigo-500 hover:to-violet-600 text-white shadow-lg shadow-indigo-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${rebalancingCds ? "animate-spin" : ""}`} />
                {rebalancingCds ? "Rebalancing Margin..." : "Rebalance Variation Margin"}
              </button>
            </div>

            {/* Receipt Banner */}
            {cdsReceipt && (
              <div
                data-testid="cds-rebalance-receipt"
                className="p-4 rounded-xl bg-indigo-950/30 border border-indigo-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-indigo-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Sovereign CDS Rebalance Receipt: {cdsReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Target Swap: <span className="font-mono text-indigo-300 font-bold">{cdsReceipt.swap_id}</span> | Variation Margin Applied: <span className="font-mono text-emerald-400 font-bold">${(cdsReceipt.variation_margin_applied_usd / 1e6).toFixed(1)}M</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Multilateral netting cycle completed. Bilateral margin collateral rebalanced with zero counterparty leakage.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 whitespace-nowrap">
                  {cdsReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-indigo-400" /> Gross Notional Cleared
                </span>
                <p className="text-2xl font-black text-indigo-300 font-mono">
                  ${((cdsSummary?.total_gross_notional_usd || 12500000000) / 1e9).toFixed(1)}B
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Netted: ${( (cdsSummary?.netted_exposure_usd || 840000000) / 1e6).toFixed(0)}M Exposure
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <TrendingUp className="w-3.5 h-3.5 text-emerald-400" /> Netting Efficiency
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {cdsSummary?.multilateral_netting_efficiency_pct ?? 93.28}%
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Multilateral Compression
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Collateral Ratio
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {cdsSummary?.clearinghouse_collateral_ratio_pct ?? 220.24}%
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Escrow: ${( (cdsSummary?.initial_margin_in_escrow_usd || 1850000000) / 1e9).toFixed(2)}B
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-purple-400" /> Daily Settled Margin
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  ${((cdsSummary?.daily_variation_margin_settled_usd || 24500000) / 1e6).toFixed(1)}M
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  ISDA 2014 Sovereign Protocol
                </span>
              </div>
            </div>

            {/* Cleared Swaps Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Scale className="w-4 h-4 text-indigo-400" />
                  Cleared Sovereign Credit Default Swap Portfolios
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {cdsSwaps.length} Active Cleared Bilateral Swaps
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Swap ID</th>
                      <th className="pb-3 px-3">Reference Sovereign Entity</th>
                      <th className="pb-3 px-3">Gross Notional</th>
                      <th className="pb-3 px-3">Tenor</th>
                      <th className="pb-3 px-3">Spread (bps)</th>
                      <th className="pb-3 px-3">Margin Escrow</th>
                      <th className="pb-3 px-3 text-right">Clearing Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {cdsSwaps.map((swp) => (
                      <tr key={swp.swap_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{swp.swap_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{swp.reference_entity}</td>
                        <td className="py-3 px-3 text-indigo-300 font-bold">${(swp.gross_notional_usd / 1e9).toFixed(1)}B</td>
                        <td className="py-3 px-3 text-slate-300">{swp.tenor}</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{swp.spread_bps} bps</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">${(swp.margin_collateral_usd / 1e6).toFixed(0)}M</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                            {swp.clearing_status}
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
      {/* TAB 52: Stratospheric High-Altitude Pseudo-Satellite (HAPS) Surveillance Dome */}
      {activeTab === "haps_surveillance" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900 to-slate-950 border border-sky-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-400 border border-sky-500/30">
                    65,000 FT Persistent Station-Keeping Dome
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <Compass className="w-3 h-3 text-sky-400" />
                    40 GHz Ultra-Wideband SIGINT Array
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Compass className="w-5 h-5 text-sky-400" />
                  Stratospheric High-Altitude Pseudo-Satellite (HAPS) Surveillance Dome
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Persistent stratospheric optical and RF surveillance dome providing wide-area 4.5cm GSD ground resolution and optical laser interlinks across 450,000 sq km of airspace.
                </p>
              </div>

              <button
                type="button"
                data-testid="task-haps-btn"
                onClick={() => handleTaskHapsOrbit()}
                disabled={taskingHaps}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${taskingHaps ? "animate-spin" : ""}`} />
                {taskingHaps ? "Tasking Airship..." : "Task HAPS Orbit Reconnaissance"}
              </button>
            </div>

            {/* Receipt Banner */}
            {hapsReceipt && (
              <div
                data-testid="haps-task-receipt"
                className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      HAPS Reconnaissance Tasking Receipt: {hapsReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Platform: <span className="font-mono text-sky-300 font-bold">{hapsReceipt.platform_id}</span> | Target Corridor: <span className="font-mono text-slate-200">{hapsReceipt.target_corridor}</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Stratospheric laser interlinks locked and 40GHz SIGINT sweep initiated over operational theater.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                  {hapsReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Compass className="w-3.5 h-3.5 text-sky-400" /> Operating Altitude
                </span>
                <p className="text-2xl font-black text-sky-300 font-mono">
                  {(hapsPosture?.operating_altitude_ft ?? 65000).toLocaleString()} ft
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Duration: {hapsPosture?.persistent_station_duration_days ?? 120} Days
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Target className="w-3.5 h-3.5 text-emerald-400" /> Ground Resolution
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {hapsPosture?.resolution_ground_gsd_cm ?? 4.5} cm GSD
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Aperture: {((hapsPosture?.coverage_aperture_sq_km || 450000) / 1000).toFixed(0)}k km²
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-purple-400" /> Active Airships
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {hapsPosture?.active_haps_airships ?? 16} Stations
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  {hapsPosture?.optical_laser_crosslinks ?? 48} Laser Crosslinks
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> SIGINT Spectrum
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  40.0 GHz
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Ultra-Wideband Sweep
                </span>
              </div>
            </div>

            {/* Platforms Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Compass className="w-4 h-4 text-sky-400" />
                  Stratospheric HAPS Persistent Airborne Platforms
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {hapsPlatforms.length} Stratospheric Airborne Platforms
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Platform ID</th>
                      <th className="pb-3 px-3">Callsign</th>
                      <th className="pb-3 px-3">Corridor</th>
                      <th className="pb-3 px-3">Altitude</th>
                      <th className="pb-3 px-3">Laser Crosslinks</th>
                      <th className="pb-3 px-3">Solar Battery</th>
                      <th className="pb-3 px-3 text-right">Flight Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {hapsPlatforms.map((plt) => (
                      <tr key={plt.platform_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{plt.platform_id}</td>
                        <td className="py-3 px-3 text-sky-300 font-sans text-[11px] font-bold">{plt.callsign}</td>
                        <td className="py-3 px-3 text-slate-200 text-[11px]">{plt.station_corridor}</td>
                        <td className="py-3 px-3 text-slate-300">{plt.altitude_ft.toLocaleString()} ft</td>
                        <td className="py-3 px-3 text-purple-300 font-bold">{plt.optical_crosslinks_online} Active</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{plt.solar_battery_charge_pct}%</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                            {plt.status}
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
      {/* TAB 53: Fusion Tokamak Direct Plasma Toroid HyperGrid Datacenter Reactor */}
      {activeTab === "fusion_tokamak" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900 to-slate-950 border border-rose-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-rose-500/20 text-rose-400 border border-rose-500/30">
                    145M°C Toroidal Burning Plasma Confinement
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <SunMedium className="w-3 h-3 text-rose-400" />
                    520 MW Net Baseload Clean Energy
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <SunMedium className="w-5 h-5 text-rose-400" />
                  Fusion Tokamak Direct Plasma Toroid HyperGrid Datacenter Reactor
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Gigawatt-class magnetic confinement fusion power generation delivering continuous 520 MW net electrical baseload energy at Q-factor 14.2, fueling hyperscale AI compute clusters at 1.018 PUE.
                </p>
              </div>

              <button
                type="button"
                data-testid="modulate-tokamak-btn"
                onClick={() => handleModulateTokamakPlasma()}
                disabled={modulatingFusion}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-rose-600 to-amber-700 hover:from-rose-500 hover:to-amber-600 text-white shadow-lg shadow-rose-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${modulatingFusion ? "animate-spin" : ""}`} />
                {modulatingFusion ? "Modulating Torus..." : "Modulate Tokamak Plasma"}
              </button>
            </div>

            {/* Receipt Banner */}
            {fusionReceipt && (
              <div
                data-testid="tokamak-modulate-receipt"
                className="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-rose-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Tokamak Toroidal Plasma Modulation Receipt: {fusionReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Reactor: <span className="font-mono text-rose-300 font-bold">{fusionReceipt.reactor_id}</span> | Throttle: <span className="font-mono text-emerald-400 font-bold">{fusionReceipt.plasma_throttle_pct}%</span> | Net Output: <span className="font-mono text-amber-300 font-bold">{fusionReceipt.net_output_mw} MW</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Toroidal field coils energized to 13.5 Tesla. Alpha-particle self-heating equilibrium stabilized.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30 whitespace-nowrap">
                  {fusionReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <SunMedium className="w-3.5 h-3.5 text-rose-400" /> Core Plasma Temp
                </span>
                <p className="text-2xl font-black text-rose-300 font-mono">
                  {fusionTelemetry?.plasma_core_temp_million_c ?? 145}M °C
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Tau Confinement: {fusionTelemetry?.confinement_time_tau_s ?? 4.85}s
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-amber-400" /> Net Electrical Output
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {fusionTelemetry?.net_electrical_output_mw ?? 520} MW
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Compute Load: {fusionTelemetry?.active_datacenter_load_mw ?? 420} MW
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-emerald-400" /> Fusion Q-Factor
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  Q = {fusionTelemetry?.fusion_gain_q_factor ?? 14.2}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Thermal Gen: {fusionTelemetry?.total_thermal_generation_mw ?? 750} MW
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Toroidal B-Field
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {fusionTelemetry?.magnetic_toroidal_field_tesla ?? 13.5} Tesla
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  PUE: {fusionTelemetry?.power_usage_effectiveness_pue ?? 1.018}
                </span>
              </div>
            </div>

            {/* Reactors Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <SunMedium className="w-4 h-4 text-rose-400" />
                  High-Field Toroidal Magnetic Confinement Fusion Reacting Torus Modules
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {fusionReactors.length} Burning Plasma Torus Modules
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Reactor ID</th>
                      <th className="pb-3 px-3">Module Name</th>
                      <th className="pb-3 px-3">Core Temp</th>
                      <th className="pb-3 px-3">Toroidal Field</th>
                      <th className="pb-3 px-3">Q-Gain</th>
                      <th className="pb-3 px-3">Net Output</th>
                      <th className="pb-3 px-3 text-right">Plasma State</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {fusionReactors.map((rct) => (
                      <tr key={rct.reactor_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{rct.reactor_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{rct.name}</td>
                        <td className="py-3 px-3 text-rose-300 font-bold">{rct.core_temp_m_c}M °C</td>
                        <td className="py-3 px-3 text-cyan-300">{rct.toroidal_field_tesla} T</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">Q = {rct.fusion_q_gain}</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{rct.net_output_mw} MW</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                            {rct.status}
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
      {/* TAB 54: Central Bank Digital Currency (CBDC) Cross-Border Instant RTGS Liquidity Bridge */}
      {activeTab === "cbdc_liquidity" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 border border-emerald-800/40 shadow-xl">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                    BIS Project mBridge &amp; ISO 20022 Standard
                  </span>
                  <span className="flex items-center gap-1 text-[11px] text-slate-400">
                    <DollarSign className="w-3 h-3 text-emerald-400" />
                    Atomic Payment-Versus-Payment (PvP) Finality
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <DollarSign className="w-5 h-5 text-emerald-400" />
                  Central Bank Digital Currency (CBDC) Cross-Border Instant RTGS Liquidity Bridge
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Decentralized multi-central-bank atomic RTGS liquidity rail interconnecting FedNow, Eurosystem, and mBridge CBDCs with 14.8ms average latency and zero counterparty slippage.
                </p>
              </div>

              <button
                type="button"
                data-testid="settle-cbdc-btn"
                onClick={() => handleSettleCbdcTransfer()}
                disabled={settlingCbdc}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${settlingCbdc ? "animate-spin" : ""}`} />
                {settlingCbdc ? "Settling Atomic Transfer..." : "Settle Atomic RTGS Transfer"}
              </button>
            </div>

            {/* Receipt Banner */}
            {cbdcReceipt && (
              <div
                data-testid="cbdc-settle-receipt"
                className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      CBDC Cross-Border Atomic Settlement Receipt: {cbdcReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Corridor: <span className="font-mono text-emerald-300 font-bold">{cbdcReceipt.corridor_id}</span> | Settled Amount: <span className="font-mono text-amber-300 font-bold">${(cbdcReceipt.settled_amount_usd / 1e6).toFixed(1)}M USD</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Payment-versus-Payment (PvP) cryptographic finality locked across participating central bank ledgers.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                  {cbdcReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-emerald-400" /> Daily Settlement Volume
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  ${((cbdcSummary?.daily_settlement_volume_usd || 18500000000) / 1e9).toFixed(1)}B
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Escrow: ${( (cbdcSummary?.collateral_pool_in_escrow_usd || 4200000000) / 1e9).toFixed(1)}B Collateral
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-cyan-400" /> Settlement Latency
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {cbdcSummary?.average_settlement_latency_ms ?? 14.8} ms
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Zero Counterparty Slippage
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Building className="w-3.5 h-3.5 text-purple-400" /> Connected Central Banks
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {cbdcSummary?.connected_central_banks ?? 12} Banks
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  {cbdcSummary?.active_cbdc_corridors ?? 6} Active Corridors
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-amber-400" /> PvP Guarantee
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  Atomic
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Project mBridge Compliant
                </span>
              </div>
            </div>

            {/* Corridors Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <DollarSign className="w-4 h-4 text-emerald-400" />
                  Connected Multi-CBDC Cross-Border Liquidity Corridors
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {cbdcCorridors.length} Active Cross-Border CBDC Rails
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Corridor ID</th>
                      <th className="pb-3 px-3">Currency Pair</th>
                      <th className="pb-3 px-3">Central Banks</th>
                      <th className="pb-3 px-3">Daily Volume</th>
                      <th className="pb-3 px-3">Latency</th>
                      <th className="pb-3 px-3">Liquidity Pool</th>
                      <th className="pb-3 px-3 text-right">PvP Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {cbdcCorridors.map((crd) => (
                      <tr key={crd.corridor_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{crd.corridor_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{crd.currency_pair}</td>
                        <td className="py-3 px-3 text-slate-300 text-[11px] font-sans">{crd.central_banks}</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">${(crd.daily_volume_usd / 1e9).toFixed(1)}B</td>
                        <td className="py-3 px-3 text-cyan-300">{crd.settlement_latency_ms} ms</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">${(crd.liquidity_pool_usd / 1e6).toFixed(0)}M</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                            {crd.pvp_status}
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
      {/* TAB 55: Planetary Atmospheric Aerosol LiDAR & Turbulence Compensator Mesh */}
      {activeTab === "atmospheric_lidar" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900 to-slate-950 border border-sky-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-sky-500/20 text-sky-300 border border-sky-500/30">
                    DIRECTIVE 55: ATMOSPHERIC DEFENSE
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {lidarPosture?.status ?? "ACTIVE_ATMOSPHERIC_ADAPTIVE_OPTICS_LOCKED"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Compass className="w-5 h-5 text-sky-400" />
                  Planetary Atmospheric Aerosol LiDAR &amp; Turbulence Compensator Mesh
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Adaptive high-powered sodium laser guide star array compensating optical turbulence (Strehl &gt; 0.90) across orbital and stratospheric free-space optical downlinks.
                </p>
              </div>

              <button
                type="button"
                data-testid="compensate-lidar-btn"
                onClick={() => handleCompensateLidarBeam()}
                disabled={compensatingLidar}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-sky-600 to-blue-700 hover:from-sky-500 hover:to-blue-600 text-white shadow-lg shadow-sky-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${compensatingLidar ? "animate-spin" : ""}`} />
                {compensatingLidar ? "Compensating Beam..." : "Compensate Atmospheric Turbulence"}
              </button>
            </div>

            {/* Receipt Banner */}
            {lidarReceipt && (
              <div
                data-testid="lidar-compensate-receipt"
                className="p-4 rounded-xl bg-sky-950/30 border border-sky-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-sky-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Atmospheric Beam Compensation Receipt: {lidarReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Station: <span className="font-mono text-sky-300 font-bold">{lidarReceipt.station_id}</span> | Deformable Actuators: <span className="font-mono text-slate-200">{lidarReceipt.deformable_actuators}</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Adaptive optics deformable mirror calibrated at 2.8 kHz bandwidth; Strehl ratio restored above nominal threshold.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-sky-500/20 text-sky-300 border border-sky-500/30 whitespace-nowrap">
                  {lidarReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Guide Star Wavelength
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {lidarPosture?.guide_star_laser_wavelength_nm ?? 589.0} nm
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Sodium D2 Resonance Line
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-emerald-400" /> Strehl Ratio
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  S = {lidarPosture?.atmospheric_strehl_ratio ?? 0.912}
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Coherence r0: {lidarPosture?.optical_turbulence_coherence_r0_cm ?? 18.4} cm
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-sky-400" /> Active Stations
                </span>
                <p className="text-2xl font-black text-sky-300 font-mono">
                  {lidarPosture?.active_lidar_stations ?? 14} Observatories
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Laser Power: {lidarPosture?.laser_power_kw ?? 45.0} kW
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-purple-400" /> AO Bandwidth
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {lidarPosture?.bandwidth_khz ?? 2.8} kHz
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Isoplanatic: {lidarPosture?.isoplanatic_angle_arcsec ?? 4.2} arcsec
                </span>
              </div>
            </div>

            {/* Stations Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Compass className="w-4 h-4 text-sky-400" />
                  High-Altitude Adaptive Optics Sodium Guide Star Observatories
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {lidarStations.length} Optical Turbulence Sounding Stations
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Station ID</th>
                      <th className="pb-3 px-3">Observatory Name</th>
                      <th className="pb-3 px-3">Elevation</th>
                      <th className="pb-3 px-3">Laser Power</th>
                      <th className="pb-3 px-3">Strehl</th>
                      <th className="pb-3 px-3">Tracking Target</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {lidarStations.map((stn) => (
                      <tr key={stn.station_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{stn.station_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{stn.name}</td>
                        <td className="py-3 px-3 text-slate-300">{stn.elevation_m} m</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{stn.laser_power_kw} kW</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{stn.strehl_ratio}</td>
                        <td className="py-3 px-3 text-cyan-300 font-sans text-[11px]">{stn.tracking_target}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-sky-500/10 text-sky-400 border border-sky-500/30">
                            {stn.status}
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
      {/* TAB 56: Penning-Trap Positronium Antimatter Catalyzed Micro-Fusion Turbine */}
      {activeTab === "antimatter_trap" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900 to-slate-950 border border-violet-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                    DIRECTIVE 56: ANTIMATTER TURBINE
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {antimatterTelemetry?.status ?? "CRYOGENIC_PENNING_TRAP_CONFINEMENT_NOMINAL"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Zap className="w-5 h-5 text-violet-400" />
                  Penning-Trap Positronium Antimatter Catalyzed Micro-Fusion Turbine
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Ultra-high vacuum Penning magnetic traps confining 840B positrons at 15 mK, providing 2.45 GW pulsed micro-fusion peak power shaving with 96.8% net electrical efficiency.
                </p>
              </div>

              <button
                type="button"
                data-testid="pulse-antimatter-btn"
                onClick={() => handlePulseAntimatterTurbine()}
                disabled={pulsingAntimatter}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-purple-700 hover:from-violet-500 hover:to-purple-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <Zap className={`w-3.5 h-3.5 ${pulsingAntimatter ? "animate-spin" : ""}`} />
                {pulsingAntimatter ? "Injecting Antimatter..." : "Trigger Micro-Fusion Pulse"}
              </button>
            </div>

            {/* Receipt Banner */}
            {antimatterReceipt && (
              <div
                data-testid="antimatter-pulse-receipt"
                className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Antimatter Micro-Fusion Pulse Receipt: {antimatterReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Trap: <span className="font-mono text-violet-300 font-bold">{antimatterReceipt.trap_id}</span> | Annihilated: <span className="font-mono text-slate-200">{antimatterReceipt.positrons_annihilated.toExponential(2)} positrons</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Pulsed micro-fusion burst delivered 2.45 GW instantaneous peak shaving into datacenter grid buses.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                  {antimatterReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-violet-400" /> Positron Inventory
                </span>
                <p className="text-2xl font-black text-violet-300 font-mono">
                  {((antimatterTelemetry?.current_positron_count || 8.4e11) / 1e9).toFixed(0)}B e+
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Capacity: {((antimatterTelemetry?.positron_storage_capacity || 1.2e12) / 1e9).toFixed(0)}B
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-amber-400" /> Peak Shaving Power
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {antimatterTelemetry?.microfusion_peak_power_gw ?? 2.45} GW
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Efficiency: {antimatterTelemetry?.net_power_efficiency_pct ?? 96.8}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-cyan-400" /> Magnetic Trap Field
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {antimatterTelemetry?.trap_magnetic_field_tesla ?? 9.5} Tesla
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Vacuum: 1.4e-14 Torr
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <SunMedium className="w-3.5 h-3.5 text-rose-400" /> Cryogenic Temp
                </span>
                <p className="text-2xl font-black text-rose-300 font-mono">
                  {((antimatterTelemetry?.cooling_temperature_kelvin ?? 0.015) * 1000).toFixed(0)} mK
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Half-Life: {antimatterTelemetry?.storage_half_life_days ?? 420} Days
                </span>
              </div>
            </div>

            {/* Traps Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Zap className="w-4 h-4 text-violet-400" />
                  Cryogenic Penning-Trap Ultra-High Vacuum Positron Reservoirs
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {antimatterTraps.length} Superconducting Penning Co-Traps
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Trap ID</th>
                      <th className="pb-3 px-3">Module Name</th>
                      <th className="pb-3 px-3">Positron Count</th>
                      <th className="pb-3 px-3">B-Field</th>
                      <th className="pb-3 px-3">Potential</th>
                      <th className="pb-3 px-3">Cryo Temp</th>
                      <th className="pb-3 px-3 text-right">State</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {antimatterTraps.map((trp) => (
                      <tr key={trp.trap_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{trp.trap_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{trp.name}</td>
                        <td className="py-3 px-3 text-violet-300 font-bold">{((trp.positron_inventory) / 1e9).toFixed(0)}B e+</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{trp.magnetic_field_tesla} T</td>
                        <td className="py-3 px-3 text-slate-300">{trp.electrode_potential_volts} V</td>
                        <td className="py-3 px-3 text-rose-300 font-bold">{(trp.cryo_temp_kelvin * 1000).toFixed(0)} mK</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                            {trp.status}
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
      {/* TAB 57: Sovereign Wealth Fund (SWF) Algorithmic Macro-Allocation Matrix */}
      {activeTab === "sovereign_wealth" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-950 border border-amber-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                    DIRECTIVE 57: SOVEREIGN CAPITAL
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {swfSummary?.status ?? "SOVEREIGN_MACRO_ALLOCATION_OPTIMAL"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <DollarSign className="w-5 h-5 text-amber-400" />
                  Sovereign Wealth Fund (SWF) Algorithmic Macro-Allocation Matrix
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Multi-trillion dollar algorithmic sovereign asset allocator coordinating $3.45T across 18 state funds with sub-0.12 bps market impact and dynamic macro-hedging.
                </p>
              </div>

              <button
                type="button"
                data-testid="rebalance-swf-btn"
                onClick={() => handleRebalanceSwfPortfolio()}
                disabled={rebalancingSwf}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-700 hover:from-amber-500 hover:to-yellow-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${rebalancingSwf ? "animate-spin" : ""}`} />
                {rebalancingSwf ? "Rebalancing SWF..." : "Rebalance Sovereign Macro Portfolio"}
              </button>
            </div>

            {/* Receipt Banner */}
            {swfReceipt && (
              <div
                data-testid="swf-rebalance-receipt"
                className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Sovereign Wealth Rebalance Receipt: {swfReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Allocation: <span className="font-mono text-amber-300 font-bold">{swfReceipt.allocation_id}</span> | Rebalanced: <span className="font-mono text-slate-200">${(swfReceipt.rebalance_amount_usd / 1e9).toFixed(2)}B</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Algorithmic macro cross-asset rebalance settled via dark liquidity crossing; zero market impact verified.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                  {swfReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Total Sovereign AUM
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  ${((swfSummary?.total_sovereign_aum_usd || 3.45e12) / 1e12).toFixed(2)}T USD
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  {swfSummary?.participating_funds ?? 18} Participating Funds
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-emerald-400" /> Daily Capacity
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  ${((swfSummary?.daily_rebalance_capacity_usd || 45e9) / 1e9).toFixed(0)}B / Day
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Max Impact: {swfSummary?.maximum_market_impact_bps ?? 0.12} bps
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Compass className="w-3.5 h-3.5 text-cyan-400" /> Sharpe Ratio
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  SR = {swfSummary?.sharpe_ratio_composite ?? 2.84}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Correlations: {swfSummary?.cross_asset_correlations_tracked ?? 1420} Pairs
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-green-400" /> ESG Sovereignty
                </span>
                <p className="text-2xl font-black text-green-300 font-mono">
                  {swfSummary?.esg_sovereign_compliance_score ?? 98.6} / 100
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  UN PRI Sovereign Compliant
                </span>
              </div>
            </div>

            {/* Allocations Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <DollarSign className="w-4 h-4 text-amber-400" />
                  Institutional Sovereign Multi-Trillion Strategic Asset Allocations
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {swfAllocations.length} Strategic Sovereign Portfolios
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Allocation ID</th>
                      <th className="pb-3 px-3">Asset Class Portfolio</th>
                      <th className="pb-3 px-3">Target %</th>
                      <th className="pb-3 px-3">Current %</th>
                      <th className="pb-3 px-3">Notional AUM</th>
                      <th className="pb-3 px-3">Hedging Instrument</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {swfAllocations.map((alc) => (
                      <tr key={alc.allocation_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{alc.allocation_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{alc.asset_class}</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{alc.sovereign_target_pct}%</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{alc.current_allocation_pct}%</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">${(alc.notional_aum_usd / 1e9).toFixed(0)}B</td>
                        <td className="py-3 px-3 text-slate-300 text-[11px] font-sans">{alc.hedging_instrument}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                            {alc.status}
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
      {/* TAB 58: Orbital Space-Based Solar Power (SBSP) Microwave Rectenna Array */}
      {activeTab === "space_solar_rectenna" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-950 border border-amber-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-amber-500/20 text-amber-300 border border-amber-500/30">
                    DIRECTIVE 58: SPACE SOLAR RECTENNA
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {spaceSolarTelemetry?.status ?? "GEOSTATIONARY_MICROWAVE_DOWNLINK_LOCKED"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <SunMedium className="w-5 h-5 text-amber-400" />
                  Orbital Space-Based Solar Power (SBSP) Microwave Rectenna Array
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Geostationary 12.5 GW solar collection array transmitting 5.8 GHz phased microwave beams down to terrestrial rectenna fields with 84.6% direct AC/DC grid conversion efficiency.
                </p>
              </div>

              <button
                type="button"
                data-testid="steer-rectenna-btn"
                onClick={() => handleSteerRectennaBeam()}
                disabled={steeringRectenna}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-amber-600 to-yellow-700 hover:from-amber-500 hover:to-yellow-600 text-white shadow-lg shadow-amber-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${steeringRectenna ? "animate-spin" : ""}`} />
                {steeringRectenna ? "Steering Microwave Vector..." : "Steer SBSP Microwave Beam"}
              </button>
            </div>

            {/* Receipt Banner */}
            {rectennaReceipt && (
              <div
                data-testid="rectenna-steer-receipt"
                className="p-4 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      SBSP Microwave Beam Steering Receipt: {rectennaReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Array: <span className="font-mono text-amber-300 font-bold">{rectennaReceipt.array_id}</span> | Beam Shift: <span className="font-mono text-slate-200">{rectennaReceipt.phase_shift_deg}Â°</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Orbital phased array aligned to rectenna bore axis; continuous {rectennaReceipt.power_delivered_gw} GW baseload power flowing to regional grid intertie.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 whitespace-nowrap">
                  {rectennaReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <SunMedium className="w-3.5 h-3.5 text-amber-400" /> Orbital Solar Capacity
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {spaceSolarTelemetry?.orbital_solar_capacity_gw ?? 12.5} GW
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Aperture: {spaceSolarTelemetry?.phased_array_aperture_km ?? 1.2} km Phased Array
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Zap className="w-3.5 h-3.5 text-emerald-400" /> Terrestrial Power
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {spaceSolarTelemetry?.delivered_terrestrial_power_gw ?? 10.2} GW
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Efficiency: {spaceSolarTelemetry?.rectenna_ground_conversion_efficiency_pct ?? 84.6}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-cyan-400" /> Microwave Frequency
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {spaceSolarTelemetry?.downlink_frequency_ghz ?? 5.8} GHz
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Loss: {spaceSolarTelemetry?.atmospheric_penetration_loss_pct ?? 1.8}% (All-Weather)
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-purple-400" /> Active Rectenna Farms
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {spaceSolarTelemetry?.active_rectenna_farms ?? 8} Stations
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  24/7 Orbital Baseload
                </span>
              </div>
            </div>

            {/* Arrays Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <SunMedium className="w-4 h-4 text-amber-400" />
                  Terrestrial Phased-Array Microwave Conversion Rectenna Farms
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {rectennaArrays.length} Terrestrial Rectenna Arrays
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Array ID</th>
                      <th className="pb-3 px-3">Farm Name</th>
                      <th className="pb-3 px-3">Surface Area</th>
                      <th className="pb-3 px-3">Capacity</th>
                      <th className="pb-3 px-3">Delivered</th>
                      <th className="pb-3 px-3">Intertie</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {rectennaArrays.map((arr) => (
                      <tr key={arr.array_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{arr.array_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{arr.name}</td>
                        <td className="py-3 px-3 text-slate-300">{arr.surface_area_sq_km} kmÂ²</td>
                        <td className="py-3 px-3 text-cyan-300 font-bold">{arr.reception_capacity_gw} GW</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{arr.current_output_gw} GW</td>
                        <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">{arr.grid_intertie}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30">
                            {arr.status}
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
      {/* TAB 59: Fault-Tolerant Quantum Cryptanalytic Verification Sandbox */}
      {activeTab === "quantum_cryptanalytic" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 border border-emerald-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                    DIRECTIVE 59: QUANTUM RESILIENCE
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {pqcPosture?.status ?? "FAULT_TOLERANT_EMULATION_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <ShieldCheck className="w-5 h-5 text-emerald-400" />
                  Fault-Tolerant Quantum Cryptanalytic Verification Sandbox
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Simulating 4,096 fault-tolerant logical qubits across distance-27 surface codes to stress-test FIPS 203/204/205 post-quantum lattice primitives with live key re-ratcheting.
                </p>
              </div>

              <button
                type="button"
                data-testid="reratchet-pqc-btn"
                onClick={() => handleReratchetPqcKeys()}
                disabled={reratchetingPqc}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white shadow-lg shadow-emerald-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${reratchetingPqc ? "animate-spin" : ""}`} />
                {reratchetingPqc ? "Rotating Ephemeral PQC Keys..." : "Re-Ratchet Post-Quantum Keys"}
              </button>
            </div>

            {/* Receipt Banner */}
            {pqcReceipt && (
              <div
                data-testid="pqc-reratchet-receipt"
                className="p-4 rounded-xl bg-emerald-950/30 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Post-Quantum Key Re-Ratchet Receipt: {pqcReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Algorithm: <span className="font-mono text-emerald-300 font-bold">{pqcReceipt.algorithm_id}</span> | Epoch Index: <span className="font-mono text-slate-200">#{pqcReceipt.epoch_rotation_index}</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Forward secrecy ratcheted with 256-bit quantum entropy; lattice vectors re-randomized across all active mesh nodes.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 whitespace-nowrap">
                  {pqcReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Emulated Logical Qubits
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {(pqcPosture?.logical_qubits_emulated ?? 4096).toLocaleString()} Qubits
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Surface Code d = {pqcPosture?.simulated_surface_code_distance ?? 27}
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-teal-400" /> Kyber Lattice Dim
                </span>
                <p className="text-2xl font-black text-teal-300 font-mono">
                  k = {pqcPosture?.kyber_lattice_dimension ?? 1024}
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  FIPS 203 Level 5 Security
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Compass className="w-3.5 h-3.5 text-cyan-400" /> Physical Error Threshold
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {pqcPosture?.physical_error_rate_threshold ?? 0.001}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Fault-Tolerant Regime
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <RefreshCw className="w-3.5 h-3.5 text-purple-400" /> Auto Re-Ratchet
                </span>
                <p className="text-2xl font-black text-purple-300 font-mono">
                  {pqcPosture?.automated_reratchet_interval_s ?? 300}s
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Live Ephemeral Ratchet
                </span>
              </div>
            </div>

            {/* Algorithms Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <ShieldCheck className="w-4 h-4 text-emerald-400" />
                  Evaluated Post-Quantum Cryptographic (PQC) Suites &amp; Lattice Bounds
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {pqcAlgorithms.length} Certified PQC Implementations
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Algorithm ID</th>
                      <th className="pb-3 px-3">Suite Name</th>
                      <th className="pb-3 px-3">NIST Standard</th>
                      <th className="pb-3 px-3">Lattice Dim</th>
                      <th className="pb-3 px-3">Security Bits</th>
                      <th className="pb-3 px-3">Qubits to Break</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {pqcAlgorithms.map((algo) => (
                      <tr key={algo.algorithm_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{algo.algorithm_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{algo.name}</td>
                        <td className="py-3 px-3 text-cyan-300 font-sans text-[11px]">{algo.standard}</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{algo.lattice_dimension}</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{algo.quantum_security_bits} bits</td>
                        <td className="py-3 px-3 text-purple-300 font-bold">{(algo.qubits_needed_for_break).toLocaleString()}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                            {algo.status}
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
      {/* TAB 60: Direct Air Capture (DAC) Carbon-Negative Synthetic Fuel Exchange */}
      {activeTab === "carbon_negative_fuel" && (
          <div className="space-y-6">
            {/* Header Action Banner */}
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900 to-slate-950 border border-teal-800/40 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-teal-500/20 text-teal-300 border border-teal-500/30">
                    DIRECTIVE 60: SYNTHETIC COMMODITIES
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {synFuelSummary?.status ?? "SYNTHETIC_COMMODITY_CLEARING_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Flame className="w-5 h-5 text-teal-400" />
                  Direct Air Capture (DAC) Carbon-Negative Synthetic Fuel Exchange
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Sovereign synthetic hydrocarbon clearinghouse producing 45,000 bpd of carbon-negative (-24.8 gCO2e/MJ) Fischer-Tropsch aviation and defense fuels.
                </p>
              </div>

              <button
                type="button"
                data-testid="settle-fuel-btn"
                onClick={() => handleSettleFuelContract()}
                disabled={settlingFuel}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-teal-600 to-emerald-700 hover:from-teal-500 hover:to-emerald-600 text-white shadow-lg shadow-teal-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${settlingFuel ? "animate-spin" : ""}`} />
                {settlingFuel ? "Clearing SynFuel Delivery..." : "Settle Synthetic Fuel Contract"}
              </button>
            </div>

            {/* Receipt Banner */}
            {synFuelReceipt && (
              <div
                data-testid="fuel-settle-receipt"
                className="p-4 rounded-xl bg-teal-950/30 border border-teal-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-teal-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      DAC Synthetic Fuel Clearing Receipt: {synFuelReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Refinery: <span className="font-mono text-teal-300 font-bold">{synFuelReceipt.refinery_id}</span> | Barrels: <span className="font-mono text-slate-200">{synFuelReceipt.fuel_barrels_settled.toLocaleString()} bbl</span> | Value: <span className="font-mono text-emerald-300">${(synFuelReceipt.settled_amount_usd).toLocaleString()}</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Fischer-Tropsch catalytic fuel certified net-negative; physical delivery allocated to sovereign strategic aviation reserves.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-teal-500/20 text-teal-300 border border-teal-500/30 whitespace-nowrap">
                  {synFuelReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Activity className="w-3.5 h-3.5 text-teal-400" /> Daily Production
                </span>
                <p className="text-2xl font-black text-teal-300 font-mono">
                  {(synFuelSummary?.daily_synfuel_production_barrels ?? 45000).toLocaleString()} bpd
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  FT Efficiency: {synFuelSummary?.fischer_tropsch_catalytic_efficiency_pct ?? 91.4}%
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /> Carbon Intensity
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {synFuelSummary?.lifecycle_carbon_intensity_gco2e_per_mj ?? -24.8} gCO2e/MJ
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Certified Net Carbon-Negative
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <DollarSign className="w-3.5 h-3.5 text-amber-400" /> Cleared Volume
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  ${((synFuelSummary?.cleared_trade_volume_usd || 1.45e9) / 1e9).toFixed(2)}B USD
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Strategic Reserve: {((synFuelSummary?.sovereign_strategic_reserve_barrels || 1.2e6) / 1e6).toFixed(1)}M bbl
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <SunMedium className="w-3.5 h-3.5 text-cyan-400" /> CO2 Sequestered
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {((synFuelSummary?.total_co2_sequestered_metric_tons || 1.85e6) / 1e6).toFixed(2)}M Tons
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  6 DAC Fisher-Tropsch Refineries
                </span>
              </div>
            </div>

            {/* Refineries Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Flame className="w-4 h-4 text-teal-400" />
                  Direct Air Hydrocarbon Synthesis &amp; Fischer-Tropsch Refineries
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {synFuelRefineries.length} Industrial Synthetic Hydrocarbon Refineries
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Refinery ID</th>
                      <th className="pb-3 px-3">Facility Name</th>
                      <th className="pb-3 px-3">Fuel Grade</th>
                      <th className="pb-3 px-3">Daily Output</th>
                      <th className="pb-3 px-3">Carbon Intensity</th>
                      <th className="pb-3 px-3">Feedstock Sources</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {synFuelRefineries.map((ref) => (
                      <tr key={ref.refinery_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{ref.refinery_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{ref.name}</td>
                        <td className="py-3 px-3 text-teal-300 font-sans text-[11px]">{ref.fuel_grade}</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{(ref.daily_output_barrels).toLocaleString()} bpd</td>
                        <td className="py-3 px-3 text-emerald-300 font-bold">{ref.carbon_intensity_gco2e} gCO2e</td>
                        <td className="py-3 px-3 text-slate-300 font-sans text-[10px]">{ref.co2_capture_source} + {ref.h2_source}</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-teal-500/10 text-teal-400 border border-teal-500/30">
                            {ref.status}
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
      {/* TAB 61: Terahertz Quantum Metamaterial Active Radar & Counter-Stealth Aperture */}
      {activeTab === "terahertz_stealth_radar" && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-violet-950/20 to-slate-900 border border-slate-800 shadow-xl">
              <div>
                <div className="flex items-center gap-2 mb-2">
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold tracking-wider uppercase bg-violet-500/20 text-violet-300 border border-violet-500/30">
                    DIRECTIVE 61: COUNTER-STEALTH RADAR
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    {thzPosture?.status ?? "QUANTUM_TERAHERTZ_SURVEILLANCE_ACTIVE"}
                  </span>
                </div>
                <h2 className="text-xl font-bold text-white flex items-center gap-2">
                  <Radio className="w-5 h-5 text-violet-400" />
                  Terahertz Quantum Metamaterial Active Radar &amp; Counter-Stealth Aperture
                </h2>
                <p className="text-xs text-slate-400 max-w-2xl">
                  Coherent 0.1–10.0 THz quantum-entangled illumination array providing 0.42mm sub-millimeter SAR imaging capable of penetrating 4.8cm of carbon-nanotube radar-absorbent materials (RAM) across a 450 km scan radius.
                </p>
              </div>

              <button
                type="button"
                data-testid="scan-thz-btn"
                onClick={() => handleScanTerahertzAirspace()}
                disabled={scanningThz}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl font-bold text-xs bg-gradient-to-r from-violet-600 to-indigo-700 hover:from-violet-500 hover:to-indigo-600 text-white shadow-lg shadow-violet-500/25 transition disabled:opacity-50 whitespace-nowrap"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${scanningThz ? "animate-spin" : ""}`} />
                {scanningThz ? "Scanning Airspace..." : "Scan Counter-Stealth Airspace"}
              </button>
            </div>

            {/* Receipt Banner */}
            {thzReceipt && (
              <div
                data-testid="thz-scan-receipt"
                className="p-4 rounded-xl bg-violet-950/30 border border-violet-500/40 flex items-start justify-between gap-4 animate-in fade-in slide-in-from-top-2 duration-300"
              >
                <div className="flex items-start gap-3">
                  <CheckCircle2 className="w-5 h-5 text-violet-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <h4 className="text-sm font-semibold text-white">
                      Terahertz Counter-Stealth Airspace Scan Receipt: {thzReceipt.receipt_id}
                    </h4>
                    <p className="text-xs text-slate-300 mt-0.5">
                      Aperture: <span className="font-mono text-violet-300 font-bold">{thzReceipt.aperture_name}</span> | Sector: <span className="font-mono text-slate-200">{thzReceipt.scan_sector}</span> | De-Cloaked: <span className="font-mono text-emerald-300 font-bold">{thzReceipt.targets_de_cloaked} Targets</span>
                    </p>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Quantum entangled photon pairs illuminated low-observable airframe RAM coating; synthetic aperture reconstructs 0.42mm facet profiles.
                    </p>
                  </div>
                </div>
                <span className="px-2.5 py-1 rounded text-[10px] font-mono font-bold bg-violet-500/20 text-violet-300 border border-violet-500/30 whitespace-nowrap">
                  {thzReceipt.status}
                </span>
              </div>
            )}

            {/* Metric Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Radio className="w-3.5 h-3.5 text-violet-400" /> Operating Band
                </span>
                <p className="text-xl font-black text-violet-300 font-mono">
                  {thzPosture?.operating_frequency_band_thz ?? "0.1 - 10.0 THz Metamaterial"}
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Quantum Entangled: {(1.4e14 / 1e12).toFixed(1)}T pairs/sec
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Target className="w-3.5 h-3.5 text-cyan-400" /> Spatial Resolution
                </span>
                <p className="text-2xl font-black text-cyan-300 font-mono">
                  {thzPosture?.spatial_resolution_submillimeter_mm ?? 0.42} mm
                </p>
                <span className="text-[10px] text-emerald-400 font-semibold">
                  Sub-Millimeter SAR Imaging
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <ShieldAlert className="w-3.5 h-3.5 text-amber-400" /> RAM Penetration
                </span>
                <p className="text-2xl font-black text-amber-300 font-mono">
                  {thzPosture?.stealth_ram_penetration_depth_cm ?? 4.8} cm
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Carbon-Nanotube Matrix De-Cloaking
                </span>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                <span className="text-xs text-slate-400 flex items-center gap-1.5">
                  <Eye className="w-3.5 h-3.5 text-emerald-400" /> Scan Radius
                </span>
                <p className="text-2xl font-black text-emerald-300 font-mono">
                  {thzPosture?.synthetic_aperture_scan_radius_km ?? 450.0} km
                </p>
                <span className="text-[10px] text-slate-400 font-mono">
                  Tracked Signatures: {thzPosture?.detected_low_observable_signatures ?? 28}
                </span>
              </div>
            </div>

            {/* Apertures Table */}
            <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-bold text-white flex items-center gap-2">
                  <Radio className="w-4 h-4 text-violet-400" />
                  Terahertz Quantum Metamaterial Active Radar Apertures
                </h3>
                <span className="text-xs text-slate-400 font-mono">
                  {thzApertures.length} Coherent Quantum Radar Nodes
                </span>
              </div>

              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead>
                    <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                      <th className="pb-3 px-3">Aperture ID</th>
                      <th className="pb-3 px-3">Site / Mast Name</th>
                      <th className="pb-3 px-3">Frequency</th>
                      <th className="pb-3 px-3">Resolution</th>
                      <th className="pb-3 px-3">Stealth Targets Tracked</th>
                      <th className="pb-3 px-3">Quantum SNR</th>
                      <th className="pb-3 px-3 text-right">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {thzApertures.map((ap) => (
                      <tr key={ap.aperture_id} className="hover:bg-slate-800/30 transition">
                        <td className="py-3 px-3 text-white font-bold">{ap.aperture_id}</td>
                        <td className="py-3 px-3 text-slate-200 font-sans text-[11px] font-bold">{ap.name}</td>
                        <td className="py-3 px-3 text-violet-300">{ap.frequency_thz} THz</td>
                        <td className="py-3 px-3 text-cyan-300">{ap.resolution_mm} mm</td>
                        <td className="py-3 px-3 text-amber-300 font-bold">{ap.stealth_targets_tracked} targets</td>
                        <td className="py-3 px-3 text-emerald-300">{ap.quantum_snr_db} dB</td>
                        <td className="py-3 px-3 text-right">
                          <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-violet-500/10 text-violet-400 border border-violet-500/30">
                            {ap.status}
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
