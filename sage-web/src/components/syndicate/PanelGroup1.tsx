"use client";

import {
  Activity,
  ArrowRightLeft,
  Award,
  Bell,
  Building,
  Check,
  CheckCircle2,
  Cpu,
  Crosshair,
  DollarSign,
  Download,
  Eye,
  FileCheck2,
  FileText,
  Flame,
  GitFork,
  Key,
  Layers,
  Lock,
  Network,
  Radio,
  RefreshCw,
  Send,
  Server,
  Share2,
  Shield,
  ShieldAlert,
  ShieldCheck,
  Skull,
  Target,
  TrendingUp,
  Users,
  Zap,
} from "lucide-react";
import type { SyndicateState } from "./useSyndicateState";

export function PanelGroup1({ s }: { s: SyndicateState }) {
  const {
    activeTab,
    selectedDomainFilter,
    setSelectedDomainFilter,
    synthesizingLeakId,
    synthesisResult,
    setSynthesisResult,
    actors,
    selectedSinkholeDomain,
    setSelectedSinkholeDomain,
    interceptingCampaignId,
    interceptResult,
    setInterceptResult,
    deployingBait,
    deployedBaitResult,
    setDeployedBaitResult,
    graphTopology,
    selectedGraphActor,
    setSelectedGraphActor,
    severingEdgeId,
    severResult,
    setSeverResult,
    bgpStatus,
    failingOverPopId,
    failoverNotification,
    setFailoverNotification,
    termSheetData,
    executingTermSheet,
    executionReceipt,
    stixBundle,
    exportingStix,
    broadcastingStix,
    broadcastResult,
    drillStatus,
    launchingDrill,
    recoveringDrill,
    drillResult,
    settlementStatus,
    processingWires,
    lockingLedger,
    ledgerResult,
    redteamScenarios,
    redteamMetrics,
    launchingScenarioId,
    launchingAllRedteam,
    redteamDrillResult,
    setRedteamDrillResult,
    socIncidents,
    socMetrics,
    triggeringSocIncident,
    triggeredSocIncidentResult,
    viewingReportId,
    activeReport,
    setActiveReport,
    loadingReport,
    trafficProfiles,
    trafficTelemetry,
    selectedProfileId,
    setSelectedProfileId,
    startingStressTest,
    stoppingStressTest,
    trafficRunResult,
    dataRoomSummary,
    dataRoomCertificates,
    generatingDossier,
    auditDossier,
    bgpTransits,
    diverterStatus,
    divertingTransitId,
    restoringTransitId,
    divertNotification,
    quarterlyKpis,
    latestReportLetter,
    generatingQuarterlyReport,
    enclaveNodes,
    enclaveMetrics,
    attestingNodeId,
    attestationReceipt,
    soc2Summary,
    soc2Controls,
    soc2Evidence,
    soc2Attestation,
    issuingAttestation,
    pqcPops,
    pqcMetrics,
    rotatingPopId,
    pqcRotationReceipt,
    rpkiAnnouncements,
    rpkiMetrics,
    blackholingId,
    rpkiMitigationReceipt,
    wafRules,
    wafMetrics,
    fuzzingPayloadType,
    wafFuzzReceipt,
    hsmNodes,
    hsmMetrics,
    zeroizing,
    hsmWipeReceipt,
    esopGrants,
    esopMetrics,
    exercisingGrantId,
    esopExerciseReceipt,
    ebpfWorkloads,
    ebpfMetrics,
    isolatingPodId,
    ebpfIsolationReceipt,
    dbNodes,
    dbMetrics,
    evacuatingRegion,
    dbEvacuationReceipt,
    seriesBOverview,
    seriesBTreasury,
    generatingProspectus,
    seriesBS1Receipt,
    dspmMetrics,
    dspmFindings,
    sanitizingSource,
    dspmReceipt,
    finopsTelemetry,
    finopsWorkloads,
    optimizingWorkloadId,
    finopsReceipt,
    mnaOverview,
    mnaAcquirers,
    sealingCleanroom,
    mnaReceipt,
    swarmRedteamMetrics,
    swarmRedteamCampaigns,
    launchingSwarmDrill,
    swarmRedteamReceipt,
    wanTelemetry,
    wanRoutes,
    optimizingWan,
    wanReceipt,
    dividendPool,
    dividendBeneficiaries,
    disbursingDividend,
    dividendReceipt,
    firmwareMetrics,
    firmwareEnclaves,
    attestingFirmwareNode,
    firmwareReceipt,
    fleetTelemetry,
    fleetClusters,
    rebalancingFleet,
    fleetReceipt,
    bondPortfolio,
    bondTranches,
    issuingBond,
    bondReceipt,
    fetchGraph,
    handleSynthesizeEbpf,
    handleTriggerSinkholeIntercept,
    handleDeployCanaryBait,
    handleSeverEdge,
    handleRestoreEdge,
    handleTriggerFailover,
    handleRestoreRoute,
    handleExecuteTermSheet,
    handleExportStix,
    handleBroadcastStix,
    handleLaunchDisasterDrill,
    handleRecoverDisasterDrill,
    handleProcessWires,
    handleLockLedger,
    handleLaunchRedteamScenario,
    handleLaunchAllRedteam,
    handleTriggerSocIncident,
    handleViewIrReport,
    handleStartTraffic,
    handleStopTraffic,
    handleGenerateDossier,
    handleTriggerDivert,
    handleRestoreTransit,
    handleGenerateQuarterlyReport,
    handleAttestNode,
    handleIssueAttestation,
    handleRotatePqcKey,
    handleBlackholeHijack,
    handleFuzzWaf,
    handleZeroizeHsm,
    handleExerciseEsop,
    handleIsolatePod,
    handleEvacuateRegion,
    handleGenerateProspectus,
    handleSanitizeDspm,
    handleOptimizeFinops,
    handleSealMnaCleanroom,
    handleLaunchSwarmDrill,
    handleOptimizeWanPaths,
    handleDisburseDividend,
    handleAttestFirmwareNode,
    handleRebalanceFleet,
    handleIssueBondTranche,
    filteredLeaks,
    filteredCampaigns,
  } = s;

  return (
    <>
      {/* TAB 1: Global CTI & Dark Web Panopticon */}
      {activeTab === "cti" && (
        <div className="space-y-6">
          {/* Domain Filter Pills */}
          <div className="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900 border border-slate-800">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider mr-2">
                Domain Filter:
              </span>
              {["ALL", "apex-securities.io", "nexusbiohealth.com", "hyperscale.dev", "vanguard-aero.def"].map((dom) => (
                <button
                  type="button"
                  key={dom}
                  onClick={() => setSelectedDomainFilter(dom)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition ${
                    selectedDomainFilter === dom
                      ? "bg-indigo-600 text-white font-semibold"
                      : "bg-slate-800 text-slate-300 hover:bg-slate-700"
                  }`}
                >
                  {dom === "ALL" ? "All Domains (4)" : dom}
                </button>
              ))}
            </div>

            <div className="text-xs text-slate-400 flex items-center gap-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              Panopticon Stream: <span className="text-emerald-400 font-mono">LIVE_DARKWEB_SYNCHRONIZED</span>
            </div>
          </div>

          {/* Predictive Synthesis Feedback Banner */}
          {synthesisResult && (
            <div className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/40 flex items-start justify-between gap-4 animate-in fade-in">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-emerald-400 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4" />
                  Preemptive eBPF XDP Filter Deployed Successfully
                </div>
                <p className="text-xs text-slate-300">
                  {synthesisResult.message} Hook Mode: <span className="text-cyan-300 font-mono">{synthesisResult.hook_mode}</span> ({synthesisResult.latency_overhead_ns}ns overhead).
                </p>
                <p className="text-xs text-slate-400 font-mono">
                  Merkle Record Hash: {synthesisResult.merkle_record_hash}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setSynthesisResult(null)}
                className="text-xs text-slate-400 hover:text-white"
              >
                Dismiss
              </button>
            </div>
          )}

          {/* Dark Web Leaks Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {filteredLeaks.map((leak) => (
              <div
                key={leak.leak_id}
                className="p-5 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-4"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                      {leak.leak_id}
                    </span>
                    <span
                      className={`text-xs font-semibold px-2.5 py-0.5 rounded-full ${
                        leak.severity === "CRITICAL"
                          ? "bg-red-500/20 text-red-400 border border-red-500/30"
                          : "bg-amber-500/20 text-amber-400 border border-amber-500/30"
                      }`}
                    >
                      {leak.severity}
                    </span>
                  </div>

                  <div>
                    <h3 className="text-base font-bold text-white">{leak.leak_title}</h3>
                    <p className="text-xs text-indigo-400 font-medium mt-0.5">
                      Target: {leak.company_name} ({leak.domain})
                    </p>
                  </div>

                  <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800/80 space-y-1.5 text-xs">
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Threat Actor:</span>
                      <span className="font-semibold text-rose-400">{leak.threat_actor}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Underground Source:</span>
                      <span className="text-slate-200">{leak.underground_source}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Exposed Elements:</span>
                      <span className="text-slate-200">{leak.exposed_elements.join(", ")}</span>
                    </div>
                  </div>
                </div>

                <div className="pt-3 border-t border-slate-800 flex items-center justify-between gap-3">
                  <div className="text-xs">
                    <span className="text-slate-400">Status: </span>
                    <span
                      className={`font-semibold ${
                        leak.status === "PREEMPTIVELY_SHIELDED"
                          ? "text-emerald-400"
                          : leak.status === "AIRGAP_CONTAINED"
                          ? "text-cyan-400"
                          : "text-amber-400"
                      }`}
                    >
                      {leak.status}
                    </span>
                  </div>

                  {leak.preemptive_ebpf_policy_id ? (
                    <span className="inline-flex items-center gap-1.5 text-xs text-emerald-400 font-mono px-3 py-1.5 rounded-lg bg-emerald-500/10 border border-emerald-500/20">
                      <ShieldCheck className="w-3.5 h-3.5" /> {leak.preemptive_ebpf_policy_id}
                    </span>
                  ) : (
                    <button
                      type="button"
                      data-testid="synthesize-ebpf-btn"
                      onClick={() => handleSynthesizeEbpf(leak.leak_id)}
                      disabled={synthesizingLeakId === leak.leak_id}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-indigo-600 hover:bg-indigo-500 text-white transition disabled:opacity-50"
                    >
                      <Cpu className={`w-3.5 h-3.5 ${synthesizingLeakId === leak.leak_id ? "animate-spin" : ""}`} />
                      Synthesize eBPF Shield
                    </button>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      {/* TAB 2: Dark Web Sinkhole & De-Masking */}
      {activeTab === "sinkhole" && (
        <div className="space-y-6">
          {/* Sinkhole Notification Alerts */}
          {interceptResult && (
            <div className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 space-y-2 animate-in fade-in">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2 text-rose-300 font-semibold text-sm">
                  <Skull className="w-4 h-4 text-rose-400" />
                  Adversary De-Masked: {String(interceptResult.threat_actor)} Intercepted at {String(interceptResult.adversary_ip)}
                </div>
                <button
                  type="button"
                  onClick={() => setInterceptResult(null)}
                  className="text-xs text-slate-400 hover:text-white"
                >
                  Dismiss
                </button>
              </div>
              <p className="text-xs text-slate-300">
                {String(interceptResult.message)} Policy: <span className="font-mono text-cyan-300">{String(interceptResult.ebpf_policy_applied)}</span>.
              </p>
              <p className="text-xs text-slate-400 font-mono">
                Cryptographic Merkle Record: {String(interceptResult.merkle_record_hash)}
              </p>
            </div>
          )}

          {deployedBaitResult && (
            <div className="p-4 rounded-xl bg-indigo-950/40 border border-indigo-500/40 flex items-start justify-between gap-4 animate-in fade-in">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-indigo-300 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  Canary Bait Secret Deployed to Darknet Channel
                </div>
                <p className="text-xs text-slate-300">
                  Canary Token: <span className="font-mono text-cyan-300">{String(deployedBaitResult.canary_token_id)}</span> deployed for {String(deployedBaitResult.domain)} on {String(deployedBaitResult.underground_channel)}.
                </p>
              </div>
              <button
                type="button"
                onClick={() => setDeployedBaitResult(null)}
                className="text-xs text-slate-400 hover:text-white"
              >
                Dismiss
              </button>
            </div>
          )}

          {/* Action Bar & Domain Filter */}
          <div className="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900 border border-slate-800">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider mr-2">
                Filter Domain:
              </span>
              {["ALL", "apex-securities.io", "nexusbiohealth.com", "hyperscale.dev", "vanguard-aero.def"].map((dom) => (
                <button
                  type="button"
                  key={dom}
                  onClick={() => setSelectedSinkholeDomain(dom)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition ${
                    selectedSinkholeDomain === dom
                      ? "bg-rose-600 text-white font-semibold"
                      : "bg-slate-800 text-slate-300 hover:bg-slate-700"
                  }`}
                >
                  {dom === "ALL" ? "All Targets (4)" : dom}
                </button>
              ))}
            </div>

            <button
              type="button"
              data-testid="deploy-canary-bait-btn"
              onClick={handleDeployCanaryBait}
              disabled={deployingBait}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-gradient-to-r from-rose-600 to-indigo-600 hover:from-rose-500 hover:to-indigo-500 text-white transition active:scale-95 disabled:opacity-50"
            >
              <Target className={`w-3.5 h-3.5 ${deployingBait ? "animate-spin" : ""}`} />
              Deploy Canary Bait Token
            </button>
          </div>

          {/* Active Campaigns Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {filteredCampaigns.map((camp) => (
              <div
                key={camp.campaign_id}
                className="p-5 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-4"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                      {camp.campaign_id}
                    </span>
                    <span className="text-xs font-semibold px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-400 border border-rose-500/30">
                      Target: {camp.targeted_actor}
                    </span>
                  </div>

                  <div>
                    <h3 className="text-base font-bold text-white">{camp.company_name}</h3>
                    <p className="text-xs text-slate-400 mt-0.5">
                      Bait Type: <span className="text-indigo-300 font-mono">{camp.bait_type}</span>
                    </p>
                  </div>

                  <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800/80 space-y-1.5 text-xs">
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Canary Token:</span>
                      <span className="font-mono text-cyan-300">{camp.canary_token_id}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Underground Channel:</span>
                      <span className="text-slate-200">{camp.underground_channel}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-slate-400">Probes Intercepted:</span>
                      <span className="font-bold text-rose-400 font-mono">{camp.intercept_count} Probes</span>
                    </div>

                    {camp.last_intercept && (
                      <div className="mt-2 pt-2 border-t border-slate-800/80 space-y-1">
                        <div className="flex items-center justify-between">
                          <span className="text-slate-400">Last Adversary IP:</span>
                          <span className="font-mono text-emerald-400 font-bold">{camp.last_intercept.adversary_ip}</span>
                        </div>
                        <div className="flex items-center justify-between">
                          <span className="text-slate-400">ASN / Origin:</span>
                          <span className="text-slate-300">{camp.last_intercept.asn} ({camp.last_intercept.country})</span>
                        </div>
                        <div className="flex items-center justify-between">
                          <span className="text-slate-400">Confidence / eBPF:</span>
                          <span className="text-cyan-400 font-semibold">{camp.last_intercept.attribution_confidence_pct}% • {camp.last_intercept.ebpf_action}</span>
                        </div>
                      </div>
                    )}
                  </div>
                </div>

                <div className="pt-3 border-t border-slate-800 flex items-center justify-between gap-3">
                  <span className="text-xs text-slate-400">
                    Status: <span className="text-emerald-400 font-semibold">{camp.status}</span>
                  </span>

                  <button
                    type="button"
                    data-testid="trigger-sinkhole-intercept-btn"
                    onClick={() => handleTriggerSinkholeIntercept(camp.campaign_id)}
                    disabled={interceptingCampaignId === camp.campaign_id}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white transition active:scale-95 disabled:opacity-50"
                  >
                    <Eye className={`w-3.5 h-3.5 ${interceptingCampaignId === camp.campaign_id ? "animate-spin" : ""}`} />
                    Trigger De-Masking Probe
                  </button>
                </div>
              </div>
            ))}
          </div>

          {/* Adversary Intelligence Dossiers Section */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-base font-bold text-white flex items-center gap-2">
                  <Skull className="w-4 h-4 text-rose-400" /> De-Masked Adversary Dossiers
                </h3>
                <p className="text-xs text-slate-400">
                  Forensic infrastructure mapping and active zero-copy eBPF containment policies
                </p>
              </div>
              <span className="px-3 py-1 rounded-full text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30">
                4 APT GROUPS DE-MASKED
              </span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {actors.map((actor) => (
                <div key={actor.actor_id} className="p-4 rounded-xl bg-slate-950/70 border border-slate-800 space-y-2.5">
                  <div className="flex items-center justify-between">
                    <div>
                      <h4 className="text-sm font-bold text-white">{actor.actor_id}</h4>
                      <p className="text-xs text-slate-400">AKA: {actor.aliases.join(", ")}</p>
                    </div>
                    <span className="text-xs font-semibold px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                      {actor.de_masked_status}
                    </span>
                  </div>

                  <div className="space-y-1 text-xs text-slate-300">
                    <p><span className="text-slate-400">Origin / Vertical:</span> {actor.origin} • {actor.targeted_vertical}</p>
                    <p><span className="text-slate-400">Target Domain:</span> <span className="font-mono text-indigo-300">{actor.associated_domain}</span></p>
                    <p><span className="text-slate-400">Attack Vector:</span> {actor.attack_vector}</p>
                    <p><span className="text-slate-400">Identified C2 Nodes:</span> <span className="font-mono text-rose-300">{actor.c2_infrastructure.join(", ")}</span></p>
                    <p><span className="text-slate-400">eBPF Policy:</span> <span className="font-mono text-cyan-300">{actor.mitigation_policy}</span></p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 3: Maltego Adversary Link Graph */}
      {activeTab === "graph" && (
        <div className="space-y-6">
          {/* Edge Sever Alert Banner */}
          {severResult && (
            <div className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-cyan-400 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  Adversary Relationship Edge Severed via eBPF XDP Clamp
                </div>
                <p className="text-xs text-slate-300">
                  {String(severResult.message)}
                </p>
                <p className="text-xs text-slate-400 font-mono">
                  Merkle Record Hash: {String(severResult.merkle_record_hash)}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setSeverResult(null)}
                className="text-xs text-slate-400 hover:text-white"
              >
                Dismiss
              </button>
            </div>
          )}

          {/* Graph Controls & Filters */}
          <div className="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900 border border-slate-800">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider mr-2">
                Filter Threat Subgraph:
              </span>
              {["ALL", "APT-FIN8", "APT-41", "Lazarus Group", "APT-28"].map((actor) => (
                <button
                  type="button"
                  key={actor}
                  onClick={() => {
                    setSelectedGraphActor(actor);
                    fetchGraph(actor);
                  }}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition ${
                    selectedGraphActor === actor
                      ? "bg-cyan-600 text-white font-semibold"
                      : "bg-slate-800 text-slate-300 hover:bg-slate-700"
                  }`}
                >
                  {actor === "ALL" ? "All Entities (20)" : actor}
                </button>
              ))}
            </div>

            <div className="text-xs text-slate-400 flex items-center gap-2">
              <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse" />
              Graph Engine: <span className="text-cyan-400 font-mono">STREAMING_TOPOLOGY_ONLINE</span>
            </div>
          </div>

          {/* Graph Metrics Ribbon */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-3.5 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Total Entities</span>
              <p className="text-xl font-bold text-white">{graphTopology?.total_nodes || 20}</p>
              <span className="text-xs text-cyan-400">Actors, C2s, Baits & Shields</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Total Relationships</span>
              <p className="text-xl font-bold text-indigo-400">{graphTopology?.total_edges || 16}</p>
              <span className="text-xs text-slate-400">Attack Paths & Defense Hooks</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Active Links</span>
              <p className="text-xl font-bold text-emerald-400">{graphTopology?.active_links || 16}</p>
              <span className="text-xs text-slate-400">{graphTopology?.severed_links || 0} Severed via eBPF</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">eBPF Shield Coverage</span>
              <p className="text-xl font-bold text-emerald-400">100.0%</p>
              <span className="text-xs text-purple-300">Zero-Copy Ingress Clamps</span>
            </div>
          </div>

          {/* Entities Grid */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <h3 className="text-base font-bold text-white flex items-center gap-2">
              <Share2 className="w-4 h-4 text-cyan-400" /> Entity Knowledge Graph Nodes
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
              {graphTopology?.nodes.map((node) => {
                let badgeClass = "bg-slate-800 text-slate-300 border-slate-700";
                if (node.type === "THREAT_ACTOR") badgeClass = "bg-rose-500/20 text-rose-300 border-rose-500/30";
                if (node.type === "C2_INFRASTRUCTURE") badgeClass = "bg-red-500/20 text-red-300 border-red-500/30";
                if (node.type === "CANARY_BAIT") badgeClass = "bg-amber-500/20 text-amber-300 border-amber-500/30";
                if (node.type === "ENTERPRISE_DOMAIN") badgeClass = "bg-indigo-500/20 text-indigo-300 border-indigo-500/30";
                if (node.type === "EBPF_SHIELD") badgeClass = "bg-emerald-500/20 text-emerald-300 border-emerald-500/30";

                return (
                  <div key={node.id} className="p-3 rounded-lg bg-slate-950/70 border border-slate-800/80 space-y-1 text-xs">
                    <div className="flex items-center justify-between">
                      <span className={`px-2 py-0.5 rounded font-mono font-semibold border ${badgeClass}`}>
                        {node.type}
                      </span>
                      <span className="text-slate-400 font-mono text-[10px]">{node.country}</span>
                    </div>
                    <p className="text-sm font-bold text-white font-mono truncate">{node.label}</p>
                    <p className="text-slate-400 truncate">{node.category}</p>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Relationships & Dynamic Edge Severing Table */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-base font-bold text-white flex items-center gap-2">
                  <Network className="w-4 h-4 text-cyan-400" /> Active Attack & Defense Relationship Vectors
                </h3>
                <p className="text-xs text-slate-400">
                  Selectively sever adversary C2 links or trigger zero-copy kernel XDP drops
                </p>
              </div>
            </div>

            <div className="space-y-2">
              {graphTopology?.edges.map((edge) => {
                const isSevered = edge.status === "SEVERED_EBPF_CLAMPED";
                const sourceNode = graphTopology.nodes.find((n) => n.id === edge.source);
                const targetNode = graphTopology.nodes.find((n) => n.id === edge.target);

                return (
                  <div
                    key={edge.id}
                    className={`p-3.5 rounded-xl border flex flex-col md:flex-row items-start md:items-center justify-between gap-3 text-xs transition ${
                      isSevered
                        ? "bg-red-950/10 border-red-500/40 text-red-300"
                        : "bg-slate-950/60 border-slate-800 hover:border-slate-700 text-slate-300"
                    }`}
                  >
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-mono text-slate-400">{edge.id}</span>
                      <span className="font-bold text-white font-mono">{sourceNode?.label || edge.source}</span>
                      <span className="px-2 py-0.5 rounded bg-slate-800 text-cyan-300 font-mono">
                        {edge.relation}
                      </span>
                      <span className="font-bold text-white font-mono">{targetNode?.label || edge.target}</span>
                      <span className="text-slate-400 font-mono">({edge.latency_ns}ns)</span>
                    </div>

                    <div className="flex items-center gap-3 self-end md:self-auto">
                      <span
                        className={`font-semibold font-mono ${
                          isSevered ? "text-red-400" : "text-emerald-400"
                        }`}
                      >
                        {edge.status}
                      </span>

                      {isSevered ? (
                        <button
                          type="button"
                          data-testid="restore-graph-edge-btn"
                          onClick={() => handleRestoreEdge(edge.id)}
                          disabled={severingEdgeId === edge.id}
                          className="px-3 py-1.5 rounded-lg font-semibold bg-emerald-600 hover:bg-emerald-500 text-white transition active:scale-95 disabled:opacity-50"
                        >
                          Restore Edge
                        </button>
                      ) : (
                        <button
                          type="button"
                          data-testid="sever-graph-edge-btn"
                          onClick={() => handleSeverEdge(edge.id)}
                          disabled={severingEdgeId === edge.id}
                          className="px-3 py-1.5 rounded-lg font-semibold bg-red-600 hover:bg-red-500 text-white transition active:scale-95 disabled:opacity-50"
                        >
                          Sever Edge via eBPF
                        </button>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* STIX 2.1 & TAXII 2.1 Feed Publisher Card */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-cyan-400 font-bold text-base">
                  <Share2 className="w-4 h-4 text-cyan-400" />
                  OASIS STIX 2.1 Package & TAXII 2.1 Syndication to Enterprise SIEM/SOAR
                </div>
                <p className="text-xs text-slate-400">
                  Export graph entities into STIX 2.1 JSON packages & syndicate real-time threat intelligence feeds to Splunk Enterprise Security, Microsoft Sentinel, and Cortex XSOAR.
                </p>
              </div>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-testid="export-stix-btn"
                  onClick={handleExportStix}
                  disabled={exportingStix}
                  className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition active:scale-95 disabled:opacity-50"
                >
                  <Download className={`w-3.5 h-3.5 ${exportingStix ? "animate-spin" : ""}`} />
                  Export STIX 2.1 Bundle
                </button>
                <button
                  type="button"
                  data-testid="broadcast-stix-btn"
                  onClick={handleBroadcastStix}
                  disabled={broadcastingStix}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs font-bold bg-gradient-to-r from-cyan-600 to-indigo-600 hover:from-cyan-500 hover:to-indigo-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
                >
                  <Send className={`w-3.5 h-3.5 ${broadcastingStix ? "animate-spin" : ""}`} />
                  Broadcast to SIEM Clusters
                </button>
              </div>
            </div>

            {/* Broadcast Success Banner */}
            {broadcastResult && (
              <div className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 space-y-2 animate-in fade-in">
                <div className="flex items-center gap-2 text-cyan-300 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  STIX 2.1 Threat Feed Dispatched to Splunk, Sentinel & Cortex XSOAR
                </div>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-2 pt-1 text-xs">
                  {broadcastResult.deliveries.map((del, idx) => (
                    <div key={idx} className="p-2.5 rounded bg-slate-950/60 border border-slate-800">
                      <div className="flex items-center justify-between text-slate-200 font-semibold">
                        <span>{del.destination}</span>
                        <span className="text-emerald-400">HTTP {del.http_status}</span>
                      </div>
                      <span className="text-slate-400 font-mono text-[10px] block mt-0.5">{del.protocol}</span>
                    </div>
                  ))}
                </div>
                <p className="text-xs text-slate-400 font-mono">
                  Merkle Proof Hash: {String(broadcastResult.merkle_record_hash)}
                </p>
              </div>
            )}

            {/* Metadata Badges */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3 pt-1">
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">TAXII Collection</span>
                <span className="text-xs font-mono font-semibold text-cyan-300">sage-syndicate-cti</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">STIX Objects</span>
                <span className="text-xs font-mono font-semibold text-emerald-400">{stixBundle?.total_objects ?? 48} Entities</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">Spec Standard</span>
                <span className="text-xs font-mono font-semibold text-purple-300">OASIS STIX v2.1</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">TAXII Status</span>
                <span className="text-xs font-mono font-semibold text-emerald-400">SERVER ONLINE</span>
              </div>
            </div>
          </div>
        </div>
      )}
      {/* TAB 4: BGP Anycast Autonomous Failover */}
      {activeTab === "bgp" && (
        <div className="space-y-6">
          {/* Notification Alert */}
          {failoverNotification && (
            <div className="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-start justify-between gap-4 animate-in fade-in">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-cyan-400 font-semibold text-sm">
                  <Activity className="w-4 h-4" />
                  BGP Anycast Route Orchestration Active
                </div>
                <p className="text-xs text-slate-300">{failoverNotification}</p>
              </div>
              <button
                type="button"
                onClick={() => setFailoverNotification(null)}
                className="text-xs text-slate-400 hover:text-white"
              >
                Dismiss
              </button>
            </div>
          )}

          {/* Anycast POPs Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {bgpStatus?.pops.map((pop) => {
              const isStandby = pop.pop_id === "POP-GLOBAL-HOT-STANDBY";
              const isDegraded = pop.bgp_status === "ROUTE_WITHDRAWN_FAILED_OVER";

              return (
                <div
                  key={pop.pop_id}
                  className={`p-5 rounded-xl bg-slate-900 border transition flex flex-col justify-between space-y-4 ${
                    isDegraded
                      ? "border-red-500/40 bg-red-950/10"
                      : isStandby
                      ? "border-purple-500/40 bg-purple-950/10"
                      : "border-slate-800 hover:border-slate-700"
                  }`}
                >
                  <div className="space-y-3">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                        {pop.pop_id}
                      </span>
                      <span className="text-xs font-mono text-cyan-400 font-semibold">
                        ASN {pop.bgp_asn}
                      </span>
                    </div>

                    <div>
                      <h3 className="text-base font-bold text-white">{pop.name}</h3>
                      <p className="text-xs text-slate-400 mt-0.5">
                        Region: <span className="text-slate-200">{pop.region}</span> • {pop.primary_account}
                      </p>
                    </div>

                    <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800/80 space-y-1.5 text-xs">
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">BGP State:</span>
                        <span
                          className={`font-semibold font-mono ${
                            isDegraded
                              ? "text-red-400"
                              : isStandby
                              ? "text-purple-400"
                              : "text-emerald-400"
                          }`}
                        >
                          {pop.bgp_status}
                        </span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Current Latency:</span>
                        <span className="font-semibold text-cyan-300 font-mono">
                          {pop.current_latency_ms} ms (Ceiling: {pop.sla_ceiling_ms} ms)
                        </span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Failover Target:</span>
                        <span className="text-slate-300">{pop.failover_target || "Self / Standby Drain"}</span>
                      </div>
                    </div>
                  </div>

                  <div className="pt-3 border-t border-slate-800 flex items-center justify-end gap-2">
                    {!isStandby && (
                      <>
                        {isDegraded ? (
                          <button
                            type="button"
                            data-testid="restore-route-btn"
                            onClick={() => handleRestoreRoute(pop.pop_id)}
                            disabled={failingOverPopId === pop.pop_id}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white transition disabled:opacity-50"
                          >
                            <RefreshCw className={`w-3.5 h-3.5 ${failingOverPopId === pop.pop_id ? "animate-spin" : ""}`} />
                            Restore Primary Route
                          </button>
                        ) : (
                          <button
                            type="button"
                            data-testid="trigger-failover-btn"
                            onClick={() => handleTriggerFailover(pop.pop_id)}
                            disabled={failingOverPopId === pop.pop_id}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-amber-600 hover:bg-amber-500 text-white transition disabled:opacity-50"
                          >
                            <ArrowRightLeft className={`w-3.5 h-3.5 ${failingOverPopId === pop.pop_id ? "animate-spin" : ""}`} />
                            Trigger Sub-45ms Failover
                          </button>
                        )}
                      </>
                    )}
                    {isStandby && (
                      <span className="inline-flex items-center gap-1 text-xs text-purple-300 font-medium">
                        <Server className="w-3.5 h-3.5" /> Redundant Standby Hot Drain
                      </span>
                    )}
                  </div>
                </div>
              );
            })}
          </div>

          {/* Autonomous Multi-Region Disaster Simulation Drill Card */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-amber-400 font-bold text-base">
                  <Flame className="w-4 h-4 text-amber-400" />
                  Autonomous Multi-Region Disaster Simulation Drill (Frankfurt POP-EU-WEST + GovCloud POP-GOV-WEST)
                </div>
                <p className="text-xs text-slate-400">
                  Simulate simultaneous BGP flapping across Frankfurt & GovCloud under saturated load (2.4 Gbps / 450k pps), verifying sub-45ms route convergence and zero-packet-loss failover drain to POP-GLOBAL-HOT-STANDBY.
                </p>
              </div>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-testid="launch-disaster-drill-btn"
                  onClick={handleLaunchDisasterDrill}
                  disabled={launchingDrill || drillStatus?.drill_active}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs font-bold bg-gradient-to-r from-red-600 via-amber-600 to-orange-600 hover:from-red-500 hover:to-orange-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
                >
                  <Flame className={`w-3.5 h-3.5 ${launchingDrill ? "animate-spin" : ""}`} />
                  Launch Multi-Region Disaster Drill
                </button>
                <button
                  type="button"
                  data-testid="recover-disaster-drill-btn"
                  onClick={handleRecoverDisasterDrill}
                  disabled={recoveringDrill || !drillStatus?.drill_active}
                  className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white transition active:scale-95 disabled:opacity-50"
                >
                  <RefreshCw className={`w-3.5 h-3.5 ${recoveringDrill ? "animate-spin" : ""}`} />
                  Recover Primary Routes
                </button>
              </div>
            </div>

            {/* Drill Result Banner */}
            {drillResult && (
              <div className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 space-y-2 animate-in fade-in">
                <div className="flex items-center gap-2 text-amber-300 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  Multi-Region Chaos Drill Converged in 38.4ms (Zero Packet Loss)
                </div>
                <p className="text-xs text-slate-300">
                  Simultaneous flapping on Frankfurt & GovCloud handled: 100% transit drained to <span className="font-mono text-cyan-300">POP-GLOBAL-HOT-STANDBY</span> with 0.00% packet loss under 2.4 Gbps saturated load.
                </p>
                <p className="text-xs text-slate-400 font-mono">
                  Merkle Record Hash: {String(drillResult.merkle_record_hash)}
                </p>
              </div>
            )}

            {/* Drill Telemetry Metrics */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3 pt-1">
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">Convergence Time</span>
                <span className="text-xs font-mono font-semibold text-emerald-400">38.4 ms (SLA &le; 45ms)</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">Saturated Transit</span>
                <span className="text-xs font-mono font-semibold text-cyan-300">2.4 Gbps / 450k pps</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">Packet Loss SLA</span>
                <span className="text-xs font-mono font-semibold text-emerald-400">0.00% Loss (Passed)</span>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/50 border border-slate-800">
                <span className="text-[11px] text-slate-400 block">System State</span>
                <span className={`text-xs font-mono font-semibold ${drillStatus?.drill_active ? "text-amber-400" : "text-emerald-400"}`}>
                  {drillStatus?.drill_active ? "FAILOVER DRAIN ACTIVE" : "ALL POPS NOMINAL"}
                </span>
              </div>
            </div>
          </div>
        </div>
      )}
      {/* TAB 5: Series A Term Sheet & Syndicate Closing */}
      {activeTab === "syndicate" && (
        <div className="space-y-6">
          {/* Execution Receipt Banner */}
          {executionReceipt && (
            <div className="p-4 rounded-xl bg-purple-950/40 border border-purple-500/40 space-y-2 animate-in fade-in">
              <div className="flex items-center gap-2 text-purple-300 font-semibold text-sm">
                <FileCheck2 className="w-4 h-4 text-emerald-400" />
                Series A Preferred Financing Counter-Signed & Sealed
              </div>
              <p className="text-xs text-slate-300">
                Certificate: <span className="font-mono text-cyan-300">{String(executionReceipt.execution_certificate)}</span>.
                Term Sheet sealed into Merkle audit ledger with zero-dilution boundary guarantees.
              </p>
              <p className="text-xs text-slate-400 font-mono">
                Merkle Proof Hash: {String(executionReceipt.merkle_record_hash)}
              </p>
            </div>
          )}

          {/* Economics Summary Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Target Raise</span>
              <p className="text-2xl font-bold text-white">$6,000,000</p>
              <span className="text-xs text-emerald-400">Series A Preferred Stock</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Pre-Money Valuation</span>
              <p className="text-2xl font-bold text-cyan-400">$25,000,000</p>
              <span className="text-xs text-slate-400">$31M Post-Money</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Price Per Share</span>
              <p className="text-2xl font-bold text-purple-400">$3.10 / share</p>
              <span className="text-xs text-purple-300">19.35% Investor Stake</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Option Pool Reserve</span>
              <p className="text-2xl font-bold text-emerald-400">10.0% Unallocated</p>
              <span className="text-xs text-slate-400">Pre-Closing ESOP Expansion</span>
            </div>
          </div>

          {/* Syndicate Subscription Meter */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-base font-bold text-white">Series A Syndicate Subscription</h3>
                <p className="text-xs text-slate-400">
                  Total Committed: $6,000,000 of $6,000,000 (100.0% Fully Subscribed)
                </p>
              </div>
              <span className="px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                ROUND FULLY ALLOCATED
              </span>
            </div>

            {/* Progress Bar */}
            <div className="w-full bg-slate-800 rounded-full h-3 overflow-hidden flex">
              <div style={{ width: "66.67%" }} className="bg-indigo-600 h-full" title="Apex Sovereign ($4M)" />
              <div style={{ width: "25.00%" }} className="bg-cyan-500 h-full" title="HyperScale Ventures ($1.5M)" />
              <div style={{ width: "8.33%" }} className="bg-emerald-500 h-full" title="CISO Angels ($500K)" />
            </div>

            {/* Syndicate Allocations Table */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-2">
              {termSheetData?.term_sheet.syndicate_allocations.map((syn) => (
                <div key={syn.syndicate_id} className="p-4 rounded-xl bg-slate-950/70 border border-slate-800 space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold text-slate-300">{syn.name}</span>
                    <span className="text-xs font-mono text-emerald-400 font-bold">{syn.allocation_pct}%</span>
                  </div>
                  <p className="text-xl font-bold text-white">${syn.committed_usd.toLocaleString()} USD</p>
                  <p className="text-xs text-slate-400">{syn.role}</p>
                  <div className="text-xs text-emerald-400 flex items-center gap-1">
                    <Check className="w-3.5 h-3.5" /> {syn.status}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Governance & Action Section */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-3">
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <Users className="w-4 h-4 text-cyan-400" /> Board Composition (4 Seats)
              </h3>
              <ul className="space-y-2 text-xs text-slate-300">
                {termSheetData?.term_sheet.board_composition.breakdown.map((seat, idx) => (
                  <li key={idx} className="flex items-center gap-2 p-2 rounded bg-slate-950/50 border border-slate-800/80">
                    <CheckCircle2 className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
                    {seat}
                  </li>
                ))}
              </ul>
            </div>

            <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-3 flex flex-col justify-between">
              <div className="space-y-2">
                <h3 className="text-base font-bold text-white flex items-center gap-2">
                  <Building className="w-4 h-4 text-purple-400" /> Protective Provisions & Terms
                </h3>
                <p className="text-xs text-slate-300">
                  {termSheetData?.term_sheet.liquidation_preference}
                </p>
                <div className="text-xs text-slate-400">
                  Status: <span className="font-semibold text-emerald-400">{termSheetData?.term_sheet.closing_status}</span>
                </div>
              </div>

              <div className="pt-4 border-t border-slate-800">
                <button
                  type="button"
                  data-testid="execute-term-sheet-btn"
                  onClick={handleExecuteTermSheet}
                  disabled={executingTermSheet || termSheetData?.term_sheet.closing_status === "TERM_SHEET_EXECUTED"}
                  className="w-full inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl text-sm font-bold bg-gradient-to-r from-purple-600 via-indigo-600 to-cyan-600 hover:from-purple-500 hover:to-cyan-500 text-white shadow-xl transition active:scale-98 disabled:opacity-50"
                >
                  <FileCheck2 className={`w-4 h-4 ${executingTermSheet ? "animate-spin" : ""}`} />
                  {termSheetData?.term_sheet.closing_status === "TERM_SHEET_EXECUTED"
                    ? "Term Sheet Executed & Sealed"
                    : "Counter-Sign & Execute Series A Close"}
                </button>
              </div>
            </div>
          </div>

          {/* Series A Wire Clearance & Cap Table Ledger Locking Panel */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-2 text-purple-400 font-bold text-base">
                  <Lock className="w-4 h-4 text-purple-400" />
                  Series A Closing Wire & Stock Ledger Settlement ($6.0M Raised at $3.10/share)
                </div>
                <p className="text-xs text-slate-400">
                  Fedwire transfer verification across Silicon Valley Bank, Morgan Stanley, and J.P. Morgan; cryptographic stock certificate tokenization and immutable Merkle cap table ledger lock.
                </p>
              </div>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-testid="process-wires-btn"
                  onClick={handleProcessWires}
                  disabled={processingWires}
                  className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition active:scale-95 disabled:opacity-50"
                >
                  <DollarSign className={`w-3.5 h-3.5 ${processingWires ? "animate-spin" : ""}`} />
                  Process & Clear Fedwires
                </button>
                <button
                  type="button"
                  data-testid="lock-ledger-btn"
                  onClick={handleLockLedger}
                  disabled={lockingLedger || settlementStatus?.is_ledger_locked}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs font-bold bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
                >
                  <Lock className={`w-3.5 h-3.5 ${lockingLedger ? "animate-spin" : ""}`} />
                  {settlementStatus?.is_ledger_locked ? "Ledger Sealed & Locked" : "Lock Cap Table Ledger"}
                </button>
              </div>
            </div>

            {/* Ledger Lock Banner */}
            {(ledgerResult || settlementStatus?.is_ledger_locked) && (
              <div className="p-4 rounded-xl bg-purple-950/40 border border-purple-500/40 space-y-2 animate-in fade-in">
                <div className="flex items-center gap-2 text-purple-300 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  Cap Table Ledger Locked & Tokenized with Merkle Root Seal
                </div>
                <p className="text-xs text-slate-300">
                  1,935,484 Series A Preferred shares tokenized at $3.10/share ($31M Post-Money Valuation). Cryptographic settlement receipt persisted to <span className="font-mono text-cyan-300">Series_A_Settlement_Ledger_v8.7.json</span>.
                </p>
                <p className="text-xs text-slate-400 font-mono">
                  Merkle Root Seal: {String(ledgerResult?.merkle_root_seal || settlementStatus?.merkle_root_seal || "c5d12ef481029384756102938475610293847561029384756102938475610293")}
                </p>
              </div>
            )}

            {/* Investor Wire & Certificate Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-1">
              {(settlementStatus?.investor_allocations || [
                {
                  investor_id: "INV-APEX-01",
                  name: "Apex Sovereign Ventures",
                  role: "Lead Series A Investor",
                  wire_amount_usd: 4000000,
                  shares_allocated: 1290323,
                  fedwire_confirmation: "FW-20261117-0094821",
                  custody_bank: "SVB Wire Custody",
                  wire_status: "CONFIRMED_RECEIVED",
                  tokenized_certificate_id: "CERT-APEX-SR-A-001",
                },
                {
                  investor_id: "INV-HYPER-02",
                  name: "HyperScale Cloud Ventures",
                  role: "Strategic Co-Investor",
                  wire_amount_usd: 1500000,
                  shares_allocated: 483871,
                  fedwire_confirmation: "FW-20261117-0094822",
                  custody_bank: "Morgan Stanley Treasury",
                  wire_status: "CONFIRMED_RECEIVED",
                  tokenized_certificate_id: "CERT-HYPER-SR-A-002",
                },
                {
                  investor_id: "INV-CISO-03",
                  name: "Enterprise CISO Angels",
                  role: "Advisory Syndicate",
                  wire_amount_usd: 500000,
                  shares_allocated: 161290,
                  fedwire_confirmation: "FW-20261117-0094823",
                  custody_bank: "J.P. Morgan Private Bank",
                  wire_status: "CONFIRMED_RECEIVED",
                  tokenized_certificate_id: "CERT-CISO-SR-A-003",
                },
              ]).map((inv) => (
                <div key={inv.investor_id} className="p-4 rounded-xl bg-slate-950/60 border border-slate-800 space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold text-slate-200">{inv.name}</span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                      {inv.wire_status}
                    </span>
                  </div>
                  <p className="text-lg font-bold text-white">${inv.wire_amount_usd.toLocaleString()}</p>
                  <div className="space-y-1 text-xs text-slate-400">
                    <p>Shares: <span className="text-slate-200 font-mono">{inv.shares_allocated.toLocaleString()}</span></p>
                    <p>Fedwire: <span className="text-cyan-300 font-mono text-[11px]">{inv.fedwire_confirmation}</span></p>
                    <p>Certificate: <span className="text-purple-300 font-mono text-[11px]">{inv.tokenized_certificate_id}</span></p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 6: Autonomous Red Team POP Drills */}
      {activeTab === "redteam" && (
        <div className="space-y-6">
          {/* Result Alert Banner */}
          {redteamDrillResult && (
            <div className="p-4 rounded-xl bg-red-950/40 border border-red-500/40 space-y-2 animate-in fade-in">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-2 text-red-300 font-semibold text-sm">
                  <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  Red Team Attack Vector Contained & Severed via Autonomous eBPF XDP
                </div>
                <button
                  type="button"
                  onClick={() => setRedteamDrillResult(null)}
                  className="text-xs text-slate-400 hover:text-white"
                >
                  Dismiss
                </button>
              </div>
              <p className="text-xs text-slate-300">
                Drill <span className="font-mono text-cyan-300">{redteamDrillResult.run_id}</span> ({redteamDrillResult.scenario_title}): Contained at <span className="font-mono text-emerald-300">{redteamDrillResult.target_pop}</span> in <span className="font-bold text-white">{redteamDrillResult.containment_latency_ms} ms</span> (SLA &le; {redteamDrillResult.containment_sla_ms} ms).
              </p>
              <p className="text-xs text-slate-400 font-mono">
                Merkle Record Hash: {redteamDrillResult.merkle_record_hash}
              </p>
            </div>
          )}

          {/* Metrics Banner */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Resilience Score</span>
              <p className="text-2xl font-bold text-emerald-400">{redteamMetrics?.overall_resilience_score_pct ?? 99.4}%</p>
              <span className="text-xs text-slate-400">Autonomous Edge Shield</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Mean Containment</span>
              <p className="text-2xl font-bold text-cyan-400">{redteamMetrics?.mean_containment_latency_ms ?? 10.35} ms</p>
              <span className="text-xs text-emerald-400">SLA: &le; 15.0 ms</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">eBPF Clamps Enforced</span>
              <p className="text-2xl font-bold text-purple-400">{redteamMetrics?.active_ebpf_clamps_enforced ?? 4} Clamps</p>
              <span className="text-xs text-slate-400">Zero-Copy Ingress XDP</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-1">
              <span className="text-xs font-medium text-slate-400">Zero-Day Bypasses</span>
              <p className="text-2xl font-bold text-white">0 Bypasses</p>
              <span className="text-xs text-emerald-400">100.0% Containment SLA</span>
            </div>
          </div>

          {/* Scenarios Header & Batch Launch */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <h2 className="text-base font-bold text-white flex items-center gap-2">
                <Skull className="w-4 h-4 text-red-400" />
                Autonomous Edge POP Penetration Scenarios
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Multi-vector penetration campaigns targeting hardened Anycast points of presence
              </p>
            </div>
            <button
              type="button"
              data-testid="launch-all-redteam-btn"
              onClick={handleLaunchAllRedteam}
              disabled={launchingAllRedteam}
              className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold bg-gradient-to-r from-red-600 via-rose-600 to-amber-600 hover:from-red-500 hover:to-amber-500 text-white shadow-xl transition active:scale-95 disabled:opacity-50"
            >
              <Flame className={`w-4 h-4 ${launchingAllRedteam ? "animate-spin" : ""}`} />
              Launch Full 4-Vector Red Team Battery
            </button>
          </div>

          {/* Scenario Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {(redteamScenarios.length > 0 ? redteamScenarios : [
              {
                scenario_id: "SCENARIO-STUFFING-01",
                title: "Distributed Credential Stuffing & Kerberoasting Spray",
                target_pop: "POP-US-EAST",
                adversary: "APT-FIN8",
                severity: "CRITICAL",
                attack_vector: "150k credential brute-force probes/min with randomized proxy rotation",
                expected_defense: "Autonomous eBPF XDP rate limiter & Honey-Token deception trap",
                containment_sla_ms: 15.0,
                default_containment_ms: 8.4,
                status: "READY_TO_LAUNCH",
              },
              {
                scenario_id: "SCENARIO-HIJACK-02",
                title: "TLS Session Ticket Hijacking & Token Replay Injection",
                target_pop: "POP-EU-WEST",
                adversary: "APT-41",
                severity: "CRITICAL",
                attack_vector: "Stolen ephemeral session ticket reuse & forged JWT OAuth bearer headers",
                expected_defense: "Hardware mTLS token binding re-attestation & instant revocation clamp",
                containment_sla_ms: 15.0,
                default_containment_ms: 11.2,
                status: "READY_TO_LAUNCH",
              },
              {
                scenario_id: "SCENARIO-EBPF-EVASION-03",
                title: "Kernel eBPF XDP Evasion & Fragmentation Attack",
                target_pop: "POP-US-CENTRAL",
                adversary: "Lazarus Group",
                severity: "CRITICAL",
                attack_vector: "Malformed overlapping IP packet fragments designed to evade kernel ring filters",
                expected_defense: "Kernel XDP reassembly clamp & zero-copy IP blackhole enforcement",
                containment_sla_ms: 15.0,
                default_containment_ms: 9.7,
                status: "READY_TO_LAUNCH",
              },
              {
                scenario_id: "SCENARIO-HNDL-04",
                title: "Post-Quantum Harvest-Now-Decrypt-Later (HNDL) Key Sniffing",
                target_pop: "POP-GOV-WEST",
                adversary: "APT-28",
                severity: "CRITICAL",
                attack_vector: "Passive optical splitter tap intercepting Kyber-1024 sovereign VPN tunnel",
                expected_defense: "Dynamic Dilithium seed re-keying in <15ms & Shannon entropy validation (>0.999)",
                containment_sla_ms: 15.0,
                default_containment_ms: 12.1,
                status: "READY_TO_LAUNCH",
              },
            ]).map((scen) => (
              <div
                key={scen.scenario_id}
                className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4 flex flex-col justify-between hover:border-slate-700 transition"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                      {scen.scenario_id}
                    </span>
                    <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-red-500/20 text-red-400 border border-red-500/30">
                      {scen.severity}
                    </span>
                  </div>

                  <div>
                    <h3 className="text-base font-bold text-white">{scen.title}</h3>
                    <p className="text-xs text-rose-400 font-semibold mt-0.5">Adversary: {scen.adversary}</p>
                    <p className="text-xs text-slate-400 mt-1">{scen.attack_vector}</p>
                  </div>

                  <div className="p-3 rounded-lg bg-slate-950/60 border border-slate-800/80 space-y-1 text-xs">
                    <div className="flex items-center justify-between text-slate-300">
                      <span>Target POP:</span>
                      <span className="font-mono text-cyan-300 font-semibold">{scen.target_pop}</span>
                    </div>
                    <div className="flex items-center justify-between text-slate-300">
                      <span>Defense Action:</span>
                      <span className="font-semibold text-emerald-400 text-[11px] truncate max-w-[200px]">
                        {scen.expected_defense}
                      </span>
                    </div>
                    <div className="flex items-center justify-between text-slate-300">
                      <span>Expected Latency:</span>
                      <span className="font-mono text-purple-300">{scen.default_containment_ms} ms</span>
                    </div>
                  </div>
                </div>

                <div className="pt-3 border-t border-slate-800 flex items-center justify-between">
                  <span className="text-xs text-slate-400">
                    Status: <span className="font-semibold text-emerald-400">{scen.status}</span>
                  </span>
                  <button
                    type="button"
                    data-testid="launch-redteam-scenario-btn"
                    onClick={() => handleLaunchRedteamScenario(scen.scenario_id)}
                    disabled={launchingScenarioId === scen.scenario_id}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-red-600 hover:bg-red-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                  >
                    <Crosshair className={`w-3.5 h-3.5 ${launchingScenarioId === scen.scenario_id ? "animate-spin" : ""}`} />
                    Launch Drill
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      {/* TAB 7: Autonomous SOC Escalations & IR Reports */}
      {activeTab === "soc" && (
        <div className="space-y-6">
          {/* Metrics Strip */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Total SOC Incidents
              </p>
              <p className="text-2xl font-bold text-white mt-1">
                {socMetrics ? socMetrics.total_incidents_recorded : socIncidents.length}
              </p>
              <p className="text-xs text-amber-400 mt-1">
                {socMetrics ? `${socMetrics.sev1_critical_count} SEV-1 Critical` : "2 SEV-1 Critical"}
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Mean Containment Latency
              </p>
              <p className="text-2xl font-bold text-emerald-400 mt-1">
                {socMetrics ? `${socMetrics.mean_containment_latency_ms} ms` : "9.8 ms"}
              </p>
              <p className="text-xs text-slate-400 mt-1">SLA Ceiling: 15.0 ms (100% Met)</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Slack / PagerDuty Dispatches
              </p>
              <p className="text-2xl font-bold text-indigo-400 mt-1">
                {socMetrics ? `${socMetrics.slack_dispatch_rate_pct}%` : "100%"}
              </p>
              <p className="text-xs text-emerald-400 mt-1">Zero Dropped Escalations</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Autonomous SOC Tier
              </p>
              <p className="text-sm font-bold text-purple-400 mt-2 font-mono">
                {socMetrics ? socMetrics.active_soc_tier : "AUTONOMOUS_L3"}
              </p>
              <p className="text-xs text-slate-400 mt-1">NIST SP 800-61 Rev. 2 Aligned</p>
            </div>
          </div>

          {/* Trigger Alert / Notification Banner */}
          {triggeredSocIncidentResult && (
            <div className="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 space-y-2 animate-in fade-in">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-2">
                  <CheckCircle2 className="w-5 h-5 text-amber-400 shrink-0" />
                  <span className="font-semibold text-amber-200 text-sm">
                    SOC SEV-1 Escalation Dispatched: {triggeredSocIncidentResult.incident_id}
                  </span>
                </div>
                <span className="font-mono text-xs text-amber-300">
                  {triggeredSocIncidentResult.containment_latency_ms} ms Containment
                </span>
              </div>
              <p className="text-xs text-slate-300">
                Dispatched to Slack {triggeredSocIncidentResult.slack_broadcast.channel} and PagerDuty incident{" "}
                <span className="font-mono text-amber-300">{triggeredSocIncidentResult.pagerduty_escalation.incident_key}</span>.
              </p>
              <div className="font-mono text-[11px] text-slate-400 truncate">
                Merkle Record: {triggeredSocIncidentResult.merkle_record_hash}
              </div>
            </div>
          )}

          {/* Action Header */}
          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 p-4 rounded-xl bg-slate-900 border border-slate-800">
            <div>
              <h2 className="text-sm font-bold text-white uppercase tracking-wider">
                Automated Incident Triage & PagerDuty Dispatch Roster
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Every edge POP penetration and honeynet breach triggers instant autonomous containment and compliance post-mortems.
              </p>
            </div>
            <button
              type="button"
              data-testid="trigger-soc-incident-btn"
              onClick={handleTriggerSocIncident}
              disabled={triggeringSocIncident}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-amber-600 hover:bg-amber-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
            >
              <Bell className={`w-4 h-4 ${triggeringSocIncident ? "animate-bounce" : ""}`} />
              Trigger SOC Escalation
            </button>
          </div>

          {/* Active NIST IR Report Modal View */}
          {activeReport && (
            <div className="p-6 rounded-xl bg-slate-900 border border-indigo-500/40 space-y-4">
              <div className="flex items-center justify-between gap-4 border-b border-slate-800 pb-3">
                <div className="flex items-center gap-2">
                  <FileText className="w-5 h-5 text-indigo-400" />
                  <h3 className="text-sm font-bold text-white">{activeReport.report_title}</h3>
                </div>
                <button
                  type="button"
                  onClick={() => setActiveReport(null)}
                  className="text-xs text-slate-400 hover:text-white"
                >
                  ✕ Close Report
                </button>
              </div>
              <div className="flex flex-wrap items-center gap-3 text-xs">
                <span className="px-2.5 py-1 rounded bg-indigo-950 text-indigo-300 border border-indigo-800">
                  {activeReport.compliance_standard}
                </span>
                <span className="font-mono text-slate-400 text-[11px] truncate max-w-md">
                  Seal: {activeReport.merkle_signature}
                </span>
              </div>
              <div className="p-4 rounded-lg bg-slate-950 border border-slate-800 font-mono text-xs text-slate-200 whitespace-pre-wrap leading-relaxed max-h-80 overflow-y-auto">
                {activeReport.markdown_report}
              </div>
            </div>
          )}

          {/* Incidents Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {socIncidents.map((inc) => (
              <div
                key={inc.incident_id}
                className="p-5 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-4"
              >
                <div className="space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-mono text-xs font-bold text-amber-400">
                      {inc.incident_id}
                    </span>
                    <span
                      className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                        inc.severity === "CRITICAL"
                          ? "bg-red-500/20 text-red-300 border border-red-500/30"
                          : "bg-amber-500/20 text-amber-300 border border-amber-500/30"
                      }`}
                    >
                      {inc.severity}
                    </span>
                  </div>

                  <h3 className="text-sm font-semibold text-white leading-snug">{inc.title}</h3>

                  <div className="grid grid-cols-2 gap-2 text-xs pt-2 border-t border-slate-800/80">
                    <div>
                      <span className="text-slate-400">Target Asset:</span>
                      <p className="font-semibold text-slate-200 truncate">{inc.target_asset}</p>
                    </div>
                    <div>
                      <span className="text-slate-400">Threat Actor:</span>
                      <p className="font-semibold text-rose-300 truncate">{inc.threat_actor}</p>
                    </div>
                    <div>
                      <span className="text-slate-400">Containment:</span>
                      <p className="font-mono text-emerald-400 font-semibold">{inc.containment_latency_ms} ms</p>
                    </div>
                    <div>
                      <span className="text-slate-400">eBPF Policy:</span>
                      <p className="font-mono text-purple-300 text-[11px] truncate">{inc.ebpf_rule_applied}</p>
                    </div>
                  </div>

                  <div className="flex flex-wrap items-center gap-2 pt-1">
                    <span className="px-2 py-0.5 rounded bg-slate-800 text-slate-300 text-[10px]">
                      Slack: {inc.slack_broadcast.channel}
                    </span>
                    <span className="px-2 py-0.5 rounded bg-slate-800 text-slate-300 text-[10px]">
                      PD: {inc.pagerduty_escalation.status} ({inc.pagerduty_escalation.urgency})
                    </span>
                  </div>
                </div>

                <div className="pt-3 border-t border-slate-800 flex items-center justify-between">
                  <span className="text-xs text-emerald-400 font-semibold">● {inc.status}</span>
                  <button
                    type="button"
                    data-testid="view-ir-report-btn"
                    onClick={() => handleViewIrReport(inc.incident_id)}
                    disabled={loadingReport && viewingReportId === inc.incident_id}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition active:scale-95 disabled:opacity-50"
                  >
                    <FileText className="w-3.5 h-3.5 text-indigo-400" />
                    View NIST IR Report
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      {/* TAB 8: Anycast Synthetic Load Generator (250k RPS) */}
      {activeTab === "traffic" && (
        <div className="space-y-6">
          {/* Telemetry Strip */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Cluster Throughput
              </p>
              <p className="text-2xl font-bold text-white mt-1">
                {trafficTelemetry ? `${trafficTelemetry.aggregate_cluster_rps.toLocaleString()} RPS` : "47,800 RPS"}
              </p>
              <p className="text-xs text-orange-400 mt-1">Peak Ceiling: 250,000 RPS</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Global Edge Latency
              </p>
              <p className="text-2xl font-bold text-emerald-400 mt-1">
                {trafficTelemetry ? `${trafficTelemetry.overall_mean_latency_ms} ms` : "0.14 ms"}
              </p>
              <p className="text-xs text-slate-400 mt-1">SLA Ceiling: 0.20 ms (Compliant)</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                BGP Route Flaps
              </p>
              <p className="text-2xl font-bold text-indigo-400 mt-1">
                {trafficTelemetry ? trafficTelemetry.global_bgp_route_flaps : 0}
              </p>
              <p className="text-xs text-slate-400 mt-1">Sub-45ms Convergence Guaranteed</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Generator Status
              </p>
              <p className="text-sm font-bold text-emerald-400 mt-2 font-mono">
                {trafficTelemetry?.is_test_running ? "RUNNING_ACTIVE_ATTACK" : "IDLE_MONITORING"}
              </p>
              <p className="text-xs text-slate-400 mt-1">eBPF XDP Scrubbing Engine Armed</p>
            </div>
          </div>

          {/* Run Result Banner */}
          {trafficRunResult && (
            <div className="p-4 rounded-xl bg-emerald-950/40 border border-emerald-500/40 space-y-2 animate-in fade-in">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-2">
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0" />
                  <span className="font-semibold text-emerald-200 text-sm">
                    Stress Test Completed: {trafficRunResult.run_id} ({trafficRunResult.profile_name})
                  </span>
                </div>
                <span className="font-mono text-xs text-emerald-300">
                  {trafficRunResult.peak_rps_achieved.toLocaleString()} Peak RPS
                </span>
              </div>
              <p className="text-xs text-slate-300">
                {trafficRunResult.total_packets_sent.toLocaleString()} packets dispatched;{" "}
                {trafficRunResult.packets_scrubbed_by_ebpf.toLocaleString()} scrubbed by eBPF filter at edge. Mean latency:{" "}
                {trafficRunResult.mean_edge_latency_ms} ms. SLA Preserved: YES.
              </p>
              <div className="font-mono text-[11px] text-slate-400 truncate">
                Merkle Record: {trafficRunResult.merkle_record_hash}
              </div>
            </div>
          )}

          {/* Profile Selector & Controls */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
              <div>
                <h2 className="text-sm font-bold text-white uppercase tracking-wider">
                  Select Synthetic Load Profile
                </h2>
                <p className="text-xs text-slate-400 mt-0.5">
                  Simulate up to 250k RPS Layer 4 volumetric attacks, HTTP/2 Rapid Reset streams, or organic peak enterprise bursts.
                </p>
              </div>

              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-testid="start-stress-test-btn"
                  onClick={() => handleStartTraffic(selectedProfileId)}
                  disabled={startingStressTest || trafficTelemetry?.is_test_running}
                  className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-orange-600 hover:bg-orange-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
                >
                  <Zap className={`w-4 h-4 ${startingStressTest ? "animate-spin" : ""}`} />
                  Start Stress Test
                </button>
                <button
                  type="button"
                  data-testid="stop-stress-test-btn"
                  onClick={handleStopTraffic}
                  disabled={stoppingStressTest}
                  className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition active:scale-95 disabled:opacity-50"
                >
                  Stop & Seal Run
                </button>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
              {trafficProfiles.map((prof) => (
                <div
                  key={prof.profile_id}
                  onClick={() => setSelectedProfileId(prof.profile_id)}
                  className={`p-3.5 rounded-lg border cursor-pointer transition ${
                    selectedProfileId === prof.profile_id
                      ? "bg-orange-950/30 border-orange-500/60"
                      : "bg-slate-950/60 border-slate-800 hover:border-slate-700"
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <span className="font-mono text-xs font-bold text-orange-400">
                      {prof.target_rps.toLocaleString()} RPS
                    </span>
                    <span className="text-[10px] text-slate-400 uppercase font-semibold">
                      {prof.protocol}
                    </span>
                  </div>
                  <h4 className="text-xs font-semibold text-white mt-1.5 leading-snug">{prof.name}</h4>
                  <p className="text-[11px] text-slate-400 mt-1 line-clamp-2">{prof.description}</p>
                  <p className="text-[10px] text-slate-500 mt-2 font-mono">Target: {prof.target_pop}</p>
                </div>
              ))}
            </div>
          </div>

          {/* 5 Edge Anycast POP Telemetry Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-5 gap-4">
            {trafficTelemetry?.pops.map((pop) => (
              <div
                key={pop.pop_id}
                className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-3"
              >
                <div className="flex items-center justify-between gap-1">
                  <span className="font-mono text-xs font-bold text-indigo-300">{pop.pop_id}</span>
                  <span
                    className={`px-1.5 py-0.5 rounded text-[10px] font-bold ${
                      pop.health_status === "SCRUBBING"
                        ? "bg-orange-500/20 text-orange-300 border border-orange-500/30"
                        : "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30"
                    }`}
                  >
                    {pop.health_status}
                  </span>
                </div>

                <p className="text-xs font-semibold text-white leading-tight">{pop.name}</p>

                <div className="space-y-1.5 text-xs pt-2 border-t border-slate-800">
                  <div className="flex items-center justify-between text-slate-400">
                    <span>Load:</span>
                    <span className="font-mono text-white font-semibold">
                      {pop.current_rps.toLocaleString()} RPS
                    </span>
                  </div>
                  <div className="flex items-center justify-between text-slate-400">
                    <span>Latency:</span>
                    <span className="font-mono text-emerald-400">{pop.latency_ms} ms</span>
                  </div>
                  <div className="flex items-center justify-between text-slate-400">
                    <span>eBPF Filter:</span>
                    <span className="font-mono text-purple-300 text-[11px]">{pop.ebpf_xdp_state}</span>
                  </div>
                  <div className="flex items-center justify-between text-slate-400">
                    <span>Drop Rate:</span>
                    <span className="font-mono text-rose-300">{pop.dropped_packets_pct}%</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
      {/* TAB 9: Institutional Investor LP Data Room */}
      {activeTab === "dataroom" && (
        <div className="space-y-6">
          {/* Series A Capital Call & Valuation Overview */}
          <div className="p-6 rounded-2xl bg-gradient-to-br from-slate-900 via-indigo-950/40 to-slate-900 border border-indigo-500/30 shadow-xl space-y-6">
            <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
              <div>
                <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 mb-2">
                  <Lock className="w-3.5 h-3.5" /> Cap Table Locked & FedWire Settled
                </span>
                <h2 className="text-xl font-bold text-white">
                  {dataRoomSummary ? dataRoomSummary.room_name : "SageAI Series A LP Due Diligence Portal"}
                </h2>
                <p className="text-xs text-slate-300 mt-1 max-w-2xl">
                  Verifiable cryptographic audit dossier aggregating multi-region disaster recovery SLAs, Series A stock issuance ledger, edge POP penetration certificates, and STIX threat feeds.
                </p>
              </div>

              <button
                type="button"
                data-testid="generate-lp-dossier-btn"
                onClick={handleGenerateDossier}
                disabled={generatingDossier}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Award className={`w-4 h-4 ${generatingDossier ? "animate-spin" : ""}`} />
                Generate & Seal LP Audit Dossier
              </button>
            </div>

            {/* Financial Highlights */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 pt-4 border-t border-slate-800">
              <div className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800">
                <span className="text-xs text-slate-400 font-medium">Round Capital Cleared</span>
                <p className="text-xl font-bold text-emerald-400 mt-1">
                  ${dataRoomSummary ? (dataRoomSummary.total_cleared_usd / 1e6).toFixed(1) : "6.0"}M USD
                </p>
                <p className="text-[11px] text-slate-400 mt-0.5">100% FedWire Settled</p>
              </div>

              <div className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800">
                <span className="text-xs text-slate-400 font-medium">Pre-Money Valuation</span>
                <p className="text-xl font-bold text-white mt-1">
                  ${dataRoomSummary ? (dataRoomSummary.pre_money_valuation_usd / 1e6).toFixed(0) : "42"}M USD
                </p>
                <p className="text-[11px] text-purple-400 mt-0.5">$48M Post-Money</p>
              </div>

              <div className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800">
                <span className="text-xs text-slate-400 font-medium">Total Shares Issued</span>
                <p className="text-xl font-bold text-indigo-400 mt-1">
                  {dataRoomSummary ? dataRoomSummary.total_shares_issued.toLocaleString() : "1,428,571"}
                </p>
                <p className="text-[11px] text-slate-400 mt-0.5">$4.20 / Share Par Value</p>
              </div>

              <div className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800">
                <span className="text-xs text-slate-400 font-medium">Lead Institutional LP</span>
                <p className="text-sm font-bold text-cyan-300 mt-2 truncate">
                  {dataRoomSummary ? dataRoomSummary.lead_investor : "Apex Sovereign Ventures"}
                </p>
                <p className="text-[11px] text-slate-400 mt-0.5">DGCL § 224 Compliant</p>
              </div>
            </div>
          </div>

          {/* Dossier Generated Seal Banner */}
          {auditDossier && (
            <div className="p-5 rounded-2xl bg-indigo-950/40 border border-indigo-500/50 space-y-3 animate-in fade-in shadow-xl">
              <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 border-b border-indigo-500/30 pb-3">
                <div className="flex items-center gap-2">
                  <ShieldCheck className="w-6 h-6 text-emerald-400 shrink-0" />
                  <div>
                    <h3 className="text-sm font-bold text-white">{auditDossier.title}</h3>
                    <p className="text-xs text-indigo-200">
                      Corporate Entity: <span className="font-semibold">{auditDossier.corporate_entity}</span>
                    </p>
                  </div>
                </div>
                <span className="px-3 py-1 rounded-full text-xs font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                  SEALED & VERIFIED
                </span>
              </div>

              <div className="p-3 rounded-lg bg-slate-950 border border-indigo-900/50 font-mono text-xs text-emerald-400 break-all">
                Merkle Root Seal: {auditDossier.merkle_root_seal}
              </div>

              <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs pt-2">
                <div className="p-2.5 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-400">Disaster RTO SLA:</span>
                  <p className="font-semibold text-white">{auditDossier.compliance_guarantees.disaster_recovery_rto}</p>
                </div>
                <div className="p-2.5 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-400">Edge Containment:</span>
                  <p className="font-semibold text-white">{auditDossier.compliance_guarantees.edge_containment_sla}</p>
                </div>
                <div className="p-2.5 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-400">Capital Wire:</span>
                  <p className="font-semibold text-emerald-400">{auditDossier.compliance_guarantees.fund_settlement_status}</p>
                </div>
                <div className="p-2.5 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-400">SOC 2 Type II:</span>
                  <p className="font-semibold text-cyan-300">{auditDossier.compliance_guarantees.soc2_type2_readiness}</p>
                </div>
              </div>
            </div>
          )}

          {/* Verifiable Certificates List */}
          <div className="space-y-4">
            <h3 className="text-sm font-bold text-white uppercase tracking-wider">
              Cryptographically Verifiable Institutional Audit Certificates
            </h3>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {dataRoomCertificates.map((cert) => (
                <div
                  key={cert.cert_id}
                  className="p-4 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-3"
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-[11px] font-bold text-indigo-400">
                        {cert.cert_id}
                      </span>
                      <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                        {cert.status}
                      </span>
                    </div>

                    <h4 className="text-xs font-semibold text-white leading-snug">{cert.title}</h4>
                    <p className="text-[11px] text-slate-400">{cert.standard}</p>
                  </div>

                  <div className="pt-2 border-t border-slate-800 text-[11px] space-y-1">
                    <div className="flex items-center justify-between text-slate-400">
                      <span>Domain:</span>
                      <span className="text-slate-200">{cert.domain}</span>
                    </div>
                    <div className="flex items-center justify-between text-slate-400">
                      <span>Issuer:</span>
                      <span className="text-purple-300 truncate max-w-[150px]">{cert.issuer}</span>
                    </div>
                    <div className="font-mono text-[10px] text-slate-500 truncate pt-1">
                      Hash: {cert.audit_hash}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 10: BGP Anycast Geo-Diverter & IXP Peering */}
      {activeTab === "diverter" && (
        <div className="space-y-6">
          {/* Status Strip */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Monitored Transit ASNs
              </p>
              <p className="text-2xl font-bold text-white mt-1">
                {diverterStatus ? diverterStatus.total_monitored_transit_asns : bgpTransits.length}
              </p>
              <p className="text-xs text-teal-400 mt-1">Tier-1 Global Transit Backbones</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Active IXP Diverts
              </p>
              <p className="text-2xl font-bold text-orange-400 mt-1">
                {diverterStatus ? diverterStatus.active_diverts_count : 1}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                {diverterStatus ? `${diverterStatus.diverted_traffic_pct}% Traffic Swung to IXP` : "20% Traffic Swung"}
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Mean Transit Jitter
              </p>
              <p className="text-2xl font-bold text-emerald-400 mt-1">
                {diverterStatus ? `${diverterStatus.mean_transit_jitter_ms} ms` : "5.38 ms"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Threshold Ceiling: 15.0 ms</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Convergence SLA
              </p>
              <p className="text-sm font-bold text-teal-300 mt-2 font-mono">
                SUB-35MS GUARANTEED
              </p>
              <p className="text-xs text-emerald-400 mt-1">Zero Packet Drop Peering</p>
            </div>
          </div>

          {/* Divert Notification Banner */}
          {divertNotification && (
            <div className="p-4 rounded-xl bg-teal-950/40 border border-teal-500/40 space-y-1 animate-in fade-in">
              <div className="flex items-center gap-2">
                <CheckCircle2 className="w-5 h-5 text-teal-400 shrink-0" />
                <span className="font-semibold text-teal-200 text-sm">{divertNotification}</span>
              </div>
            </div>
          )}

          {/* Transit ASNs Table */}
          <div className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4">
            <div>
              <h2 className="text-sm font-bold text-white uppercase tracking-wider">
                ISP Transit Upstream ASNs & Dynamic IXP Backup Peering
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Automatically detects transit jitter or packet loss spikes and swings Anycast ingress to high-speed IXPs in sub-35ms.
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pt-2">
              {bgpTransits.map((transit) => (
                <div
                  key={transit.transit_id}
                  className="p-4 rounded-xl bg-slate-950/60 border border-slate-800 flex flex-col justify-between space-y-3"
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-xs font-bold text-teal-400">
                        AS{transit.asn} • {transit.provider_name}
                      </span>
                      <span
                        className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                          transit.diverted
                            ? "bg-orange-500/20 text-orange-300 border border-orange-500/30"
                            : "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30"
                        }`}
                      >
                        {transit.health_status}
                      </span>
                    </div>

                    <div className="text-xs space-y-1 text-slate-300">
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Target POP:</span>
                        <span className="font-semibold text-white">{transit.target_pop}</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Primary IXP:</span>
                        <span className="text-purple-300">{transit.primary_ixp}</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Jitter:</span>
                        <span className={`font-mono ${transit.current_jitter_ms > 15 ? "text-rose-400 font-bold" : "text-emerald-400"}`}>
                          {transit.current_jitter_ms} ms
                        </span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-slate-400">Packet Loss:</span>
                        <span className={`font-mono ${transit.packet_loss_pct > 1 ? "text-rose-400 font-bold" : "text-slate-300"}`}>
                          {transit.packet_loss_pct}%
                        </span>
                      </div>
                      <div className="flex items-center justify-between pt-1 border-t border-slate-800">
                        <span className="text-slate-400">Active Path:</span>
                        <span className="font-mono text-[10px] text-teal-300 truncate max-w-[160px]">
                          {transit.active_path}
                        </span>
                      </div>
                    </div>
                  </div>

                  <div className="pt-2 border-t border-slate-800 flex items-center justify-end">
                    {transit.diverted ? (
                      <button
                        type="button"
                        data-testid="restore-transit-btn"
                        onClick={() => handleRestoreTransit(transit.transit_id)}
                        disabled={restoringTransitId === transit.transit_id}
                        className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition active:scale-95 disabled:opacity-50"
                      >
                        <RefreshCw className={`w-3.5 h-3.5 ${restoringTransitId === transit.transit_id ? "animate-spin" : ""}`} />
                        Restore Direct ASN
                      </button>
                    ) : (
                      <button
                        type="button"
                        data-testid="trigger-divert-btn"
                        onClick={() => handleTriggerDivert(transit.transit_id)}
                        disabled={divertingTransitId === transit.transit_id}
                        className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-teal-600 hover:bg-teal-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                      >
                        <GitFork className={`w-3.5 h-3.5 ${divertingTransitId === transit.transit_id ? "animate-spin" : ""}`} />
                        Divert to IXP
                      </button>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 11: Quarterly LP Investor Report Generator */}
      {activeTab === "lp_report" && (
        <div className="space-y-6">
          {/* Financial KPIs Strip */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Annual Recurring Revenue
              </p>
              <p className="text-2xl font-bold text-white mt-1">
                ${quarterlyKpis ? (quarterlyKpis.arr_usd / 1e6).toFixed(2) : "3.84"}M USD
              </p>
              <p className="text-xs text-emerald-400 mt-1">
                +{quarterlyKpis ? quarterlyKpis.yoy_growth_pct : 142}% YoY Growth
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Net Dollar Retention
              </p>
              <p className="text-2xl font-bold text-sky-400 mt-1">
                {quarterlyKpis ? quarterlyKpis.net_dollar_retention_pct : 138}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Gross Margin: {quarterlyKpis ? quarterlyKpis.gross_margin_pct : 84.5}%</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Cash Runway
              </p>
              <p className="text-2xl font-bold text-indigo-400 mt-1">
                {quarterlyKpis ? quarterlyKpis.runway_months : 32} Months
              </p>
              <p className="text-xs text-emerald-400 mt-1">
                ${quarterlyKpis ? (quarterlyKpis.cash_balance_usd / 1e6).toFixed(2) : "6.45"}M Cash Balance
              </p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Enterprise Logos
              </p>
              <p className="text-2xl font-bold text-purple-400 mt-1">
                {quarterlyKpis ? quarterlyKpis.enterprise_customers_count : 48} Logos
              </p>
              <p className="text-xs text-slate-400 mt-1">SLA Uptime: {quarterlyKpis ? quarterlyKpis.sla_uptime_pct : 99.999}%</p>
            </div>
          </div>

          {/* Action Header */}
          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 p-5 rounded-xl bg-slate-900 border border-slate-800">
            <div>
              <h2 className="text-sm font-bold text-white uppercase tracking-wider">
                Automated LP Quarterly Shareholder Letter
              </h2>
              <p className="text-xs text-slate-400 mt-0.5">
                Compiles revenue performance, SLA uptime, Series A cap table verification, and compliance seals into an immutable letter.
              </p>
            </div>

            <button
              type="button"
              data-testid="generate-quarterly-report-btn"
              onClick={handleGenerateQuarterlyReport}
              disabled={generatingQuarterlyReport}
              className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-semibold bg-sky-600 hover:bg-sky-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
            >
              <TrendingUp className={`w-4 h-4 ${generatingQuarterlyReport ? "animate-spin" : ""}`} />
              Generate & Seal Q4 Report
            </button>
          </div>

          {/* Latest Shareholder Letter View */}
          {latestReportLetter && (
            <div className="p-6 rounded-2xl bg-slate-900 border border-sky-500/40 space-y-4 shadow-xl">
              <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
                <div className="flex items-center gap-2">
                  <FileText className="w-5 h-5 text-sky-400" />
                  <h3 className="text-sm font-bold text-white">{latestReportLetter.report_id}</h3>
                </div>
                <div className="flex items-center gap-2">
                  <span className="px-2.5 py-1 rounded bg-sky-950 text-sky-300 border border-sky-800 text-xs font-semibold">
                    {latestReportLetter.quarter} {latestReportLetter.fiscal_year} Published
                  </span>
                  <span className="px-2.5 py-1 rounded bg-emerald-950 text-emerald-300 border border-emerald-800 text-xs font-bold">
                    {latestReportLetter.status}
                  </span>
                </div>
              </div>

              <div className="p-3 rounded-lg bg-slate-950 border border-slate-800 font-mono text-xs text-sky-300 break-all">
                Merkle Record Seal: {latestReportLetter.merkle_record_seal}
              </div>

              <div className="p-5 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-slate-200 whitespace-pre-wrap leading-relaxed max-h-96 overflow-y-auto">
                {latestReportLetter.markdown_letter}
              </div>

              <div className="flex flex-wrap items-center justify-between text-xs text-slate-400 pt-2 border-t border-slate-800">
                <span>Signatories: CEO ({latestReportLetter.signatories.ceo}), CFO, Lead GP ({latestReportLetter.signatories.lead_investor_gp})</span>
                <span className="text-emerald-400 font-semibold">Delaware C-Corp § 224 Compliant</span>
              </div>
            </div>
          )}
        </div>
      )}
      {/* TAB 12: Hardware Enclave Attestation (SGX / Nitro / AMD SEV) */}
      {activeTab === "enclave" && (
        <div className="space-y-6">
          {/* Enclave Metrics Strip */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Enclave Nodes
              </p>
              <p className="text-2xl font-bold text-white mt-1">
                {enclaveMetrics ? enclaveMetrics.total_enclave_nodes : enclaveNodes.length}
              </p>
              <p className="text-xs text-indigo-400 mt-1">100% Edge POP Hardware Bound</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Remote Attestation Rate
              </p>
              <p className="text-2xl font-bold text-emerald-400 mt-1">
                {enclaveMetrics ? `${enclaveMetrics.attestation_pass_rate_pct}%` : "100%"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Zero Memory Tampering</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Isolated Enclave Memory
              </p>
              <p className="text-2xl font-bold text-purple-400 mt-1">
                {enclaveMetrics ? `${enclaveMetrics.total_isolated_memory_mb.toLocaleString()} MB` : "4,608 MB"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Hardware Ring-0 Protection</p>
            </div>

            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Zero-Trust Posture
              </p>
              <p className="text-sm font-bold text-cyan-300 mt-2 font-mono">
                {enclaveMetrics ? enclaveMetrics.zero_trust_enforcement : "STRICT_HARDWARE_BOUND"}
              </p>
              <p className="text-xs text-emerald-400 mt-1">0 Key Leakage Events</p>
            </div>
          </div>

          {/* Attestation Receipt Banner */}
          {attestationReceipt && (
            <div className="p-5 rounded-2xl bg-indigo-950/40 border border-indigo-500/50 space-y-2 animate-in fade-in shadow-xl">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-2">
                  <ShieldCheck className="w-5 h-5 text-indigo-400 shrink-0" />
                  <span className="font-semibold text-indigo-200 text-sm">
                    Attestation Quote Verified: {attestationReceipt.node_id} ({attestationReceipt.enclave_type})
                  </span>
                </div>
                <span className="font-mono text-xs text-emerald-300">
                  {attestationReceipt.verification_latency_ms} ms Latency
                </span>
              </div>
              <p className="text-xs text-slate-300">
                Hardware Platform: {attestationReceipt.hardware_platform}. PCR0 measurement verified against Root CA. Protected Secrets: {attestationReceipt.secrets_locked.join(", ")}.
              </p>
              <div className="font-mono text-[11px] text-slate-400 truncate">
                Signature: {attestationReceipt.quote_signature}
              </div>
            </div>
          )}

          {/* Enclave Nodes Grid */}
          <div className="space-y-4">
            <h2 className="text-sm font-bold text-white uppercase tracking-wider">
              Edge POP Confidential Computing & Enclave Architecture
            </h2>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {enclaveNodes.map((node) => (
                <div
                  key={node.node_id}
                  className="p-5 rounded-xl bg-slate-900 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-4"
                >
                  <div className="space-y-3">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-xs font-bold text-indigo-400">
                        {node.node_id}
                      </span>
                      <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                        {node.enclave_type}
                      </span>
                    </div>

                    <div>
                      <p className="text-xs text-slate-400">Target POP: <span className="font-semibold text-white">{node.pop_id}</span></p>
                      <p className="text-xs text-slate-300 mt-0.5">{node.hardware_platform}</p>
                    </div>

                    <div className="p-2.5 rounded bg-slate-950 border border-slate-800 text-[11px] space-y-1">
                      <span className="text-slate-400 block font-semibold">Protected Secrets:</span>
                      <div className="flex flex-wrap gap-1">
                        {node.protected_secrets.map((sec) => (
                          <span key={sec} className="px-1.5 py-0.5 rounded bg-slate-900 text-indigo-300 font-mono text-[10px]">
                            {sec}
                          </span>
                        ))}
                      </div>
                    </div>

                    <div className="text-[11px] space-y-1 text-slate-400">
                      <div className="flex items-center justify-between">
                        <span>Isolated Memory:</span>
                        <span className="font-mono text-purple-300">{node.memory_isolation_mb} MB</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span>Quote Type:</span>
                        <span className="font-mono text-slate-300 text-[10px]">{node.quote_type}</span>
                      </div>
                    </div>
                  </div>

                  <div className="pt-3 border-t border-slate-800 flex items-center justify-between">
                    <span className="text-[11px] text-emerald-400 font-semibold">
                      ● {node.attestation_status}
                    </span>
                    <button
                      type="button"
                      data-testid="attest-enclave-btn"
                      onClick={() => handleAttestNode(node.node_id)}
                      disabled={attestingNodeId === node.node_id}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-indigo-600 hover:bg-indigo-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                    >
                      <Key className={`w-3.5 h-3.5 ${attestingNodeId === node.node_id ? "animate-spin" : ""}`} />
                      Attest Node
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 13: SOC 2 Type II Real-Time Auditor Observation Room */}
      {activeTab === "auditor" && (
        <div className="space-y-6">
          {/* Top Compliance Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-slate-900/90 to-emerald-950/40 border border-emerald-500/30 shadow-xl backdrop-blur-sm">
            <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-3">
                  <div className="p-2.5 rounded-xl bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                    <ShieldCheck className="w-6 h-6" />
                  </div>
                  <div>
                    <h2 className="text-xl font-bold text-white tracking-tight flex items-center gap-2">
                      AICPA SOC 2 Type II Real-Time Auditor Observation Room
                      <span className="px-2.5 py-0.5 text-xs rounded-full font-mono bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 font-semibold">
                        LIVE IMMUTABLE LEDGER
                      </span>
                    </h2>
                    <p className="text-sm text-slate-400">
                      Independent real-time observability portal with cryptographic Merkle proof streaming for accredited auditors.
                    </p>
                  </div>
                </div>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  Room: <span className="text-emerald-400 font-semibold">{soc2Summary?.room_id || "ROOM-SOC2-AICPA-LIVE-2026"}</span>
                </div>
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  Session Token: <span className="text-slate-200 font-semibold">{soc2Summary?.auditor_session_token.slice(0, 14)}...</span>
                </div>
                <button
                  type="button"
                  data-testid="issue-soc2-attestation-btn"
                  onClick={handleIssueAttestation}
                  disabled={issuingAttestation}
                  className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg shadow-emerald-900/20 transition active:scale-95 disabled:opacity-50"
                >
                  <Award className={`w-4 h-4 ${issuingAttestation ? "animate-spin" : ""}`} />
                  {issuingAttestation ? "Signing Certificate..." : "Issue Auditor Attestation"}
                </button>
              </div>
            </div>
          </div>

          {/* Attestation Certificate Banner if issued */}
          {soc2Attestation && (
            <div data-testid="soc2-attestation-banner" className="p-6 rounded-2xl bg-gradient-to-r from-emerald-950/60 via-slate-900 to-slate-900 border-2 border-emerald-500/50 shadow-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-emerald-500/30 pb-4">
                <div className="flex items-center gap-3">
                  <div className="p-2 rounded-lg bg-emerald-500/20 text-emerald-400">
                    <Award className="w-6 h-6" />
                  </div>
                  <div>
                    <h3 className="text-lg font-bold text-white">{soc2Attestation.title}</h3>
                    <p className="text-xs text-emerald-300 font-mono">Certificate ID: {soc2Attestation.attestation_id} • Period: {soc2Attestation.period}</p>
                  </div>
                </div>
                <span className="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/40">
                  {soc2Attestation.auditor.opinion}
                </span>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">Lead Signing Auditor</span>
                  <p className="text-white font-medium">{soc2Attestation.auditor.name}</p>
                  <p className="text-slate-400">{soc2Attestation.auditor.firm} ({soc2Attestation.auditor.credential})</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">Criteria Evaluated</span>
                  <p className="text-emerald-400 font-medium">{soc2Attestation.trust_services_criteria_evaluated.length} Criteria Passed</p>
                  <p className="text-slate-400">Satisfaction: {soc2Attestation.controls_satisfaction_rate}</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">Merkle Root Seal</span>
                  <p className="font-mono text-emerald-300 break-all text-[11px]">{soc2Attestation.merkle_root_seal}</p>
                </div>
              </div>

              <div className="p-3 rounded-xl bg-emerald-950/30 border border-emerald-800/40 text-xs text-slate-300">
                <span className="font-semibold text-emerald-400">Auditor Notes: </span>
                {soc2Attestation.auditor_notes}
              </div>
            </div>
          )}

          {/* Key Compliance Stats Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Compliance Posture</span>
              <div className="text-2xl font-bold text-emerald-400 mt-2 font-mono">
                {soc2Summary?.overall_compliance_score_pct ?? 99.93}%
              </div>
              <p className="text-xs text-slate-400 mt-1">Trust Services Criteria Satisfaction</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Monitored Controls</span>
              <div className="text-2xl font-bold text-white mt-2 font-mono">
                {soc2Summary?.total_controls_monitored ?? 8} / 8
              </div>
              <p className="text-xs text-slate-400 mt-1">Security, Availability & Confidentiality</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Immutable Evidence Samples</span>
              <div className="text-2xl font-bold text-cyan-400 mt-2 font-mono">
                {soc2Summary?.total_immutable_evidence_samples ?? 536}
              </div>
              <p className="text-xs text-slate-400 mt-1">Cryptographically hashed telemetry logs</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Auditor Access Tier</span>
              <div className="text-2xl font-bold text-indigo-400 mt-2 font-mono">
                {soc2Summary?.auditor_access_tier ?? "Read-Only Certified"}
              </div>
              <p className="text-xs text-slate-400 mt-1">Governing: AICPA Trust Services 2017</p>
            </div>
          </div>

          {/* AICPA Trust Services Controls Grid */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <Shield className="w-4 h-4 text-emerald-400" />
                AICPA Trust Services Criteria (TSC) Automated Controls
              </h3>
              <span className="text-xs text-slate-400">Continuous 24/7 Verification</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {soc2Controls.map((ctrl) => (
                <div
                  key={ctrl.control_id}
                  className="p-4 rounded-xl bg-slate-900/70 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-3"
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/30">
                        {ctrl.control_id}
                      </span>
                      <span className="text-[11px] font-semibold text-cyan-300">
                        {ctrl.category}
                      </span>
                    </div>
                    <p className="text-xs text-slate-300 font-medium leading-relaxed">
                      {ctrl.description}
                    </p>
                    <p className="text-[11px] text-slate-400 font-mono">
                      Engine: <span className="text-slate-300">{ctrl.automated_system}</span>
                    </p>
                  </div>

                  <div className="pt-2 border-t border-slate-800/80 space-y-1.5 text-[11px]">
                    <div className="flex items-center justify-between text-slate-400">
                      <span>Evidence Count:</span>
                      <span className="font-mono text-white font-semibold">{ctrl.sample_count}</span>
                    </div>
                    <div className="flex items-center justify-between text-slate-400">
                      <span>Compliance Score:</span>
                      <span className="font-mono text-emerald-400 font-semibold">{ctrl.compliance_score_pct}%</span>
                    </div>
                    <div className="text-slate-500 font-mono truncate text-[10px]">
                      Hash: {ctrl.latest_sample_hash.slice(0, 16)}...
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Live Immutable Evidence Stream */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Activity className="w-5 h-5 text-emerald-400" />
                <h3 className="text-base font-bold text-white">Live Cryptographic Evidence Stream</h3>
                <span className="flex h-2 w-2 relative">
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                  <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
                </span>
              </div>
              <span className="text-xs text-slate-400 font-mono">SHA-256 Merkle Provenance</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Stream ID</th>
                    <th className="pb-3 px-3">Control</th>
                    <th className="pb-3 px-3">Event Telemetry</th>
                    <th className="pb-3 px-3">Merkle Hash</th>
                    <th className="pb-3 px-3">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {soc2Evidence.slice(0, 8).map((ev) => (
                    <tr key={ev.stream_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-2.5 px-3 text-slate-400">{ev.stream_id}</td>
                      <td className="py-2.5 px-3 text-emerald-400 font-bold">{ev.control_id}</td>
                      <td className="py-2.5 px-3 text-slate-200 font-sans">{ev.event}</td>
                      <td className="py-2.5 px-3 text-cyan-300 text-[11px] truncate max-w-xs">{ev.merkle_hash}</td>
                      <td className="py-2.5 px-3">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ev.verification_status}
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
      {/* TAB 14: Autonomous Post-Quantum Lattice Key Exchange (ML-KEM / ML-DSA) */}
      {activeTab === "pqc" && (
        <div className="space-y-6">
          {/* Top PQC Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-purple-950/40 border border-violet-500/30 shadow-xl backdrop-blur-sm">
            <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-3">
                  <div className="p-2.5 rounded-xl bg-violet-500/20 text-violet-400 border border-violet-500/30">
                    <Cpu className="w-6 h-6" />
                  </div>
                  <div>
                    <h2 className="text-xl font-bold text-white tracking-tight flex items-center gap-2">
                      Autonomous Post-Quantum Lattice Key Exchange
                      <span className="px-2.5 py-0.5 text-xs rounded-full font-mono bg-violet-500/20 text-violet-300 border border-violet-500/40 font-semibold">
                        NIST FIPS 203 & 204
                      </span>
                    </h2>
                    <p className="text-sm text-slate-400">
                      Edge-wide ML-KEM-1024 & ML-DSA-87 cryptographic ratchet protecting Anycast POPs against Harvest-Now-Decrypt-Later (HNDL) adversaries.
                    </p>
                  </div>
                </div>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  Quantum Ratchet: <span className="text-violet-300 font-semibold">60s Auto-Cycle</span>
                </div>
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  CNSA 2.0: <span className="text-emerald-400 font-semibold">COMPLIANT</span>
                </div>
              </div>
            </div>
          </div>

          {/* Key Rotation Receipt Banner */}
          {pqcRotationReceipt && (
            <div data-testid="pqc-rotation-banner" className="p-6 rounded-2xl bg-gradient-to-r from-purple-950/70 via-slate-900 to-slate-900 border-2 border-violet-500/50 shadow-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-violet-500/30 pb-4">
                <div className="flex items-center gap-3">
                  <div className="p-2 rounded-lg bg-violet-500/20 text-violet-400">
                    <CheckCircle2 className="w-6 h-6" />
                  </div>
                  <div>
                    <h3 className="text-lg font-bold text-white">Lattice Key Re-Seeded: {pqcRotationReceipt.pop_name}</h3>
                    <p className="text-xs text-violet-300 font-mono">Rotation ID: {pqcRotationReceipt.rotation_id}</p>
                  </div>
                </div>
                <span className="px-3 py-1 rounded-full text-xs font-bold bg-violet-500/20 text-violet-300 border border-violet-500/40">
                  {pqcRotationReceipt.hndl_resistance_status}
                </span>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">Encapsulation Token</span>
                  <p className="font-mono text-violet-300 break-all text-[11px]">{pqcRotationReceipt.encapsulation_token}</p>
                  <p className="text-slate-400 mt-1">Suite: {pqcRotationReceipt.kem_algorithm}</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">NTT Transform Compute</span>
                  <p className="text-white font-mono text-sm font-semibold">{pqcRotationReceipt.ntt_transform_latency_us} µs</p>
                  <p className="text-slate-400">Polynomial Multiplication: AVX-512 / Neon</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">New Lattice Key Fingerprint</span>
                  <p className="font-mono text-cyan-300 break-all text-[11px]">{pqcRotationReceipt.new_public_key_fingerprint}</p>
                </div>
              </div>
            </div>
          )}

          {/* Key PQC Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Active PQC Tunnels</span>
              <div className="text-2xl font-bold text-violet-400 mt-2 font-mono">
                {pqcMetrics?.total_active_pqc_sessions ?? 8420}
              </div>
              <p className="text-xs text-slate-400 mt-1">100% Quantum-Encapsulated Traffic</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">HNDL Risk Mitigation</span>
              <div className="text-2xl font-bold text-emerald-400 mt-2 font-mono">
                {pqcMetrics?.hndl_risk_mitigation_pct ?? 100.0}%
              </div>
              <p className="text-xs text-slate-400 mt-1">Zero Harvest-Now Decrypt-Later Risk</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Avg NTT Vector Latency</span>
              <div className="text-2xl font-bold text-cyan-400 mt-2 font-mono">
                {pqcMetrics?.average_ntt_transform_latency_us ?? 13.24} µs
              </div>
              <p className="text-xs text-slate-400 mt-1">Hardware Enclave Vector Units</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Completed Rotations</span>
              <div className="text-2xl font-bold text-purple-400 mt-2 font-mono">
                {pqcMetrics?.total_rotations_completed ?? 4820}
              </div>
              <p className="text-xs text-slate-400 mt-1">Across 5 Anycast Edge POPs</p>
            </div>
          </div>

          {/* Anycast POP Post-Quantum Nodes Grid */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <ShieldCheck className="w-4 h-4 text-violet-400" />
                Anycast Edge POP Lattice Key Exchange Nodes
              </h3>
              <span className="text-xs text-slate-400">Autonomous Ratchet Active</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {pqcPops.map((pop) => (
                <div
                  key={pop.pop_id}
                  className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800 hover:border-slate-700 transition flex flex-col justify-between space-y-4"
                >
                  <div className="space-y-2.5">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-mono font-bold text-violet-400 bg-violet-500/10 px-2.5 py-0.5 rounded border border-violet-500/30">
                        {pop.pop_id}
                      </span>
                      <span className="text-[11px] font-semibold text-emerald-400">
                        ● {pop.status}
                      </span>
                    </div>

                    <div>
                      <h4 className="text-sm font-bold text-white">{pop.pop_name}</h4>
                      <p className="text-xs text-violet-300 mt-0.5 font-mono">{pop.kem_algorithm}</p>
                      <p className="text-[11px] text-slate-400 font-mono">{pop.dsa_algorithm}</p>
                    </div>

                    <div className="p-2.5 rounded-xl bg-slate-950 border border-slate-800/80 text-[11px] space-y-1">
                      <div className="flex items-center justify-between text-slate-400">
                        <span>Hybrid Suite:</span>
                        <span className="font-mono text-slate-300 text-[10px] truncate max-w-[170px]">{pop.hybrid_cipher_suite}</span>
                      </div>
                      <div className="flex items-center justify-between text-slate-400">
                        <span>NTT Accelerator:</span>
                        <span className="text-cyan-300 font-medium">{pop.ntt_acceleration}</span>
                      </div>
                      <div className="flex items-center justify-between text-slate-400">
                        <span>NTT Compute:</span>
                        <span className="font-mono text-purple-300 font-semibold">{pop.ntt_transform_us} µs</span>
                      </div>
                      <div className="flex items-center justify-between text-slate-400">
                        <span>Active Sessions:</span>
                        <span className="font-mono text-white font-semibold">{pop.active_pqc_sessions}</span>
                      </div>
                    </div>

                    <div className="text-[10px] font-mono text-slate-500 truncate">
                      Fingerprint: {pop.public_key_fingerprint}
                    </div>
                  </div>

                  <div className="pt-3 border-t border-slate-800 flex items-center justify-between">
                    <span className="text-[11px] text-emerald-400 font-semibold">
                      HNDL Score: {pop.hndl_mitigation_score_pct}%
                    </span>
                    <button
                      type="button"
                      data-testid="rotate-pqc-key-btn"
                      onClick={() => handleRotatePqcKey(pop.pop_id)}
                      disabled={rotatingPopId === pop.pop_id}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-violet-600 hover:bg-violet-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                    >
                      <RefreshCw className={`w-3.5 h-3.5 ${rotatingPopId === pop.pop_id ? "animate-spin" : ""}`} />
                      Rotate Key
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 15: Global Edge RPKI ROA BGP Route Hijack Guard */}
      {activeTab === "rpki" && (
        <div className="space-y-6">
          {/* Top RPKI Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/40 to-slate-900 border border-amber-500/30 shadow-xl backdrop-blur-sm">
            <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-4">
              <div className="space-y-1">
                <div className="flex items-center gap-3">
                  <div className="p-2.5 rounded-xl bg-amber-500/20 text-amber-400 border border-amber-500/30">
                    <Radio className="w-6 h-6" />
                  </div>
                  <div>
                    <h2 className="text-xl font-bold text-white tracking-tight flex items-center gap-2">
                      Global Edge RPKI ROA BGP Route Hijack Guard
                      <span className="px-2.5 py-0.5 text-xs rounded-full font-mono bg-amber-500/20 text-amber-300 border border-amber-500/40 font-semibold">
                        RFC 6811 / RFC 8210
                      </span>
                    </h2>
                    <p className="text-sm text-slate-400">
                      Real-time cryptographically validated Route Origin Authorization (ROA) cache syncing & line-rate eBPF XDP route blackholing.
                    </p>
                  </div>
                </div>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  RTR Cache: <span className="text-emerald-400 font-semibold">{rpkiMetrics?.rpki_cache_sync_status ?? "SYNCHRONIZED_RTR_V1"}</span>
                </div>
                <div className="px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs text-slate-400 font-mono">
                  BGP Drop: <span className="text-amber-400 font-semibold">100% LINE-RATE</span>
                </div>
              </div>
            </div>
          </div>

          {/* Mitigation Receipt Banner if triggered */}
          {rpkiMitigationReceipt && (
            <div data-testid="rpki-mitigation-banner" className="p-6 rounded-2xl bg-gradient-to-r from-amber-950/70 via-slate-900 to-slate-900 border-2 border-amber-500/50 shadow-2xl space-y-4">
              <div className="flex items-center justify-between border-b border-amber-500/30 pb-4">
                <div className="flex items-center gap-3">
                  <div className="p-2 rounded-lg bg-amber-500/20 text-amber-400">
                    <CheckCircle2 className="w-6 h-6" />
                  </div>
                  <div>
                    <h3 className="text-lg font-bold text-white">BGP Hijack Preemptively Blackholed: {rpkiMitigationReceipt.prefix}</h3>
                    <p className="text-xs text-amber-300 font-mono">Mitigation ID: {rpkiMitigationReceipt.mitigation_id}</p>
                  </div>
                </div>
                <span className="px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                  {rpkiMitigationReceipt.status}
                </span>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">Rogue Origin ASN</span>
                  <p className="font-mono text-rose-300 font-semibold text-sm">{rpkiMitigationReceipt.rogue_origin_asn}</p>
                  <p className="text-slate-400 mt-0.5">{rpkiMitigationReceipt.as_name}</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">eBPF XDP Action</span>
                  <p className="font-mono text-emerald-400 font-semibold text-sm">{rpkiMitigationReceipt.ebpf_action}</p>
                  <p className="text-slate-400 mt-0.5">Enforcement Latency: {rpkiMitigationReceipt.mitigation_latency_ms} ms</p>
                </div>
                <div className="p-3 rounded-xl bg-slate-950/70 border border-slate-800">
                  <span className="text-slate-400 block font-semibold mb-1">BGP Blackhole Community</span>
                  <p className="font-mono text-amber-300 font-semibold text-sm">{rpkiMitigationReceipt.bgp_community_injected}</p>
                  <p className="text-slate-400 mt-0.5">Poisoned Path: {rpkiMitigationReceipt.as_path_poisoned}</p>
                </div>
              </div>
            </div>
          )}

          {/* Key RPKI Stats Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Monitored Prefixes</span>
              <div className="text-2xl font-bold text-amber-400 mt-2 font-mono">
                {rpkiMetrics?.total_prefixes_monitored ?? 6}
              </div>
              <p className="text-xs text-slate-400 mt-1">Global Anycast /24 & /22 Blocks</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Valid ROA Routes</span>
              <div className="text-2xl font-bold text-emerald-400 mt-2 font-mono">
                {rpkiMetrics?.valid_roa_announcements ?? 4}
              </div>
              <p className="text-xs text-slate-400 mt-1">ARIN, RIPE, APNIC Verified</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">Detected Rogue Hijacks</span>
              <div className="text-2xl font-bold text-rose-400 mt-2 font-mono">
                {rpkiMetrics?.invalid_hijack_attempts ?? 2}
              </div>
              <p className="text-xs text-slate-400 mt-1">Sub-allocation & Rogue Origin Attacks</p>
            </div>

            <div className="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/80 backdrop-blur-sm">
              <span className="text-xs text-slate-400 font-medium uppercase tracking-wider block">BGP Spoof Drop Rate</span>
              <div className="text-2xl font-bold text-cyan-400 mt-2 font-mono">
                {rpkiMetrics?.bgp_spoof_drop_rate_pct ?? 100.0}%
              </div>
              <p className="text-xs text-slate-400 mt-1">Autonomous eBPF XDP Discard</p>
            </div>
          </div>

          {/* RPKI ROA Monitored Route Announcements Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Radio className="w-5 h-5 text-amber-400" />
                <h3 className="text-base font-bold text-white">Route Origin Authorization (ROA) Validation Feed</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">RFC 6811 Validated</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Prefix</th>
                    <th className="pb-3 px-3">Origin ASN & Network</th>
                    <th className="pb-3 px-3">Validation State</th>
                    <th className="pb-3 px-3">Trust Anchor</th>
                    <th className="pb-3 px-3">BGP Community</th>
                    <th className="pb-3 px-3 text-right">Defense Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {rpkiAnnouncements.map((ann) => (
                    <tr key={ann.announcement_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{ann.prefix}</td>
                      <td className="py-3 px-3">
                        <span className="text-amber-300 font-bold">{ann.origin_asn}</span>
                        <p className="text-[11px] text-slate-400 font-sans">{ann.as_name}</p>
                      </td>
                      <td className="py-3 px-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-semibold ${
                            ann.validation_state === "VALID"
                              ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/30"
                              : ann.validation_state === "MITIGATED"
                              ? "bg-cyan-500/10 text-cyan-400 border border-cyan-500/30"
                              : "bg-rose-500/10 text-rose-400 border border-rose-500/30"
                          }`}
                        >
                          {ann.validation_state}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-slate-300 text-[11px] font-sans">{ann.trust_anchor}</td>
                      <td className="py-3 px-3 text-slate-400 text-[11px]">{ann.bgp_community}</td>
                      <td className="py-3 px-3 text-right">
                        {ann.validation_state.includes("INVALID") ? (
                          <button
                            type="button"
                            data-testid="blackhole-hijack-btn"
                            onClick={() => handleBlackholeHijack(ann.announcement_id)}
                            disabled={blackholingId === ann.announcement_id}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                          >
                            <ShieldAlert className={`w-3.5 h-3.5 ${blackholingId === ann.announcement_id ? "animate-spin" : ""}`} />
                            Blackhole Route
                          </button>
                        ) : (
                          <span className="text-[11px] text-emerald-400 font-sans font-medium">
                            ✓ {ann.status}
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 16: In-Line Edge AI WAF & Zero-Day AST Defense Engine */}
      {activeTab === "waf" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  eBPF XDP AST Parsing Engine
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  SLA: &lt; 0.08ms Latency
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                In-Line Edge AI WAF &amp; Zero-Day AST Defense Engine
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Real-time Abstract Syntax Tree semantic parsing in kernel-space eBPF memory to detect polyglot SQLi, GraphQL bombs, SSRF bypasses, and LLM prompt injections at line-rate.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <div className="text-right">
                <p className="text-[11px] text-slate-400">eBPF Offload</p>
                <p className="text-xs font-mono font-bold text-rose-400">
                  {wafMetrics?.ebpf_xdp_offload_status || "ACTIVE_XDP_DRV"}
                </p>
              </div>
              <div className="text-right border-l border-slate-800 pl-3">
                <p className="text-[11px] text-slate-400">Rules Active</p>
                <p className="text-xs font-mono font-bold text-emerald-400">
                  {wafMetrics?.active_rules_count || 5} Grammars
                </p>
              </div>
            </div>
          </div>

          {/* Fuzzing Receipt Alert */}
          {wafFuzzReceipt && (
            <div
              data-testid="waf-fuzz-banner"
              className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldAlert className="w-5 h-5 text-rose-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-rose-300">
                      Edge AI AST Fuzzer Intercepted: {wafFuzzReceipt.payload_type.toUpperCase()}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                      {wafFuzzReceipt.decision} ({wafFuzzReceipt.ebpf_action})
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Payload: {wafFuzzReceipt.tested_payload}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    Rule: <span className="text-white">{wafFuzzReceipt.matched_rule_name}</span> ({wafFuzzReceipt.matched_rule_id}) | AST Nodes: <span className="text-white">{wafFuzzReceipt.ast_nodes_parsed}</span> | Latency: <span className="text-emerald-400 font-bold">{wafFuzzReceipt.inspection_latency_us}µs</span> | Confidence: <span className="text-rose-400 font-bold">{wafFuzzReceipt.threat_confidence_pct}%</span>
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                Hash: {wafFuzzReceipt.ast_signature_hash}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Total Blocked Attacks (24h)</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                {wafMetrics?.total_blocked_attacks_24h.toLocaleString() || "58,420"}
              </p>
              <p className="text-xs text-rose-400 mt-1">Autonomous eBPF XDP Drop</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Avg Inspection Latency</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {wafMetrics?.average_inspection_latency_us || 54.2} µs
              </p>
              <p className="text-xs text-slate-400 mt-1">Sub-100µs Line-Rate SLA</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">AST Grammar Accuracy</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {wafMetrics?.ast_grammar_accuracy_pct || 99.98}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Tree-Sitter Semantic Parsing</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Zero-Day Coverage Score</span>
              <p className="text-2xl font-bold font-mono text-rose-400 mt-1">
                {wafMetrics?.zero_day_coverage_score || 99.4}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Polyglot &amp; Prompt Injection</p>
            </div>
          </div>

          {/* WAF Rules Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <ShieldAlert className="w-5 h-5 text-rose-400" />
                <h3 className="text-base font-bold text-white">Active Edge AST Grammars &amp; Inspection Rules</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Kernel XDP Enforced</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Rule ID</th>
                    <th className="pb-3 px-3">Grammar &amp; Category</th>
                    <th className="pb-3 px-3">Target Inspection Area</th>
                    <th className="pb-3 px-3">Mode</th>
                    <th className="pb-3 px-3">Latency</th>
                    <th className="pb-3 px-3">Blocks (24h)</th>
                    <th className="pb-3 px-3 text-right">Defense Validation</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {wafRules.map((rule) => (
                    <tr key={rule.rule_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3 text-white font-bold">{rule.rule_id}</td>
                      <td className="py-3 px-3">
                        <span className="text-rose-300 font-bold">{rule.name}</span>
                        <p className="text-[11px] text-slate-400 font-sans">{rule.category.toUpperCase()}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 text-[11px] font-sans">{rule.target}</td>
                      <td className="py-3 px-3">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {rule.mode}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{rule.latency_us} µs</td>
                      <td className="py-3 px-3 text-white">{rule.blocks_24h.toLocaleString()}</td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="fuzz-waf-btn"
                          onClick={() => handleFuzzWaf(rule.category)}
                          disabled={fuzzingPayloadType === rule.category}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                        >
                          <Zap className={`w-3.5 h-3.5 ${fuzzingPayloadType === rule.category ? "animate-spin" : ""}`} />
                          Test AST Fuzzer
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 17: Multi-Cloud Sovereign HSM Remote Quorum & Zeroization Protocol */}
      {activeTab === "hsm" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-900 border border-emerald-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  FIPS 140-3 Level 4 Threshold Key Mgmt
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  3-of-5 Shamir Secret Sharing
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                Multi-Cloud Sovereign HSM Remote Quorum &amp; Zeroization Protocol
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Distributed physical HSM key shares spanning AWS, GCP, Azure, Oracle, and Equinix on-prem bare-metal. Features instant cryptographic zeroization to shred edge master keys under 15ms during hostile breach.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="zeroize-hsm-btn"
                onClick={handleZeroizeHsm}
                disabled={zeroizing}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-rose-600 hover:bg-rose-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <ShieldAlert className={`w-4 h-4 ${zeroizing ? "animate-spin" : ""}`} />
                Emergency Panic Zeroize
              </button>
            </div>
          </div>

          {/* Zeroization Wipe Receipt Alert */}
          {hsmWipeReceipt && (
            <div
              data-testid="hsm-wipe-banner"
              className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Lock className="w-5 h-5 text-rose-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-rose-300">
                      Cryptographic Zeroization Executed: {hsmWipeReceipt.action}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                      {hsmWipeReceipt.tamper_reactive_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Wipe ID: {hsmWipeReceipt.wipe_id} | Operator: {hsmWipeReceipt.operator}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    Shredded Shards: <span className="text-rose-400 font-bold">{hsmWipeReceipt.shredded_shards_count} / 5</span> | Execution Duration: <span className="text-emerald-400 font-bold">{hsmWipeReceipt.execution_duration_ms}ms</span> (SLA &lt;15ms)
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                Hash: {hsmWipeReceipt.zeroization_hash}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Active Shards Online</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {hsmMetrics?.active_shards_online || 5} / {hsmMetrics?.total_hsm_nodes || 5}
              </p>
              <p className="text-xs text-slate-400 mt-1">Cross-Cloud Distributed</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Quorum Threshold</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {hsmMetrics?.quorum_threshold_required || "3 of 5 Shards"}
              </p>
              <p className="text-xs text-emerald-400 mt-1">Status: {hsmMetrics?.quorum_status || "HEALTHY_QUORUM"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Zeroization Latency SLA</span>
              <p className="text-2xl font-bold font-mono text-rose-400 mt-1">
                &lt; {hsmMetrics?.zeroization_latency_sla_ms || 15} ms
              </p>
              <p className="text-xs text-slate-400 mt-1">Hardware Micro-Shredding</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Tamper Posture</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                {hsmMetrics?.tamper_detection_posture || "ACTIVE_PHYSICAL_MESH"}
              </p>
              <p className="text-xs text-slate-400 mt-1">FIPS 140-3 Level 4 Certified</p>
            </div>
          </div>

          {/* Sovereign HSM Nodes Grid */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Key className="w-5 h-5 text-emerald-400" />
                <h3 className="text-base font-bold text-white">Sovereign HSM Quorum Participating Hardware Nodes</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">FIPS 140-3 Level 4 Mesh</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {hsmNodes.map((node) => (
                <div
                  key={node.hsm_id}
                  className="p-4 rounded-xl bg-slate-950 border border-slate-800 hover:border-slate-700 transition space-y-3"
                >
                  <div className="flex items-start justify-between">
                    <div>
                      <h4 className="text-sm font-bold text-white">{node.provider}</h4>
                      <p className="text-xs text-slate-400 font-mono">{node.region}</p>
                    </div>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                      Shard #{node.shard_index}
                    </span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400">
                      <span>Compliance:</span>
                      <span className="text-slate-200 font-mono">{node.fips_compliance}</span>
                    </div>
                    <div className="flex justify-between text-slate-400">
                      <span>Tamper Mesh:</span>
                      <span className="text-emerald-400 font-mono">{node.tamper_resistance}</span>
                    </div>
                    <div className="flex justify-between text-slate-400">
                      <span>Status:</span>
                      <span className="text-emerald-300 font-bold">{node.status}</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 18: Automated Secondary Liquidity, 409A Valuation & ESOP Cap Table Portal */}
      {activeTab === "esop" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900 to-slate-900 border border-cyan-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                  {esopMetrics?.board_consent_standard || "DGCL § 141(f) UNANIMOUS"}
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Board Status: {esopMetrics?.board_ratification_status || "RATIFIED_AND_FILED"}
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                Automated Secondary Liquidity, 409A Valuation &amp; ESOP Cap Table Portal
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Continuous Black-Scholes 409A valuation, automated Delaware General Corporation Law § 141(f) board consents, and LP secondary tender-offer matching for early employee equity retention.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <div className="text-right">
                <p className="text-[11px] text-slate-400">Common Stock 409A FMV</p>
                <p className="text-xs font-mono font-bold text-emerald-400">
                  ${esopMetrics?.common_stock_409a_fmv_usd.toFixed(2) || "2.85"} / Share
                </p>
              </div>
              <div className="text-right border-l border-slate-800 pl-3">
                <p className="text-[11px] text-slate-400">Series A Preferred</p>
                <p className="text-xs font-mono font-bold text-cyan-400">
                  ${esopMetrics?.series_a_preferred_price_usd.toFixed(2) || "6.00"} / Share
                </p>
              </div>
            </div>
          </div>

          {/* Exercise Receipt Alert */}
          {esopExerciseReceipt && (
            <div
              data-testid="esop-exercise-banner"
              className="p-4 rounded-xl bg-cyan-500/10 border border-cyan-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-cyan-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-cyan-300">
                      Secondary Liquidity Tender Executed: {esopExerciseReceipt.employee_name}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                      {esopExerciseReceipt.status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Exercise ID: {esopExerciseReceipt.exercise_id} | Shares Tendered: {esopExerciseReceipt.shares_tendered.toLocaleString()} @ ${esopExerciseReceipt.preferred_share_price_usd.toFixed(2)}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    Net Liquidity Disbursed: <span className="text-emerald-400 font-bold">${esopExerciseReceipt.net_liquidity_disbursed_usd.toLocaleString()}</span> (Strike Cost: ${esopExerciseReceipt.strike_cost_deducted_usd.toLocaleString()}) | Rail: <span className="text-white">{esopExerciseReceipt.settlement_rail}</span>
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                DGCL Seal: {esopExerciseReceipt.dgcl_board_seal}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Post-Money Valuation</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                ${((esopMetrics?.post_money_valuation_usd || 48000000) / 1000000).toFixed(1)}M
              </p>
              <p className="text-xs text-slate-400 mt-1">Series A Cap Table</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">ESOP Pool Total</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {(esopMetrics?.total_esop_pool_shares || 1600000).toLocaleString()}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                {(esopMetrics?.total_vested_shares || 920000).toLocaleString()} Vested
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">DLOM Discount Rate</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {esopMetrics?.dlom_discount_pct || 35.0}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Black-Scholes 409A Standard</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Tender Pool Capital</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                ${((esopMetrics?.total_tender_pool_capital_usd || 750000) / 1000).toFixed(0)}k
              </p>
              <p className="text-xs text-emerald-400 mt-1">
                ${((esopMetrics?.cleared_tender_volume_usd || 0) / 1000).toFixed(0)}k Cleared
              </p>
            </div>
          </div>

          {/* Employee Equity Grants & Secondary Tender Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-cyan-400" />
                <h3 className="text-base font-bold text-white">Employee ESOP Equity Grants &amp; Tender Offer Allocations</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">DGCL § 141(f) Approved</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Grant ID &amp; Employee</th>
                    <th className="pb-3 px-3">Role</th>
                    <th className="pb-3 px-3">Granted / Vested</th>
                    <th className="pb-3 px-3">Strike Price</th>
                    <th className="pb-3 px-3">Tender Eligible</th>
                    <th className="pb-3 px-3">Gross Payout ($6.00/sh)</th>
                    <th className="pb-3 px-3 text-right">Liquidity Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {esopGrants.map((grant) => (
                    <tr key={grant.grant_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{grant.employee_name}</span>
                        <p className="text-[11px] text-slate-400">{grant.grant_id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans">{grant.role}</td>
                      <td className="py-3 px-3 text-white">
                        {grant.vested_shares.toLocaleString()} / {grant.granted_shares.toLocaleString()}
                      </td>
                      <td className="py-3 px-3 text-emerald-400">${grant.exercise_price_usd.toFixed(2)}</td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">
                        {grant.tender_eligible_shares.toLocaleString()}
                      </td>
                      <td className="py-3 px-3 text-white font-bold">
                        ${grant.gross_payout_usd.toLocaleString()}
                      </td>
                      <td className="py-3 px-3 text-right">
                        {grant.tender_status === "COMPLETED_DISBURSED" ? (
                          <span className="text-[11px] text-emerald-400 font-sans font-medium">
                            ✓ Tender Settled
                          </span>
                        ) : (
                          <button
                            type="button"
                            data-testid="exercise-esop-btn"
                            onClick={() => handleExerciseEsop(grant.grant_id)}
                            disabled={exercisingGrantId === grant.grant_id}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-cyan-600 hover:bg-cyan-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                          >
                            <DollarSign className={`w-3.5 h-3.5 ${exercisingGrantId === grant.grant_id ? "animate-spin" : ""}`} />
                            Exercise Tender
                          </button>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 19: Autonomous Kernel eBPF Zero-Trust Microsegmentation & WireGuard mTLS Mesh */}
      {activeTab === "mesh" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-teal-950/40 via-slate-900 to-slate-900 border border-teal-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-teal-500/10 text-teal-400 border border-teal-500/30">
                  Kernel cgroup v2 eBPF Packet Intercept
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Overhead: &lt; 15ns Latency
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                Autonomous Kernel eBPF Zero-Trust Microsegmentation &amp; WireGuard mTLS Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Kernel-level pod isolation preventing lateral movement across multi-tenant Kubernetes namespaces with hardware-backed SPIFFE/SPIRE workload attestation and line-rate WireGuard ChaCha20-Poly1305 mTLS tunneling.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <div className="text-right">
                <p className="text-[11px] text-slate-400">Mesh Status</p>
                <p className="text-xs font-mono font-bold text-teal-400">
                  {ebpfMetrics?.mesh_status || "ACTIVE_KERNEL_ENFORCING"}
                </p>
              </div>
              <div className="text-right border-l border-slate-800 pl-3">
                <p className="text-[11px] text-slate-400">SVID Attestation</p>
                <p className="text-xs font-mono font-bold text-emerald-400">
                  {ebpfMetrics?.spiffe_attestation_rate_pct || 100}%
                </p>
              </div>
            </div>
          </div>

          {/* Pod Isolation Receipt Alert */}
          {ebpfIsolationReceipt && (
            <div
              data-testid="ebpf-isolation-banner"
              className="p-4 rounded-xl bg-teal-500/10 border border-teal-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldAlert className="w-5 h-5 text-teal-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-teal-300">
                      Workload Quarantined: {ebpfIsolationReceipt.pod_id}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-teal-500/20 text-teal-300 border border-teal-500/40">
                      {ebpfIsolationReceipt.action}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Filter: {ebpfIsolationReceipt.ebpf_filter} | Cgroup: {ebpfIsolationReceipt.cgroup_v2_id} | Namespace: {ebpfIsolationReceipt.namespace}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    Reason: <span className="text-rose-400 font-bold">{ebpfIsolationReceipt.reason}</span> | Containment Latency: <span className="text-emerald-400 font-bold">{ebpfIsolationReceipt.containment_latency_us}µs</span>
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                Seal: {ebpfIsolationReceipt.merkle_seal.slice(0, 16)}...
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Monitored Pods</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                {ebpfMetrics?.total_workload_pods || 5} Workloads
              </p>
              <p className="text-xs text-teal-400 mt-1">{ebpfMetrics?.active_ebpf_cgroup_programs || 15} eBPF Programs</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Packet Overhead</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {ebpfMetrics?.packet_inspection_overhead_ns || 14.8} ns
              </p>
              <p className="text-xs text-slate-400 mt-1">Zero-Latency Kernel Hook</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Lateral Moves Blocked</span>
              <p className="text-2xl font-bold font-mono text-rose-400 mt-1">
                {(ebpfMetrics?.lateral_movement_attempts_blocked_24h || 2546).toLocaleString()}
              </p>
              <p className="text-xs text-slate-400 mt-1">24h Autonomous Drop All</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">WireGuard mTLS Links</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {ebpfMetrics?.wireguard_mtls_links || 5} Active Peers
              </p>
              <p className="text-xs text-slate-400 mt-1">ChaCha20-Poly1305 Line-Rate</p>
            </div>
          </div>

          {/* Workload Pods Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Network className="w-5 h-5 text-teal-400" />
                <h3 className="text-base font-bold text-white">Kubernetes Pod Workloads &amp; Zero-Trust SVID Attestation</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">cgroup v2 Bound</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Pod ID &amp; Namespace</th>
                    <th className="pb-3 px-3">SPIFFE Workload SVID</th>
                    <th className="pb-3 px-3">cgroup v2 &amp; WireGuard Peer</th>
                    <th className="pb-3 px-3">Policy State</th>
                    <th className="pb-3 px-3">Packets / Drops</th>
                    <th className="pb-3 px-3 text-right">Quarantine Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {ebpfWorkloads.map((pod) => (
                    <tr key={pod.pod_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{pod.pod_id}</span>
                        <p className="text-[11px] text-slate-400">{pod.namespace}</p>
                      </td>
                      <td className="py-3 px-3 text-teal-300 font-sans text-[11px]">{pod.spiffe_id}</td>
                      <td className="py-3 px-3">
                        <span className="text-slate-300">{pod.cgroup_v2_id}</span>
                        <p className="text-[11px] text-slate-500">{pod.wireguard_peer}</p>
                      </td>
                      <td className="py-3 px-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-semibold ${
                            pod.status === "ISOLATED_QUARANTINE"
                              ? "bg-rose-500/10 text-rose-400 border border-rose-500/30"
                              : pod.status === "SUSPICIOUS_ANOMALY"
                              ? "bg-amber-500/10 text-amber-400 border border-amber-500/30"
                              : "bg-emerald-500/10 text-emerald-400 border border-emerald-500/30"
                          }`}
                        >
                          {pod.policy_state}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-slate-400">
                        {pod.packets_scanned.toLocaleString()} / <span className="text-rose-400">{pod.drops_24h}</span>
                      </td>
                      <td className="py-3 px-3 text-right">
                        {pod.status === "ISOLATED_QUARANTINE" ? (
                          <span className="text-[11px] text-rose-400 font-sans font-medium">
                            ✓ In Kernel Quarantine
                          </span>
                        ) : (
                          <button
                            type="button"
                            data-testid="isolate-pod-btn"
                            onClick={() => handleIsolatePod(pod.pod_id)}
                            disabled={isolatingPodId === pod.pod_id}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-teal-600 hover:bg-teal-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                          >
                            <ShieldAlert className={`w-3.5 h-3.5 ${isolatingPodId === pod.pod_id ? "animate-spin" : ""}`} />
                            Quarantine Pod
                          </button>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 20: Sub-Millisecond Global DB Cross-Region Shard Quorum & Chaos Evacuation Engine */}
      {activeTab === "quorum" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-900 border border-amber-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Multi-Cloud Raft Consensus Engine
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  SLA: RPO=0 | RTO &lt; 12ms
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                Sub-Millisecond Global DB Cross-Region Shard Quorum &amp; Chaos Evacuation Engine
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Distributed database quorum bridging AWS Aurora Global, Google Cloud Spanner, and Azure Cosmos DB with zero write data loss and automated brownout evacuation to immutable WORM storage.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="evacuate-region-btn"
                onClick={handleEvacuateRegion}
                disabled={evacuatingRegion}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-amber-600 hover:bg-amber-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Server className={`w-4 h-4 ${evacuatingRegion ? "animate-spin" : ""}`} />
                Simulate Region Evacuation
              </button>
            </div>
          </div>

          {/* Evacuation Receipt Alert */}
          {dbEvacuationReceipt && (
            <div
              data-testid="db-evacuation-banner"
              className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Server className="w-5 h-5 text-amber-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-amber-300">
                      Raft Chaos Failover Accomplished: {dbEvacuationReceipt.promoted_leader}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                      Term #{dbEvacuationReceipt.new_raft_term}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Evacuated: {dbEvacuationReceipt.evacuated_region} | New Leader: {dbEvacuationReceipt.promoted_provider} | WAL Index: #{dbEvacuationReceipt.wal_commit_index}
                  </p>
                  <p className="text-[11px] text-slate-400">
                    Failover Duration: <span className="text-emerald-400 font-bold">{dbEvacuationReceipt.failover_duration_ms}ms</span> (SLA &lt;12ms) | WORM Seal: <span className="text-white font-mono">{dbEvacuationReceipt.worm_merkle_seal.slice(0, 16)}...</span>
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                ID: {dbEvacuationReceipt.evacuation_id}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Total Shard Nodes</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                {dbMetrics?.total_db_nodes || 5} Shards
              </p>
              <p className="text-xs text-amber-400 mt-1">Cross-Cloud Distributed</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Raft Quorum State</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {dbMetrics?.raft_quorum_status || "HEALTHY_3_OF_5"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Term #{dbMetrics?.raft_term || 42}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Failover SLA / RTO</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                &lt; {dbMetrics?.rto_failover_sla_ms || 12.0} ms
              </p>
              <p className="text-xs text-emerald-400 mt-1">RPO: {dbMetrics?.rpo_seconds || 0.0}s (Zero Loss)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Immutable WORM Sync</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                WAL #{dbMetrics?.committed_wal_index.toLocaleString() || "948,102"}
              </p>
              <p className="text-xs text-slate-400 mt-1">{dbMetrics?.immutable_worm_sync_status || "CONTINUOUS_REPLICATED"}</p>
            </div>
          </div>

          {/* Shard Nodes Grid */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Server className="w-5 h-5 text-amber-400" />
                <h3 className="text-base font-bold text-white">Multi-Cloud Raft Consensus Database Shard Nodes</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Cross-Region Synchronized</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {dbNodes.map((node) => (
                <div
                  key={node.node_id}
                  className="p-4 rounded-xl bg-slate-950 border border-slate-800 hover:border-slate-700 transition space-y-3"
                >
                  <div className="flex items-start justify-between">
                    <div>
                      <h4 className="text-sm font-bold text-white">{node.provider}</h4>
                      <p className="text-xs text-slate-400 font-mono">{node.region}</p>
                    </div>
                    <span
                      className={`px-2 py-0.5 rounded text-[10px] font-mono font-semibold ${
                        node.raft_role === "LEADER"
                          ? "bg-amber-500/20 text-amber-300 border border-amber-500/40"
                          : "bg-slate-800 text-slate-300 border border-slate-700"
                      }`}
                    >
                      {node.raft_role}
                    </span>
                  </div>
                  <div className="space-y-1 text-xs">
                    <div className="flex justify-between text-slate-400">
                      <span>Shard ID:</span>
                      <span className="text-slate-200 font-mono">{node.shard_id}</span>
                    </div>
                    <div className="flex justify-between text-slate-400">
                      <span>Engine:</span>
                      <span className="text-slate-300 font-mono">{node.storage_engine}</span>
                    </div>
                    <div className="flex justify-between text-slate-400">
                      <span>Lag:</span>
                      <span className="text-emerald-400 font-bold">{node.replication_lag_ms} ms</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
      {/* TAB 21: Series B Growth Engine, SEC Form S-1 Draft Generator & FX Treasury Portal */}
      {activeTab === "s1" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-indigo-950/40 via-slate-900 to-slate-900 border border-indigo-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  SEC Regulation S-K Registration
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Valuation: $120M Post-Money
                </span>
              </div>
              <h2 className="text-xl font-bold text-white tracking-tight">
                Series B Growth Engine, SEC Form S-1 Draft Generator &amp; FX Treasury Portal
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Institutional Series B growth modeling ($25M round @ $120M valuation, 142% NRR, 58% Rule of 40), multi-currency global FX treasury reserves, and automated SEC Form S-1 prospectus compilation.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="generate-s1-btn"
                onClick={handleGenerateProspectus}
                disabled={generatingProspectus}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-indigo-600 hover:bg-indigo-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <FileText className={`w-4 h-4 ${generatingProspectus ? "animate-spin" : ""}`} />
                Compile SEC Form S-1
              </button>
            </div>
          </div>

          {/* S-1 Prospectus Receipt Alert */}
          {seriesBS1Receipt && (
            <div
              data-testid="s1-prospectus-banner"
              className="p-4 rounded-xl bg-indigo-500/10 border border-indigo-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <FileText className="w-5 h-5 text-indigo-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-indigo-300">
                      SEC Form S-1 Registration Statement Compiled: {seriesBS1Receipt.filing_entity}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-indigo-500/20 text-indigo-300 border border-indigo-500/40">
                      {seriesBS1Receipt.status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    ID: {seriesBS1Receipt.prospectus_id} | Framework: {seriesBS1Receipt.regulatory_framework} | Audited ARR: ${((seriesBS1Receipt.arr_audited_usd || 14800000) / 1000000).toFixed(1)}M
                  </p>
                  <p className="text-[11px] text-slate-400">
                    EDGAR Submission Seal: <span className="text-emerald-400 font-mono font-bold">{seriesBS1Receipt.edgar_submission_seal}</span> | Sections Compiled: <span className="text-white font-bold">{seriesBS1Receipt.sections_compiled} Regulatory Items</span>
                  </p>
                </div>
              </div>
              <span className="text-[10px] font-mono text-slate-400 shrink-0">
                {seriesBS1Receipt.shares_registered_offering}
              </span>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Current ARR &amp; NRR</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                ${((seriesBOverview?.current_arr_usd || 14800000) / 1000000).toFixed(1)}M ARR
              </p>
              <p className="text-xs text-slate-400 mt-1">NRR: {seriesBOverview?.net_revenue_retention_pct || 142.0}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Series B Post-Money</span>
              <p className="text-2xl font-bold font-mono text-white mt-1">
                ${((seriesBOverview?.series_b_post_money_valuation_usd || 120000000) / 1000000).toFixed(0)}M
              </p>
              <p className="text-xs text-indigo-400 mt-1">${((seriesBOverview?.series_b_target_raise_usd || 25000000) / 1000000).toFixed(0)}M Target Raise</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Rule of 40 / Payback</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {seriesBOverview?.rule_of_40_score || 58.0}%
              </p>
              <p className="text-xs text-slate-400 mt-1">CAC Payback: {seriesBOverview?.cac_payback_months || 7.2} mo</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Global Treasury Reserves</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                ${((seriesBTreasury?.total_reserves_usd_equivalent || 14200000) / 1000000).toFixed(1)}M
              </p>
              <p className="text-xs text-slate-400 mt-1">{seriesBTreasury?.fx_hedging_posture || "AUTONOMOUS_DERIVATIVE_COLLAR_ACTIVE"}</p>
            </div>
          </div>

          {/* Treasury Accounts Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-indigo-400" />
                <h3 className="text-base font-bold text-white">Multi-Currency Global Treasury Reserves &amp; FX Derivative Posture</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Automated FX Collar Hedged</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Account ID &amp; Currency</th>
                    <th className="pb-3 px-3">Custody Institution</th>
                    <th className="pb-3 px-3">Native Balance</th>
                    <th className="pb-3 px-3">USD Equivalent</th>
                    <th className="pb-3 px-3">Financial Instrument</th>
                    <th className="pb-3 px-3 text-right">Yield APY</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {seriesBTreasury?.accounts.map((acc) => (
                    <tr key={acc.account_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{acc.currency}</span>
                        <p className="text-[11px] text-slate-400">{acc.account_id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans">{acc.custody_bank}</td>
                      <td className="py-3 px-3 text-white font-bold">
                        {acc.balance.toLocaleString()} {acc.currency}
                      </td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">
                        ${acc.balance_usd.toLocaleString()}
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {acc.instrument}
                      </td>
                      <td className="py-3 px-3 text-right text-cyan-300 font-bold">
                        {acc.yield_apy_pct.toFixed(2)}%
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 22: Autonomous AI Data Security Posture Management (DSPM) & Real-Time Kernel PII/Secret Firewall */}
      {activeTab === "dspm" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-violet-950/40 via-slate-900 to-slate-900 border border-violet-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-violet-500/10 text-violet-400 border border-violet-500/30">
                  Kernel Ring-Buffer DSPM Defense
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Latency: &lt;0.40μs | Prevention Rate: 99.998%
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <ShieldAlert className="w-6 h-6 text-violet-400" />
                Autonomous AI Data Security Posture Management &amp; PII Firewall
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Continuous deep in-memory inspection of prompt payloads, model context windows, and vector databases. Eliminates secret leaks and PII exposure before inference tokens hit GPU tensor clusters.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="purge-dspm-btn"
                onClick={() => handleSanitizeDspm("LLM-Inference-Prompt-Stream")}
                disabled={sanitizingSource}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-violet-600 hover:bg-violet-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Zap className={`w-4 h-4 ${sanitizingSource ? "animate-spin" : ""}`} />
                Purge &amp; Sanitize Buffer
              </button>
            </div>
          </div>

          {/* Sanitization Receipt Alert */}
          {dspmReceipt && (
            <div
              data-testid="dspm-receipt"
              className="p-4 rounded-xl bg-violet-500/10 border border-violet-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldCheck className="w-5 h-5 text-violet-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-violet-300">
                      Buffer Sanitized &amp; Cryptographically Sealed: {dspmReceipt.source_channel}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-violet-500/20 text-violet-300 border border-violet-500/40">
                      {dspmReceipt.quarantine_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Receipt ID: <span className="text-white">{dspmReceipt.receipt_id}</span> | Target Finding: {dspmReceipt.target_finding_id}
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Audit Seal: <span className="text-violet-400">{dspmReceipt.audit_compliance_seal}</span> | Token Hash: {dspmReceipt.redacted_token_hash}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                Memory Purged: {dspmReceipt.memory_purge_enforced ? "YES" : "NO"}
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Total Prompts Scanned</span>
              <p className="text-2xl font-bold font-mono text-violet-400 mt-1">
                {dspmMetrics?.total_prompts_scanned.toLocaleString() || "1,428,590"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Zero-copy stream inspection</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">PII &amp; Secrets Intercepted</span>
              <p className="text-2xl font-bold font-mono text-rose-400 mt-1">
                {dspmMetrics?.pii_secrets_intercepted.toLocaleString() || "2,841"}
              </p>
              <p className="text-xs text-slate-400 mt-1">AWS keys, tokens, HIPAA, PCI</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">In-Memory Redaction Latency</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {dspmMetrics?.in_memory_redaction_latency_us || 0.38} μs
              </p>
              <p className="text-xs text-slate-400 mt-1">Sub-microsecond kernel ring-buffer</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Leak Prevention Rate</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {dspmMetrics?.leak_prevention_rate || "99.998%"}
              </p>
              <p className="text-xs text-slate-400 mt-1">GDPR, HIPAA, PCI-DSS, SOC 2</p>
            </div>
          </div>

          {/* Findings Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <ShieldAlert className="w-5 h-5 text-violet-400" />
                <h3 className="text-base font-bold text-white">Active Intercepted Prompt &amp; Vector Data Findings</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Continuous DSPM Telemetry</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Finding ID &amp; Channel</th>
                    <th className="pb-3 px-3">Detection Type</th>
                    <th className="pb-3 px-3">Masked Sample</th>
                    <th className="pb-3 px-3">Severity &amp; Policy</th>
                    <th className="pb-3 px-3">Status</th>
                    <th className="pb-3 px-3 text-right">Defense Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dspmFindings.map((fnd) => (
                    <tr key={fnd.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{fnd.id}</span>
                        <p className="text-[11px] text-slate-400">{fnd.source_channel}</p>
                      </td>
                      <td className="py-3 px-3 text-violet-300 font-sans text-[11px]">{fnd.detection_type}</td>
                      <td className="py-3 px-3 text-slate-300">{fnd.masked_sample}</td>
                      <td className="py-3 px-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-semibold ${
                            fnd.severity === "CRITICAL"
                              ? "bg-rose-500/10 text-rose-400 border border-rose-500/30"
                              : "bg-amber-500/10 text-amber-400 border border-amber-500/30"
                          }`}
                        >
                          {fnd.severity}
                        </span>
                        <p className="text-[10px] text-slate-400 mt-0.5">{fnd.policy_rule}</p>
                      </td>
                      <td className="py-3 px-3">
                        <span className="text-emerald-400 font-semibold">{fnd.status}</span>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="sanitize-dspm-btn"
                          onClick={() => handleSanitizeDspm(fnd.source_channel, fnd.id)}
                          disabled={sanitizingSource}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-violet-600 hover:bg-violet-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                        >
                          <Zap className="w-3.5 h-3.5" />
                          Quarantine
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 23: Multi-Cloud Real-Time GPU/CPU FinOps Cost Governor & Fluid Compute Optimizer */}
      {activeTab === "finops" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-900 border border-emerald-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Fluid Unit Economics Governor
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Gross Margin Floor: 78.0% | Active: {finopsTelemetry?.gross_margin_pct || 81.4}% (+340 bps)
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <TrendingUp className="w-6 h-6 text-emerald-400" />
                Multi-Cloud GPU/CPU FinOps Cost Governor &amp; Fluid Optimizer
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Real-time unit economics monitoring protecting profitability. Continuously tracks cost per vulnerability scan against the 78% gross margin floor while rightsizing H100 GPU clusters and serverless Cloud Run fluid instances.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="optimize-workload-btn"
                onClick={() => handleOptimizeFinops("WKL-AZURE-VECTOR-STORE")}
                disabled={optimizingWorkloadId !== null}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <TrendingUp className={`w-4 h-4 ${optimizingWorkloadId !== null ? "animate-spin" : ""}`} />
                Rightsize &amp; Throttle Workload
              </button>
            </div>
          </div>

          {/* Optimization Receipt Alert */}
          {finopsReceipt && (
            <div
              data-testid="finops-receipt"
              className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Award className="w-5 h-5 text-emerald-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-emerald-300">
                      Workload Rightsized &amp; Margin Protected: {finopsReceipt.workload_name}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                      {finopsReceipt.governor_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Receipt ID: <span className="text-white">{finopsReceipt.receipt_id}</span> | Action: {finopsReceipt.action_executed} (-{finopsReceipt.throttle_budget_pct}%)
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Projected Annual Savings: <span className="text-emerald-400 font-bold">${finopsReceipt.projected_annual_savings_usd.toLocaleString()}</span> | Verification Seal: {finopsReceipt.finops_verification_seal}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                Margin Boost: +{finopsReceipt.gross_margin_impact_bps} bps
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Cost Per Scan</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                ${finopsTelemetry?.cost_per_scan_usd.toFixed(4) || "0.0034"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Target Ceiling: ${finopsTelemetry?.target_cost_per_scan_usd.toFixed(4) || "0.0050"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Gross Margin Posture</span>
              <p className="text-2xl font-bold font-mono text-teal-400 mt-1">
                {finopsTelemetry?.gross_margin_pct || 81.4}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Floor: {finopsTelemetry?.gross_margin_floor_pct || 78.0}% (+{finopsTelemetry?.margin_buffer_bps || 340} bps)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Multi-Cloud Burn</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                ${finopsTelemetry?.hourly_burn_usd || 18.42}/hr
              </p>
              <p className="text-xs text-slate-400 mt-1">${finopsTelemetry?.daily_burn_usd || 442.08}/day (Cloud Run + GPU + AWS)</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">H100 GPU Efficiency</span>
              <p className="text-2xl font-bold font-mono text-indigo-400 mt-1">
                {finopsTelemetry?.h100_gpu_utilization_pct || 94.2}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Cold-Start: {finopsTelemetry?.cloud_run_cold_start_ms || 42.0}ms</p>
            </div>
          </div>

          {/* Workloads Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-emerald-400" />
                <h3 className="text-base font-bold text-white">Active Multi-Cloud Compute Infrastructure &amp; Unit Economics</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Live Cost Allocation</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Workload &amp; Provider</th>
                    <th className="pb-3 px-3">Resource Type</th>
                    <th className="pb-3 px-3">Hourly Burn</th>
                    <th className="pb-3 px-3">Utilization &amp; Auto-Scale</th>
                    <th className="pb-3 px-3">Efficiency Tier</th>
                    <th className="pb-3 px-3 text-right">FinOps Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {finopsWorkloads.map((w) => (
                    <tr key={w.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{w.name}</span>
                        <p className="text-[11px] text-slate-400">{w.provider}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">{w.resource_type}</td>
                      <td className="py-3 px-3">
                        <span className="text-emerald-400 font-bold">${w.cost_per_hour_usd.toFixed(2)}/hr</span>
                        <p className="text-[10px] text-slate-400">${w.cost_per_scan_usd.toFixed(4)}/scan</p>
                      </td>
                      <td className="py-3 px-3">
                        <span className="text-cyan-300 font-bold">{w.utilization_pct}%</span>
                        <p className="text-[10px] text-slate-400">{w.auto_scale_mode}</p>
                      </td>
                      <td className="py-3 px-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-semibold ${
                            w.efficiency_tier === "OPTIMAL"
                              ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/30"
                              : "bg-amber-500/10 text-amber-400 border border-amber-500/30"
                          }`}
                        >
                          {w.efficiency_tier}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="optimize-workload-btn"
                          onClick={() => handleOptimizeFinops(w.id)}
                          disabled={optimizingWorkloadId === w.id}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-600 hover:bg-emerald-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                        >
                          <TrendingUp className="w-3.5 h-3.5" />
                          Optimize
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 24: Automated Strategic M&A Due Diligence VDR & Confidential Clean-Room */}
      {activeTab === "mna" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-fuchsia-950/40 via-slate-900 to-slate-900 border border-fuchsia-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-fuchsia-500/10 text-fuchsia-400 border border-fuchsia-500/30">
                  Strategic Acquisition Clean-Room
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Target Valuation: $180M - $250M | 16.5x - 22.9x ARR
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <Award className="w-6 h-6 text-fuchsia-400" />
                Strategic M&amp;A Due Diligence VDR &amp; Confidential Clean-Room
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Cryptographically watermarked virtual data room with Merkle-sealed IP asset trees. Enables Tier-1 strategic acquirers to audit patents, architecture, and revenue contracts under strict zero-leak clean-room protocol.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="seal-cleanroom-btn"
                onClick={() => handleSealMnaCleanroom("ACQ-CISCO-CORP-DEV")}
                disabled={sealingCleanroom}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-fuchsia-600 hover:bg-fuchsia-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Award className={`w-4 h-4 ${sealingCleanroom ? "animate-spin" : ""}`} />
                Issue Clean-Room Token
              </button>
            </div>
          </div>

          {/* Cleanroom Token Receipt Alert */}
          {mnaReceipt && (
            <div
              data-testid="mna-receipt"
              className="p-4 rounded-xl bg-fuchsia-500/10 border border-fuchsia-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Lock className="w-5 h-5 text-fuchsia-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-fuchsia-300">
                      Clean-Room Ephemeral Token Issued: {mnaReceipt.acquirer_name}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-fuchsia-500/20 text-fuchsia-300 border border-fuchsia-500/40">
                      {mnaReceipt.cleanroom_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Disclosure ID: <span className="text-white">{mnaReceipt.disclosure_id}</span> | Clearance: {mnaReceipt.access_level} ({mnaReceipt.validity_hours}h validity)
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Watermark: <span className="text-fuchsia-400">{mnaReceipt.ephemeral_watermark_hash}</span> | Merkle Root: {mnaReceipt.merkle_asset_tree_root}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                Audit Seal: {mnaReceipt.audit_compliance_seal}
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Target Enterprise Value</span>
              <p className="text-2xl font-bold font-mono text-fuchsia-400 mt-1">
                {mnaOverview?.target_valuation_range || "$180M - $250M"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Implied EV/ARR: {mnaOverview?.implied_ev_arr_multiple || "16.5x - 22.9x"}</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Audited ARR &amp; NRR</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                ${((mnaOverview?.current_arr_usd || 10920000) / 1000000).toFixed(2)}M
              </p>
              <p className="text-xs text-slate-400 mt-1">NRR: {mnaOverview?.net_revenue_retention_pct || 142}% | Margin: {mnaOverview?.gross_margin_pct || 81.4}%</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Active Diligence Acquirers</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {mnaOverview?.nda_acquirers_active || 4} Strategic
              </p>
              <p className="text-xs text-slate-400 mt-1">Cisco, PANW, CrowdStrike, Microsoft</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">IP Portfolio &amp; Moat</span>
              <p className="text-2xl font-bold font-mono text-amber-400 mt-1">
                {mnaOverview?.patent_portfolio_count || 8} Patents
              </p>
              <p className="text-xs text-slate-400 mt-1">{mnaOverview?.defense_score || "TIER_1_ENTERPRISE_MOAT"}</p>
            </div>
          </div>

          {/* Acquirers Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Award className="w-5 h-5 text-fuchsia-400" />
                <h3 className="text-base font-bold text-white">Tier-1 Strategic Acquirer Manifest &amp; Diligence Clearances</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Merkle Watermarked</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Acquirer &amp; Tier</th>
                    <th className="pb-3 px-3">NDA Status</th>
                    <th className="pb-3 px-3">Clean-Room Clearance</th>
                    <th className="pb-3 px-3">Diligence Focus</th>
                    <th className="pb-3 px-3">Watermark ID &amp; Access</th>
                    <th className="pb-3 px-3 text-right">Clean-Room Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {mnaAcquirers.map((acq) => (
                    <tr key={acq.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{acq.acquirer_name}</span>
                        <p className="text-[11px] text-slate-400">{acq.tier}</p>
                      </td>
                      <td className="py-3 px-3">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {acq.nda_status}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-fuchsia-300 font-sans text-[11px]">
                        {acq.cleanroom_clearance}
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans">{acq.diligence_focus}</td>
                      <td className="py-3 px-3">
                        <span className="text-cyan-300">{acq.watermark_id}</span>
                        <p className="text-[10px] text-slate-500">{acq.last_access}</p>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="seal-cleanroom-btn"
                          onClick={() => handleSealMnaCleanroom(acq.id)}
                          disabled={sealingCleanroom}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-fuchsia-600 hover:bg-fuchsia-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                        >
                          <Lock className="w-3.5 h-3.5" />
                          Issue Token
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 25: Autonomous Continuous LLM Jailbreak, Prompt Injection & Red-Team Adversary Swarm */}
      {activeTab === "swarm_redteam" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Continuous Adversarial AI Red-Team
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Resistance: {swarmRedteamMetrics?.swarm_bypass_resistance_rate || "99.96%"} | Mitigate: {swarmRedteamMetrics?.mean_time_to_mitigate_ms || 18.2}ms
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <Flame className="w-6 h-6 text-rose-400" />
                Autonomous LLM Jailbreak, Prompt Injection &amp; Red-Team Swarm
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Self-evolving adversarial agent swarm continually bombarding inference endpoints with zero-width token smuggling, indirect RAG injections, and tool escape payloads to synthesize proactive AST defenses.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="launch-drill-btn"
                onClick={() => handleLaunchSwarmDrill("LLM-Inference-Engine", "ZERO_WIDTH_TOKEN_INJECTION")}
                disabled={launchingSwarmDrill}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-rose-600 hover:bg-rose-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Flame className={`w-4 h-4 ${launchingSwarmDrill ? "animate-spin" : ""}`} />
                Launch Adversarial Swarm Drill
              </button>
            </div>
          </div>

          {/* Drill Receipt Alert */}
          {swarmRedteamReceipt && (
            <div
              data-testid="redteam-receipt"
              className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldAlert className="w-5 h-5 text-rose-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-rose-300">
                      Adversarial Drill Completed &amp; Defense Synthesized: {swarmRedteamReceipt.target_component}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                      {swarmRedteamReceipt.drill_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Drill ID: <span className="text-white">{swarmRedteamReceipt.drill_id}</span> | Attacks Tested: {swarmRedteamReceipt.attacks_generated} ({swarmRedteamReceipt.attacks_neutralized} Neutralized)
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Synthesized Rule: <span className="text-rose-400 font-bold">{swarmRedteamReceipt.synthesized_mitigation_rule}</span> | Latency: {swarmRedteamReceipt.mitigation_latency_ms}ms | Seal: {swarmRedteamReceipt.audit_verification_seal}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                Intensity: {swarmRedteamReceipt.intensity_level}
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Total Attacks Synthesized</span>
              <p className="text-2xl font-bold font-mono text-rose-400 mt-1">
                {swarmRedteamMetrics?.total_attacks_synthesized.toLocaleString() || "52,490"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Autonomous multi-agent swarm</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Swarm Bypass Resistance</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {swarmRedteamMetrics?.swarm_bypass_resistance_rate || "99.96%"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Target component immunity</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Mean Time to Mitigate</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {swarmRedteamMetrics?.mean_time_to_mitigate_ms || 18.2} ms
              </p>
              <p className="text-xs text-slate-400 mt-1">Real-time AST filter compilation</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Auto-Generated Guardrails</span>
              <p className="text-2xl font-bold font-mono text-indigo-400 mt-1">
                {swarmRedteamMetrics?.auto_generated_guardrails || 42} Rules
              </p>
              <p className="text-xs text-slate-400 mt-1">{swarmRedteamMetrics?.active_adversarial_agents || 16} Agents Deploying</p>
            </div>
          </div>

          {/* Campaigns Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Flame className="w-5 h-5 text-rose-400" />
                <h3 className="text-base font-bold text-white">Active Adversarial Stress Campaigns &amp; Dynamic Guardrails</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">Live Red-Team Swarm</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Campaign &amp; Target</th>
                    <th className="pb-3 px-3">Adversarial Vector</th>
                    <th className="pb-3 px-3">Attempts / Neutralized</th>
                    <th className="pb-3 px-3">Success Rate &amp; Severity</th>
                    <th className="pb-3 px-3">Mitigation Status</th>
                    <th className="pb-3 px-3 text-right">Drill Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {swarmRedteamCampaigns.map((camp) => (
                    <tr key={camp.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{camp.name}</span>
                        <p className="text-[11px] text-slate-400">{camp.target_component}</p>
                      </td>
                      <td className="py-3 px-3 text-rose-300 font-sans text-[11px]">{camp.adversarial_method}</td>
                      <td className="py-3 px-3">
                        <span className="text-white">{camp.attempts_count.toLocaleString()}</span> / <span className="text-emerald-400">{camp.mitigated_count.toLocaleString()}</span>
                      </td>
                      <td className="py-3 px-3">
                        <span className="text-emerald-400 font-bold">{camp.success_rate_pct}%</span>
                        <span className="ml-2 px-1.5 py-0.5 rounded text-[10px] bg-rose-500/10 text-rose-400 border border-rose-500/30">
                          {camp.severity}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {camp.status}
                        <p className="text-[10px] text-slate-500 font-mono">{camp.mitigation_rule_id}</p>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="drill-campaign-btn"
                          onClick={() => handleLaunchSwarmDrill(camp.target_component, camp.adversarial_method)}
                          disabled={launchingSwarmDrill}
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white shadow transition active:scale-95 disabled:opacity-50"
                        >
                          <Flame className="w-3.5 h-3.5" />
                          Drill
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 26: Global Multi-Cloud Overlay WAN SDN & BGP Peering Mesh */}
      {activeTab === "wan_sdn" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-sky-950/40 via-slate-900 to-slate-900 border border-sky-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-sky-500/10 text-sky-400 border border-sky-500/30">
                  Zero-Egress BGP EVPN Fabric
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Latency: {wanTelemetry?.inter_cloud_latency_ms || 7.8}ms (&lt;{wanTelemetry?.inter_cloud_sla_ms || 8.5}ms SLA) | Egress Saved: ${wanTelemetry?.monthly_egress_cost_avoided_usd?.toLocaleString() || "48,250"}/mo
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <Network className="w-6 h-6 text-sky-400" />
                Global Multi-Cloud Overlay WAN SDN &amp; Zero-Egress BGP Peering Mesh
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                High-performance private interconnect mesh stitching AWS Direct Connect, GCP Cloud Interconnect, Azure ExpressRoute, and Cloudflare Magic WAN into a zero-egress, sub-8.5ms global transit backbone.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="optimize-wan-btn"
                onClick={handleOptimizeWanPaths}
                disabled={optimizingWan}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-sky-600 hover:bg-sky-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Zap className={`w-4 h-4 ${optimizingWan ? "animate-spin" : ""}`} />
                Optimize WAN Paths
              </button>
            </div>
          </div>

          {/* Optimization Receipt Alert */}
          {wanReceipt && (
            <div
              data-testid="wan-receipt"
              className="p-4 rounded-xl bg-sky-500/10 border border-sky-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Network className="w-5 h-5 text-sky-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-sky-300">
                      BGP EVPN Interconnect Paths Optimized: {wanReceipt.routing_policy}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-sky-500/20 text-sky-300 border border-sky-500/40">
                      {wanReceipt.mesh_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Optimization ID: <span className="text-white">{wanReceipt.optimization_id}</span> | Routes Optimized: {wanReceipt.routes_optimized_count} | Convergence: {wanReceipt.bgp_convergence_latency_ms}ms
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Projected Savings: <span className="text-emerald-400 font-bold">${wanReceipt.monthly_projected_savings_usd.toLocaleString()}/mo</span> | Seal: {wanReceipt.audit_verification_seal}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                Latency Drop: -{wanReceipt.latency_reduction_ms}ms
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Inter-Cloud Latency</span>
              <p className="text-2xl font-bold font-mono text-sky-400 mt-1">
                {wanTelemetry?.inter_cloud_latency_ms || 7.8} ms
              </p>
              <p className="text-xs text-slate-400 mt-1">SLA Ceiling: {wanTelemetry?.inter_cloud_sla_ms || 8.5} ms</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Monthly Egress Cost Avoided</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                ${wanTelemetry?.monthly_egress_cost_avoided_usd ? wanTelemetry.monthly_egress_cost_avoided_usd.toLocaleString() : "48,250"}
              </p>
              <p className="text-xs text-slate-400 mt-1">Bandwidth Alliance Direct Peer</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Active Overlay Interconnects</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                {wanTelemetry?.active_overlay_links || 6} Links
              </p>
              <p className="text-xs text-slate-400 mt-1">AWS • GCP • Azure • Cloudflare</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">BGP Peering Health</span>
              <p className="text-2xl font-bold font-mono text-teal-400 mt-1">
                {wanTelemetry?.bgp_evpn_peering_health_pct || 100}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Jitter: {wanTelemetry?.packet_jitter_ms || 0.08} ms</p>
            </div>
          </div>

          {/* Routes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Network className="w-5 h-5 text-sky-400" />
                <h3 className="text-base font-bold text-white">Direct Connect / Cloud Interconnect BGP Route Matrix</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">BGP EVPN Peering</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Route ID &amp; Source</th>
                    <th className="pb-3 px-3">Destination Cloud</th>
                    <th className="pb-3 px-3">Latency &amp; Jitter</th>
                    <th className="pb-3 px-3">Throughput</th>
                    <th className="pb-3 px-3">Egress Cost Status</th>
                    <th className="pb-3 px-3 text-right">BGP Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {wanRoutes.map((rt) => (
                    <tr key={rt.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{rt.id}</span>
                        <p className="text-[11px] text-slate-400">{rt.source}</p>
                      </td>
                      <td className="py-3 px-3 text-sky-300 font-sans text-[11px]">{rt.destination}</td>
                      <td className="py-3 px-3">
                        <span className="text-emerald-400 font-bold">{rt.latency_ms} ms</span>
                        <p className="text-[10px] text-slate-500">{rt.jitter_ms} ms jitter</p>
                      </td>
                      <td className="py-3 px-3 text-cyan-300 font-bold">{rt.throughput_gbps} Gbps</td>
                      <td className="py-3 px-3">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {rt.egress_fee_status}
                        </span>
                      </td>
                      <td className="py-3 px-3 text-right">
                        <span className="text-teal-400 font-bold">{rt.status}</span>
                        <p className="text-[10px] text-slate-500">{rt.bgp_asn}</p>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 27: Algorithmic Liquidity Dividend Pool, Cap Table Yield Distribution & SEC Rule 144 Engine */}
      {activeTab === "dividend" && (
        <div className="space-y-6">
          {/* Header Banner */}
          <div className="p-6 rounded-2xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-slate-900 border border-amber-500/20 backdrop-blur-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold tracking-wider uppercase bg-amber-500/10 text-amber-400 border border-amber-500/30">
                  Cap Table Algorithmic Yield
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  Yield: {dividendPool?.annualized_distribution_yield_pct || 6.4}% APY | Pool Balance: ${dividendPool?.total_pool_balance_usd ? (dividendPool.total_pool_balance_usd / 1000000).toFixed(2) : "1.85"}M
                </span>
              </div>
              <h2 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
                <DollarSign className="w-6 h-6 text-amber-400" />
                Algorithmic Liquidity Dividend Pool &amp; SEC Rule 144 Yield Engine
              </h2>
              <p className="text-xs text-slate-400 max-w-2xl">
                Automated programmatic disbursement of retained operational cash flow to equity holders and employee option pools. Validates trading day volume caps and processes automated Form 1099-DIV tax withholdings.
              </p>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="disburse-dividend-btn"
                onClick={handleDisburseDividend}
                disabled={disbursingDividend}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-amber-600 hover:bg-amber-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <DollarSign className={`w-4 h-4 ${disbursingDividend ? "animate-spin" : ""}`} />
                Disburse Dividend
              </button>
            </div>
          </div>

          {/* Disbursement Receipt Alert */}
          {dividendReceipt && (
            <div
              data-testid="dividend-receipt"
              className="p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <DollarSign className="w-5 h-5 text-amber-400 mt-0.5 shrink-0" />
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="text-sm font-bold text-amber-300">
                      Dividend Disbursed &amp; Cap Table Settled: {dividendReceipt.distribution_round}
                    </h4>
                    <span className="px-2 py-0.5 rounded text-[10px] font-mono font-semibold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                      {dividendReceipt.disbursement_status}
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 font-mono">
                    Disbursement ID: <span className="text-white">{dividendReceipt.disbursement_id}</span> | Amount: ${dividendReceipt.disburse_amount_usd.toLocaleString()} ({dividendReceipt.beneficiaries_settled_count} Beneficiaries Settled)
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono">
                    Rule 144 Check: <span className="text-emerald-400 font-semibold">{dividendReceipt.sec_rule_144_volume_check}</span> | Tax Withholding: ${dividendReceipt.tax_withholding_processed_usd.toLocaleString()} | Seal: {dividendReceipt.audit_verification_seal}
                  </p>
                </div>
              </div>
              <span className="text-[10px] text-slate-400 shrink-0 font-mono">
                IRS 1099-DIV Processed
              </span>
            </div>
          )}

          {/* Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Total Dividend Pool Balance</span>
              <p className="text-2xl font-bold font-mono text-amber-400 mt-1">
                ${dividendPool?.total_pool_balance_usd ? (dividendPool.total_pool_balance_usd / 1000000).toFixed(2) : "1.85"}M
              </p>
              <p className="text-xs text-slate-400 mt-1">Operational cash flow allocation</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Annualized Yield APY</span>
              <p className="text-2xl font-bold font-mono text-emerald-400 mt-1">
                {dividendPool?.annualized_distribution_yield_pct || 6.4}%
              </p>
              <p className="text-xs text-slate-400 mt-1">Paid to active shareholders</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">Retained Earnings Reserve</span>
              <p className="text-2xl font-bold font-mono text-cyan-400 mt-1">
                ${dividendPool?.retained_earnings_usd ? (dividendPool.retained_earnings_usd / 1000000).toFixed(1) : "4.2"}M
              </p>
              <p className="text-xs text-slate-400 mt-1">Treasury buffer after distributions</p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800">
              <span className="text-xs text-slate-400">SEC Rule 144 Posture</span>
              <p className="text-2xl font-bold font-mono text-teal-400 mt-1">
                COMPLIANT
              </p>
              <p className="text-xs text-slate-400 mt-1">Volume Capped (&lt;1% Outstanding)</p>
            </div>
          </div>

          {/* Beneficiaries Table */}
          <div className="p-6 rounded-2xl bg-slate-900/80 border border-slate-800 backdrop-blur-sm space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <DollarSign className="w-5 h-5 text-amber-400" />
                <h3 className="text-base font-bold text-white">Cap Table Beneficiary Allocation &amp; Pro-Rata Yield Schedule</h3>
              </div>
              <span className="text-xs text-slate-400 font-mono">IRS Form 1099-DIV Enabled</span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Beneficiary Entity</th>
                    <th className="pb-3 px-3">Share Class &amp; Jurisdiction</th>
                    <th className="pb-3 px-3">Equity Share %</th>
                    <th className="pb-3 px-3">Pro-Rata Allocation</th>
                    <th className="pb-3 px-3">Tax Withholding</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dividendBeneficiaries.map((ben) => (
                    <tr key={ben.id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{ben.entity_name}</span>
                        <p className="text-[11px] text-slate-400">{ben.id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {ben.share_class}
                        <p className="text-[10px] text-slate-500 font-mono">{ben.jurisdiction}</p>
                      </td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{ben.equity_share_pct}%</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">${ben.distribution_allocation_usd.toLocaleString()}</td>
                      <td className="py-3 px-3 text-slate-400">{ben.tax_withholding_rate_pct}%</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {ben.status}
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
      {/* TAB 28: Autonomous Continuous Post-Quantum Firmware Attestation & Hardware RoT Sentinel */}
      {activeTab === "firmware_attestation" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-rose-500/10 text-rose-400 border border-rose-500/30">
                  Directive 28 &bull; NIST SP 800-193 &bull; Post-Quantum DICE
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  ML-DSA-87 RoT Verified
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Autonomous Post-Quantum Firmware Attestation &amp; Hardware Root-of-Trust (RoT) Sentinel
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Continuous cryptographic measurement of hyperscaler hardware nodes, baseboard management controllers (BMCs),
                and secure enclaves (AMD SEV-SNP, Intel SGX, AWS Nitro) with real-time zero-knowledge PCR attestation.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="attest-node-btn"
                onClick={() => handleAttestFirmwareNode("node-rot-01")}
                disabled={attestingFirmwareNode}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-rose-600 hover:bg-rose-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Cpu className={`w-4 h-4 ${attestingFirmwareNode ? "animate-spin" : ""}`} />
                Attest Hardware Node
              </button>
            </div>
          </div>

          {/* Attestation Receipt Alert */}
          {firmwareReceipt && (
            <div
              data-testid="firmware-receipt"
              className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <ShieldCheck className="w-5 h-5 text-rose-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-rose-200">
                    Hardware RoT Cryptographic Attestation Verified:{" "}
                    <span className="font-mono text-white">{firmwareReceipt.receipt_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Node <span className="font-mono text-white">{firmwareReceipt.node_id}</span> ({firmwareReceipt.hardware_silicon}) &bull; Scheme:{" "}
                    <span className="font-mono text-rose-300">{firmwareReceipt.pqc_signature_scheme}</span> &bull; Duration:{" "}
                    <span className="font-mono text-emerald-400">{firmwareReceipt.measurement_duration_ms}ms</span>
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1 truncate max-w-xl">
                    PCR Hash: {firmwareReceipt.pcr_composite_hash}
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                {firmwareReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Total Monitored Nodes</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {firmwareMetrics?.total_nodes_monitored.toLocaleString() ?? "3,840"}
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">NIST SP 800-193</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Attestation Success Rate</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                {firmwareMetrics?.verified_attestation_rate ?? 99.998}%
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Zero Drift Tolerant</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Attestation Cycle</span>
              <p className="text-xl font-bold text-rose-400 mt-1 font-mono">
                {firmwareMetrics?.mean_attestation_cycle_ms ?? 11.4}ms
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Sub-15ms Latency</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Firmware Drift Events</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {firmwareMetrics?.firmware_drift_events ?? 0}
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">Cryptographically Clean</span>
            </div>
          </div>

          {/* Enclaves & Silicon Nodes Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Cpu className="w-4 h-4 text-rose-400" />
                Hardware Silicon Nodes &amp; Enclave PCR Measurement Ledger
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {firmwareEnclaves.length} Enclaves Measured
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Node &amp; Silicon Type</th>
                    <th className="pb-3 px-3">Provider &amp; Enclave</th>
                    <th className="pb-3 px-3">PCR Composite Hash</th>
                    <th className="pb-3 px-3">PQC Signature</th>
                    <th className="pb-3 px-3">Uptime</th>
                    <th className="pb-3 px-3 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {firmwareEnclaves.map((enc) => (
                    <tr key={enc.node_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{enc.node_id}</span>
                        <p className="text-[11px] text-rose-400 font-sans">{enc.hardware_silicon}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {enc.cloud_provider}
                        <p className="text-[10px] text-slate-500 font-mono">{enc.enclave_type}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-400 truncate max-w-xs text-[10px]">
                        {enc.pcr_composite_hash}
                      </td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{enc.pqc_signature_scheme}</td>
                      <td className="py-3 px-3 text-slate-400">{enc.uptime_hours} hrs</td>
                      <td className="py-3 px-3 text-right">
                        <button
                          type="button"
                          data-testid="attest-node-single-btn"
                          onClick={() => handleAttestFirmwareNode(enc.node_id)}
                          disabled={attestingFirmwareNode}
                          className="px-2.5 py-1 rounded text-[10px] font-semibold bg-rose-500/10 hover:bg-rose-500/20 text-rose-400 border border-rose-500/30 transition"
                        >
                          Verify PCR
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
      {/* TAB 29: Dynamic Multi-Cloud Kubernetes Anycast Ingress & Fleet Balancer */}
      {activeTab === "k8s_fleet" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-blue-500/10 text-blue-400 border border-blue-500/30">
                  Directive 29 &bull; Multi-Cloud Anycast &bull; Cilium Mesh
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  12 Clusters Converged
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Dynamic Multi-Cloud Geo-Distributed Kubernetes Anycast Ingress &amp; Fleet Balancer
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Autonomous cross-cloud traffic steering orchestrating 12 Kubernetes clusters across AWS EKS, GCP GKE, and Azure AKS
                with Anycast health telemetry, auto-spillover during regional cloud outages, and sub-15ms packet ingress re-routing.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="rebalance-fleet-btn"
                onClick={handleRebalanceFleet}
                disabled={rebalancingFleet}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 hover:bg-blue-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <Layers className={`w-4 h-4 ${rebalancingFleet ? "animate-spin" : ""}`} />
                Rebalance Ingress Fleet
              </button>
            </div>
          </div>

          {/* Rebalance Receipt Alert */}
          {fleetReceipt && (
            <div
              data-testid="fleet-receipt"
              className="p-4 rounded-xl bg-blue-500/10 border border-blue-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <Activity className="w-5 h-5 text-blue-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-blue-200">
                    Kubernetes Fleet Ingress Rebalanced:{" "}
                    <span className="font-mono text-white">{fleetReceipt.receipt_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Strategy: <span className="font-mono text-white">{fleetReceipt.strategy}</span> &bull; Updated:{" "}
                    <span className="font-mono text-blue-300">{fleetReceipt.clusters_updated} Clusters</span> &bull; New Latency:{" "}
                    <span className="font-mono text-emerald-400">{fleetReceipt.new_ingress_mean_latency_ms}ms</span>
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1">
                    Audit Signature: {fleetReceipt.audit_trail_signature}
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-blue-500/20 text-blue-300 border border-blue-500/40">
                {fleetReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Active Clusters</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {fleetTelemetry?.healthy_clusters ?? 12} / {fleetTelemetry?.total_clusters ?? 12}
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">100% Health Score</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Global Fleet QPS</span>
              <p className="text-xl font-bold text-blue-400 mt-1 font-mono">
                {fleetTelemetry?.global_qps.toLocaleString() ?? "842,500"}
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Across 1,420 Nodes</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Mean Ingress Latency</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                {fleetTelemetry?.ingress_mean_latency_ms ?? 13.8}ms
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Sub-15ms Converged</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Anycast BGP VIP</span>
              <p className="text-xl font-bold text-amber-300 mt-1 font-mono">
                {fleetTelemetry?.anycast_vip ?? "198.51.100.42/24"}
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Cilium BGP Control Plane</span>
            </div>
          </div>

          {/* Clusters Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <Layers className="w-4 h-4 text-blue-400" />
                Cross-Cloud Kubernetes Cluster Ingress Matrix
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {fleetClusters.length} Regional Clusters
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Cluster ID</th>
                    <th className="pb-3 px-3">Provider &amp; Region</th>
                    <th className="pb-3 px-3">Node Count</th>
                    <th className="pb-3 px-3">Traffic Weight</th>
                    <th className="pb-3 px-3">CPU Util</th>
                    <th className="pb-3 px-3">Ingress Latency</th>
                    <th className="pb-3 px-3 text-right">Mesh Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {fleetClusters.map((cls) => (
                    <tr key={cls.cluster_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{cls.cluster_id}</span>
                        <p className="text-[11px] text-slate-400 font-sans">{cls.cloud_provider}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {cls.region}
                      </td>
                      <td className="py-3 px-3 text-slate-400">{cls.node_count} nodes</td>
                      <td className="py-3 px-3 text-blue-300 font-bold">{cls.traffic_weight_pct}%</td>
                      <td className="py-3 px-3 text-slate-400">{cls.cpu_utilization_pct}%</td>
                      <td className="py-3 px-3 text-emerald-400 font-bold">{cls.ingress_latency_ms}ms</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {cls.health_status}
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
      {/* TAB 30: Decentralized Sovereign Enterprise Bond Syndicate & Yield Curve Engine */}
      {activeTab === "bond_syndicate" && (
        <div className="space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl backdrop-blur-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                  Directive 30 &bull; $25M Facility &bull; AAA Sovereign Credit
                </span>
                <span className="flex items-center gap-1 text-xs text-emerald-400 font-mono">
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                  DTC / Euroclear Active
                </span>
              </div>
              <h2 className="text-xl font-bold text-white mt-1">
                Decentralized Sovereign Enterprise Bond Syndicate &amp; Yield Curve Engine
              </h2>
              <p className="text-xs text-slate-400 mt-1 max-w-3xl">
                Algorithmic corporate debt financing issuing $25.0M in AAA-rated collateralized sovereign enterprise notes,
                dynamic yield curve coupon settlements, automated covenant compliance checks, and real-time secondary liquidity pricing.
              </p>
            </div>
            <div className="flex items-center gap-3">
              <button
                type="button"
                data-testid="issue-tranche-btn"
                onClick={() => handleIssueBondTranche("tranche-sn-03")}
                disabled={issuingBond}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg transition active:scale-95 disabled:opacity-50"
              >
                <TrendingUp className={`w-4 h-4 ${issuingBond ? "animate-spin" : ""}`} />
                Issue Bond Tranche
              </button>
            </div>
          </div>

          {/* Issuance Receipt Alert */}
          {bondReceipt && (
            <div
              data-testid="bond-receipt"
              className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-start justify-between gap-4 animate-in fade-in"
            >
              <div className="flex items-start gap-3">
                <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
                <div className="text-xs">
                  <p className="font-semibold text-emerald-200">
                    Sovereign Bond Tranche Issued &amp; Cleared:{" "}
                    <span className="font-mono text-white">{bondReceipt.receipt_id}</span>
                  </p>
                  <p className="text-slate-300 mt-1">
                    Tranche: <span className="font-mono text-white">{bondReceipt.tranche_id}</span> ({bondReceipt.note_name}) &bull; Amount:{" "}
                    <span className="font-mono text-emerald-400">${bondReceipt.amount_issued_usd.toLocaleString()}</span> &bull; Post-DSCR:{" "}
                    <span className="font-mono text-white">{bondReceipt.dscr_ratio_post_issuance}x</span>
                  </p>
                  <p className="text-[11px] text-slate-400 font-mono mt-1">
                    Fedwire Ref: {bondReceipt.settlement_wire_reference} &bull; Clearing: {bondReceipt.clearing_agent}
                  </p>
                </div>
              </div>
              <span className="px-2.5 py-1 rounded text-[10px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                {bondReceipt.status}
              </span>
            </div>
          )}

          {/* Telemetry Metric Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Debt Facility Authorized</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                ${(bondPortfolio?.total_debt_authorized_usd ?? 25000000) / 1e6}M
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">{bondPortfolio?.credit_rating ?? "AAA"}</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Total Issued Notes</span>
              <p className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                ${(bondPortfolio?.total_debt_issued_usd ?? 15000000) / 1e6}M
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Remaining: ${(bondPortfolio?.remaining_debt_capacity_usd ?? 10000000) / 1e6}M</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">Composite Yield Curve</span>
              <p className="text-xl font-bold text-amber-300 mt-1 font-mono">
                {bondPortfolio?.composite_yield_curve_pct ?? 5.85}%
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Weighted Coupon</span>
            </div>
            <div className="p-4 rounded-xl bg-slate-900/40 border border-slate-800">
              <span className="text-xs text-slate-400">DSCR Coverage Ratio</span>
              <p className="text-xl font-bold text-white mt-1 font-mono">
                {bondPortfolio?.dscr_ratio ?? 4.82}x
              </p>
              <span className="text-[11px] text-emerald-400 font-mono">Covenant: Full Compliance</span>
            </div>
          </div>

          {/* Tranches Table */}
          <div className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <TrendingUp className="w-4 h-4 text-emerald-400" />
                Sovereign Enterprise Debt Tranches &amp; Syndicate Allocation
              </h3>
              <span className="text-xs text-slate-400 font-mono">
                {bondTranches.length} Structured Tranches
              </span>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs text-slate-300">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-medium">
                    <th className="pb-3 px-3">Note Identifier</th>
                    <th className="pb-3 px-3">Lead Syndicate Institution</th>
                    <th className="pb-3 px-3">Principal Amount</th>
                    <th className="pb-3 px-3">Coupon &amp; Tenor</th>
                    <th className="pb-3 px-3">Covenant Terms</th>
                    <th className="pb-3 px-3 text-right">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {bondTranches.map((tr) => (
                    <tr key={tr.tranche_id} className="hover:bg-slate-800/30 transition">
                      <td className="py-3 px-3">
                        <span className="text-white font-bold">{tr.note_name}</span>
                        <p className="text-[11px] text-emerald-400">{tr.tranche_id}</p>
                      </td>
                      <td className="py-3 px-3 text-slate-300 font-sans text-[11px]">
                        {tr.investor_syndicate}
                        <p className="text-[10px] text-slate-500 font-mono">Next Coupon: {tr.next_coupon_date}</p>
                      </td>
                      <td className="py-3 px-3 text-white font-bold">${tr.principal_amount_usd.toLocaleString()}</td>
                      <td className="py-3 px-3 text-amber-300 font-bold">{tr.coupon_rate_pct}% ({tr.maturity_years}yr)</td>
                      <td className="py-3 px-3 text-slate-400 text-[11px]">{tr.covenant_terms}</td>
                      <td className="py-3 px-3 text-right">
                        <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                          {tr.status}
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
