"use client";

import dynamic from "next/dynamic";
import {
  Activity,
  Anchor,
  ArrowRightLeft,
  Award,
  Bell,
  Compass,
  Cpu,
  Crosshair,
  DollarSign,
  Eye,
  FileCheck2,
  FileText,
  Flame,
  GitFork,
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
  Shield,
  ShieldAlert,
  ShieldCheck,
  Skull,
  SunMedium,
  TrendingUp,
  Waves,
  Zap,
} from "lucide-react";
import { useSyndicateState } from "./syndicate/useSyndicateState";

const PanelGroup1 = dynamic(
  () => import("./syndicate/PanelGroup1").then((m) => m.PanelGroup1),
  { ssr: false }
);
const PanelGroup2 = dynamic(
  () => import("./syndicate/PanelGroup2").then((m) => m.PanelGroup2),
  { ssr: false }
);
const PanelGroup3 = dynamic(
  () => import("./syndicate/PanelGroup3").then((m) => m.PanelGroup3),
  { ssr: false }
);
const PanelGroup4 = dynamic(
  () => import("./syndicate/PanelGroup4").then((m) => m.PanelGroup4),
  { ssr: false }
);
const PanelGroup5 = dynamic(
  () => import("./syndicate/PanelGroup5").then((m) => m.PanelGroup5),
  { ssr: false }
);
const PanelGroup6 = dynamic(
  () => import("./syndicate/PanelGroup6").then((m) => m.PanelGroup6),
  { ssr: false }
);

export default function GlobalScaleSyndicateStudio() {
  const s = useSyndicateState();
  const {
    activeTab,
    setActiveTab,
    panopticonSummary,
    graphTopology,
    graphMetrics,
    bgpStatus,
    loading,
    refreshAll,
  } = s;

  return (
    <div className="space-y-6">
      {/* Header Banner */}
      <div className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-slate-900 via-indigo-950/80 to-slate-900 border border-indigo-500/20 p-6 shadow-2xl backdrop-blur-xl">
        <div className="absolute top-0 right-0 -mr-16 -mt-16 w-80 h-80 rounded-full bg-indigo-500/10 blur-3xl pointer-events-none" />
        <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-4 relative z-10">
          <div className="space-y-2">
            <div className="flex flex-wrap items-center gap-3">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                <Globe className="w-3.5 h-3.5" /> 4 Domains Synchronized
              </span>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30">
                <Crosshair className="w-3.5 h-3.5" /> 4 Honeynet Feeds Armed
              </span>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
                <Network className="w-3.5 h-3.5" /> Maltego Link Graph Active
              </span>
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-purple-500/20 text-purple-300 border border-purple-500/30">
                <DollarSign className="w-3.5 h-3.5" /> $6.0M Series A (100% Subscribed)
              </span>
            </div>
            <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight">
              Global CTI Panopticon, BGP Anycast Failover & Series A Syndicate
            </h1>
            <p className="text-sm text-slate-300 max-w-3xl">
              Continuous dark-web surveillance across enterprise customer perimeters, proactive canary bait sinkholes de-masking adversary APTs, continuous Maltego link graph visualizer, sub-45ms Anycast BGP disaster recovery, and institutional Series A syndicate execution.
            </p>
          </div>

          <div className="flex items-center gap-3 self-stretch lg:self-auto justify-end">
            <button
              type="button"
              onClick={refreshAll}
              disabled={loading}
              className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-medium bg-slate-800/80 hover:bg-slate-700/80 text-slate-200 border border-slate-700 transition shadow-lg active:scale-95 disabled:opacity-50"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
              Sync Feeds
            </button>
          </div>
        </div>

        {/* Global Stats Strip */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6 pt-6 border-t border-indigo-500/20">
          <div className="p-3.5 rounded-xl bg-slate-800/50 border border-slate-700/50">
            <p className="text-xs font-medium text-slate-400">Dark Web Threats Intercepted</p>
            <p className="text-xl font-bold text-white mt-1">
              {panopticonSummary ? panopticonSummary.total_darkweb_threats_intercepted : "4"}
            </p>
            <p className="text-xs text-emerald-400 mt-0.5">
              {panopticonSummary ? `${Math.round(panopticonSummary.predictive_containment_ratio * 100)}% Preemptively Shielded` : "75% Shielded"}
            </p>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-800/50 border border-slate-700/50">
            <p className="text-xs font-medium text-slate-400">Graph Clustering Coefficient</p>
            <p className="text-xl font-bold text-cyan-400 mt-1">
              {graphMetrics ? graphMetrics.threat_clustering_coefficient : "0.842"}
            </p>
            <p className="text-xs text-slate-400 mt-0.5">
              {graphTopology ? `${graphTopology.total_nodes} Nodes • ${graphTopology.total_edges} Edges` : "20 Nodes • 16 Edges"}
            </p>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-800/50 border border-slate-700/50">
            <p className="text-xs font-medium text-slate-400">Anycast Mean Latency</p>
            <p className="text-xl font-bold text-indigo-400 mt-1">
              {bgpStatus ? `${bgpStatus.overall_mean_latency_ms} ms` : "0.165 ms"}
            </p>
            <p className="text-xs text-slate-400 mt-0.5">Ceiling: 0.20 ms (Sub-45ms Failover)</p>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-800/50 border border-slate-700/50">
            <p className="text-xs font-medium text-slate-400">Series A Raise</p>
            <p className="text-xl font-bold text-emerald-400 mt-1">$6,000,000</p>
            <p className="text-xs text-purple-300 mt-0.5">100% Closed (Apex Lead $4M)</p>
          </div>
        </div>
      </div>
      {/* Tabs Bar */}
      <div className="flex border-b border-slate-800 space-x-2 overflow-x-auto">
        <button
          type="button"
          data-testid="cti-tab"
          onClick={() => setActiveTab("cti")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cti"
              ? "border-emerald-500 text-emerald-400 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4" />
          Global CTI & Dark Web Panopticon
        </button>

        <button
          type="button"
          data-testid="sinkhole-tab"
          onClick={() => setActiveTab("sinkhole")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sinkhole"
              ? "border-rose-500 text-rose-400 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Crosshair className="w-4 h-4" />
          Dark Web Sinkhole & De-Masking
        </button>

        <button
          type="button"
          data-testid="graph-tab"
          onClick={() => setActiveTab("graph")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "graph"
              ? "border-cyan-500 text-cyan-400 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4" />
          Maltego Adversary Link Graph
        </button>

        <button
          type="button"
          data-testid="bgp-tab"
          onClick={() => setActiveTab("bgp")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "bgp"
              ? "border-blue-500 text-blue-400 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4" />
          BGP Anycast Autonomous Failover
        </button>

        <button
          type="button"
          data-testid="syndicate-tab"
          onClick={() => setActiveTab("syndicate")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "syndicate"
              ? "border-purple-500 text-purple-400 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          Series A Term Sheet & Syndicate Closing
        </button>

        <button
          type="button"
          data-testid="redteam-tab"
          onClick={() => setActiveTab("redteam")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "redteam"
              ? "border-red-500 text-red-400 bg-red-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Skull className="w-4 h-4" />
          Autonomous Red Team POP Drills
        </button>

        <button
          type="button"
          data-testid="soc-tab"
          onClick={() => setActiveTab("soc")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "soc"
              ? "border-amber-500 text-amber-400 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Bell className="w-4 h-4" />
          Autonomous SOC Escalations & IR
        </button>

        <button
          type="button"
          data-testid="traffic-tab"
          onClick={() => setActiveTab("traffic")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "traffic"
              ? "border-orange-500 text-orange-400 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4" />
          Anycast Synthetic Stress (250k RPS)
        </button>

        <button
          type="button"
          data-testid="dataroom-tab"
          onClick={() => setActiveTab("dataroom")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dataroom"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4" />
          Institutional LP Data Room
        </button>

        <button
          type="button"
          data-testid="diverter-tab"
          onClick={() => setActiveTab("diverter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "diverter"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <GitFork className="w-4 h-4" />
          BGP Anycast Geo-Diverter & IXP
        </button>

        <button
          type="button"
          data-testid="lp-report-tab"
          onClick={() => setActiveTab("lp_report")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "lp_report"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4" />
          Quarterly LP Investor Report
        </button>

        <button
          type="button"
          data-testid="enclave-tab"
          onClick={() => setActiveTab("enclave")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "enclave"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4" />
          Hardware Enclave Attestation
        </button>

        <button
          type="button"
          data-testid="auditor-tab"
          onClick={() => setActiveTab("auditor")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "auditor"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldCheck className="w-4 h-4" />
          SOC 2 Type II Auditor Room
        </button>

        <button
          type="button"
          data-testid="pqc-tab"
          onClick={() => setActiveTab("pqc")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "pqc"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4" />
          Post-Quantum Lattice Exchange (ML-KEM)
        </button>

        <button
          type="button"
          data-testid="rpki-tab"
          onClick={() => setActiveTab("rpki")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "rpki"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4" />
          RPKI ROA BGP Hijack Guard
        </button>

        <button
          type="button"
          data-testid="waf-tab"
          onClick={() => setActiveTab("waf")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "waf"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4" />
          Edge AI WAF &amp; AST Defense
        </button>

        <button
          type="button"
          data-testid="hsm-tab"
          onClick={() => setActiveTab("hsm")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hsm"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4" />
          Sovereign HSM Remote Quorum
        </button>

        <button
          type="button"
          data-testid="esop-tab"
          onClick={() => setActiveTab("esop")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "esop"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          ESOP Liquidity &amp; 409A Portal
        </button>

        <button
          type="button"
          data-testid="mesh-tab"
          onClick={() => setActiveTab("mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mesh"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4" />
          eBPF Microsegmentation Mesh
        </button>

        <button
          type="button"
          data-testid="quorum-tab"
          onClick={() => setActiveTab("quorum")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quorum"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Server className="w-4 h-4" />
          Global DB Shard Quorum &amp; Chaos
        </button>

        <button
          type="button"
          data-testid="s1-tab"
          onClick={() => setActiveTab("s1")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "s1"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <FileText className="w-4 h-4" />
          Series B &amp; SEC S-1 Treasury
        </button>

        <button
          type="button"
          data-testid="dspm-tab"
          onClick={() => setActiveTab("dspm")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dspm"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4" />
          AI DSPM &amp; PII Leak Firewall
        </button>

        <button
          type="button"
          data-testid="finops-tab"
          onClick={() => setActiveTab("finops")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "finops"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4" />
          Multi-Cloud FinOps &amp; Fluid Optimizer
        </button>

        <button
          type="button"
          data-testid="mna-tab"
          onClick={() => setActiveTab("mna")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mna"
              ? "border-fuchsia-400 text-fuchsia-300 bg-fuchsia-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4" />
          Strategic M&amp;A Cleanroom &amp; VDR
        </button>

        <button
          type="button"
          data-testid="swarm-redteam-tab"
          onClick={() => setActiveTab("swarm_redteam")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "swarm_redteam"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4" />
          Autonomous Red-Team Swarm
        </button>

        <button
          type="button"
          data-testid="wan-sdn-tab"
          onClick={() => setActiveTab("wan_sdn")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wan_sdn"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4" />
          Multi-Cloud WAN SDN Mesh
        </button>

        <button
          type="button"
          data-testid="dividend-tab"
          onClick={() => setActiveTab("dividend")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dividend"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          Algorithmic Dividend &amp; Rule 144
        </button>

        <button
          type="button"
          data-testid="firmware-attestation-tab"
          onClick={() => setActiveTab("firmware_attestation")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "firmware_attestation"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4" />
          Hardware RoT &amp; Firmware Attestation
        </button>

        <button
          type="button"
          data-testid="k8s-fleet-tab"
          onClick={() => setActiveTab("k8s_fleet")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "k8s_fleet"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4" />
          Multi-Cloud K8s Fleet Ingress
        </button>

        <button
          type="button"
          data-testid="bond-syndicate-tab"
          onClick={() => setActiveTab("bond_syndicate")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "bond_syndicate"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4" />
          Sovereign Enterprise Bond Syndicate
        </button>

        <button
          type="button"
          data-testid="compliance-auditor-tab"
          onClick={() => setActiveTab("compliance_auditor")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "compliance_auditor"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <FileCheck2 className="w-4 h-4" />
          Continuous Compliance Auditor
        </button>

        <button
          type="button"
          data-testid="satellite-uplink-tab"
          onClick={() => setActiveTab("satellite_uplink")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "satellite_uplink"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4" />
          LEO Satellite Uplink Mesh
        </button>

        <button
          type="button"
          data-testid="share-buyback-tab"
          onClick={() => setActiveTab("share_buyback")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "share_buyback"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          Programmatic Share Buyback
        </button>

        <button
          type="button"
          data-testid="quantum-rng-tab"
          onClick={() => setActiveTab("quantum_rng")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_rng"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4" />
          Quantum Hardware RNG Sentinel
        </button>

        <button
          type="button"
          data-testid="datacenter-thermal-tab"
          onClick={() => setActiveTab("datacenter_thermal")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "datacenter_thermal"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4" />
          Subsea Datacenter Thermal Governor
        </button>

        <button
          type="button"
          data-testid="secondary-exchange-tab"
          onClick={() => setActiveTab("secondary_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "secondary_exchange"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ArrowRightLeft className="w-4 h-4" />
          Institutional ATS Dark Pool
        </button>

        <button
          type="button"
          data-testid="zk-govcloud-tab"
          onClick={() => setActiveTab("zk_govcloud")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "zk_govcloud"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldCheck className="w-4 h-4" />
          FedRAMP ZK GovCloud Gateway
        </button>

        <button
          type="button"
          data-testid="space-quantum-tab"
          onClick={() => setActiveTab("space_quantum_link")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "space_quantum_link"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4" />
          Deep-Space Optical Laser Mesh
        </button>

        <button
          type="button"
          data-testid="synthetic-ipo-tab"
          onClick={() => setActiveTab("synthetic_ipo_auction")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "synthetic_ipo_auction"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4" />
          Synthetic IPO Dutch Auction
        </button>

        <button
          type="button"
          data-testid="confidential-ai-tab"
          onClick={() => setActiveTab("confidential_ai")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "confidential_ai"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4" />
          NVIDIA H100 Confidential AI Enclave
        </button>

        <button
          type="button"
          data-testid="orbital-datacenter-tab"
          onClick={() => setActiveTab("orbital_datacenter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "orbital_datacenter"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4" />
          Sun-Synchronous Orbital Datacenter
        </button>

        <button
          type="button"
          data-testid="sovereign-fx-tab"
          onClick={() => setActiveTab("sovereign_fx_carry")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_fx_carry"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          Sovereign Wealth FX Carry Syndicate
        </button>

        <button
          type="button"
          data-testid="neuromorphic-puf-tab"
          onClick={() => setActiveTab("neuromorphic_puf")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "neuromorphic_puf"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4" />
          Quantum Neuromorphic PUF Sentinel
        </button>

        <button
          type="button"
          data-testid="fso-urban-mesh-tab"
          onClick={() => setActiveTab("fso_urban_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fso_urban_mesh"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4" />
          Terabit FSO Urban Backbone Mesh
        </button>

        <button
          type="button"
          data-testid="carbon-credit-tab"
          onClick={() => setActiveTab("carbon_credit_exchange")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "carbon_credit_exchange"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4" />
          Sovereign Carbon Credit &amp; Energy Exchange
        </button>

        <button
          type="button"
          data-testid="drone-defense-tab"
          onClick={() => setActiveTab("drone_defense")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "drone_defense"
              ? "border-red-400 text-red-300 bg-red-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Crosshair className="w-4 h-4" />
          Autonomous Drone Kinetic Countermeasure Grid
        </button>

        <button
          type="button"
          data-testid="geothermal-datacenter-tab"
          onClick={() => setActiveTab("geothermal_datacenter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "geothermal_datacenter"
              ? "border-orange-400 text-orange-300 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4" />
          Supercritical Geothermal Reactor
        </button>

        <button
          type="button"
          data-testid="cat-bond-tab"
          onClick={() => setActiveTab("cat_bond_syndicate")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cat_bond_syndicate"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4" />
          Parametric Cat Bond Syndicate
        </button>

        <button
          type="button"
          data-testid="subsea-sonar-tab"
          onClick={() => setActiveTab("subsea_sonar")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "subsea_sonar"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4" />
          Subsea Sonar &amp; Quantum Mag Grid
        </button>

        <button
          type="button"
          data-testid="mhd-cryo-tab"
          onClick={() => setActiveTab("mhd_cryo")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mhd_cryo"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Anchor className="w-4 h-4" />
          MHD Seawater Cryo-Datacenter
        </button>

        <button
          type="button"
          data-testid="sovereign-cds-tab"
          onClick={() => setActiveTab("sovereign_cds")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_cds"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4" />
          Sovereign CDS Clearinghouse
        </button>

        <button
          type="button"
          data-testid="haps-surveillance-tab"
          onClick={() => setActiveTab("haps_surveillance")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "haps_surveillance"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4" />
          Stratospheric HAPS Dome
        </button>

        <button
          type="button"
          data-testid="fusion-tokamak-tab"
          onClick={() => setActiveTab("fusion_tokamak")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fusion_tokamak"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4" />
          Fusion Tokamak Reactor
        </button>

        <button
          type="button"
          data-testid="cbdc-liquidity-tab"
          onClick={() => setActiveTab("cbdc_liquidity")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cbdc_liquidity"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4" />
          Cross-Border CBDC Bridge
        </button>

        <button
          type="button"
          data-testid="atmospheric-lidar-tab"
          onClick={() => setActiveTab("atmospheric_lidar")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "atmospheric_lidar"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4 text-sky-400" />
          Atmospheric Aerosol LiDAR Mesh
        </button>

        <button
          type="button"
          data-testid="antimatter-trap-tab"
          onClick={() => setActiveTab("antimatter_trap")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "antimatter_trap"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-violet-400" />
          Penning Antimatter Micro-Fusion Turbine
        </button>

        <button
          type="button"
          data-testid="sovereign-wealth-tab"
          onClick={() => setActiveTab("sovereign_wealth")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_wealth"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Sovereign Wealth Algorithmic Rebalancer
        </button>

        <button
          type="button"
          data-testid="space-solar-rectenna-tab"
          onClick={() => setActiveTab("space_solar_rectenna")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "space_solar_rectenna"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Space-Based Solar Rectenna Mesh
        </button>

        <button
          type="button"
          data-testid="quantum-cryptanalytic-tab"
          onClick={() => setActiveTab("quantum_cryptanalytic")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_cryptanalytic"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldCheck className="w-4 h-4 text-emerald-400" />
          Quantum Cryptanalytic Sandbox &amp; PQC
        </button>

        <button
          type="button"
          data-testid="carbon-negative-fuel-tab"
          onClick={() => setActiveTab("carbon_negative_fuel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "carbon_negative_fuel"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-teal-400" />
          DAC Carbon-Negative Synthetic Fuel Exchange
        </button>

        <button
          type="button"
          data-testid="terahertz-stealth-radar-tab"
          onClick={() => setActiveTab("terahertz_stealth_radar")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "terahertz_stealth_radar"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-violet-400" />
          Terahertz Counter-Stealth Radar Aperture
        </button>

        <button
          type="button"
          data-testid="stellarator-hypergrid-tab"
          onClick={() => setActiveTab("stellarator_hypergrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "stellarator_hypergrid"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-amber-400" />
          Superconducting Stellarator HyperGrid Reactor
        </button>

        <button
          type="button"
          data-testid="programmable-carbon-repo-tab"
          onClick={() => setActiveTab("programmable_carbon_repo")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "programmable_carbon_repo"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-emerald-400" />
          Programmable Carbon Removal Repo Facility
        </button>

        <button
          type="button"
          data-testid="space-quantum-memory-tab"
          onClick={() => setActiveTab("space_quantum_memory")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "space_quantum_memory"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Orbital Quantum Memory Optical Buffer
        </button>

        <button
          type="button"
          data-testid="geothermal-supercritical-tab"
          onClick={() => setActiveTab("geothermal_supercritical")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "geothermal_supercritical"
              ? "border-orange-400 text-orange-300 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-orange-400" />
          Supercritical Geothermal Magma Tap
        </button>

        <button
          type="button"
          data-testid="sovereign-gold-tokenization-tab"
          onClick={() => setActiveTab("sovereign_gold_tokenization")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_gold_tokenization"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-yellow-400" />
          Sovereign Allocated Gold Tokenization Rail
        </button>

        <button
          type="button"
          data-testid="dark-fiber-soliton-tab"
          onClick={() => setActiveTab("dark_fiber_soliton")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dark_fiber_soliton"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-sky-400" />
          Dark-Fiber Soliton QKD Encryption Ring
        </button>

        <button
          type="button"
          data-testid="magnetocaloric-cryo-tab"
          onClick={() => setActiveTab("magnetocaloric_cryo")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "magnetocaloric_cryo"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-indigo-400" />
          Magnetocaloric Sub-Kelvin Cryo-Cooling Loop
        </button>

        <button
          type="button"
          data-testid="sovereign-lithium-reserve-tab"
          onClick={() => setActiveTab("sovereign_lithium_reserve")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_lithium_reserve"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-emerald-400" />
          Sovereign Strategic Lithium Reserve Swap
        </button>

        <button
          type="button"
          data-testid="gravitational-gradient-radar-tab"
          onClick={() => setActiveTab("gravitational_gradient_radar")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "gravitational_gradient_radar"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-violet-400" />
          Gravitational Gradient Active Radar Aperture
        </button>

        <button
          type="button"
          data-testid="micro-hydro-pumped-storage-tab"
          onClick={() => setActiveTab("micro_hydro_pumped_storage")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "micro_hydro_pumped_storage"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Activity className="w-4 h-4 text-cyan-400" />
          Micro-Pumped Hydro Energy Storage HyperGrid
        </button>

        <button
          type="button"
          data-testid="sovereign-helium3-depository-tab"
          onClick={() => setActiveTab("sovereign_helium3_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_helium3_depository"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-amber-400" />
          Sovereign Lunar Helium-3 Depository &amp; Clearing
        </button>

        <button
          type="button"
          data-testid="quantum-entangled-clock-tab"
          onClick={() => setActiveTab("quantum_entangled_clock_network")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_entangled_clock_network"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-emerald-400" />
          Quantum-Entangled Optical Lattice Clock Mesh
        </button>

        <button
          type="button"
          data-testid="subsea-co2-mineralization-tab"
          onClick={() => setActiveTab("subsea_co2_mineralization_grid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "subsea_co2_mineralization_grid"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-teal-400" />
          Subsea Basaltic CO2 Mineralization HyperLoop
        </button>

        <button
          type="button"
          data-testid="sovereign-neodymium-depository-tab"
          onClick={() => setActiveTab("sovereign_neodymium_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_neodymium_depository"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-amber-400" />
          Sovereign Neodymium Strategic Magnet Depository
        </button>

        <button
          type="button"
          data-testid="neutrino-flux-tomography-tab"
          onClick={() => setActiveTab("neutrino_flux_deep_earth_tomography")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "neutrino_flux_deep_earth_tomography"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Eye className="w-4 h-4 text-purple-400" />
          Neutrino Flux Deep-Earth Tomography Mesh
        </button>

        <button
          type="button"
          data-testid="space-elevator-tether-tab"
          onClick={() => setActiveTab("orbital_kinetic_space_elevator_tether")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "orbital_kinetic_space_elevator_tether"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-sky-400" />
          Equatorial Carbon Nanotube Orbital Space Elevator
        </button>

        <button
          type="button"
          data-testid="sovereign-cobalt-nickel-depository-tab"
          onClick={() => setActiveTab("sovereign_cobalt_nickel_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_cobalt_nickel_depository"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Anchor className="w-4 h-4 text-blue-400" />
          Deep-Sea Cobalt-Nickel Strategic Depository &amp; Hedging
        </button>

        <button
          type="button"
          data-testid="photonic-topological-qkd-tab"
          onClick={() => setActiveTab("photonic_topological_insulator_qkd")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "photonic_topological_insulator_qkd"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Key className="w-4 h-4 text-emerald-400" />
          Photonic Topological Insulator QKD Mesh
        </button>

        <button
          type="button"
          data-testid="stratospheric-albedo-tab"
          onClick={() => setActiveTab("stratospheric_aerosol_albedo_hypergrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "stratospheric_aerosol_albedo_hypergrid"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Stratospheric Aerosol Injection Albedo Hypergrid
        </button>

        <button
          type="button"
          data-testid="sovereign-platinum-iridium-depository-tab"
          onClick={() => setActiveTab("sovereign_platinum_iridium_depository")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_platinum_iridium_depository"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Award className="w-4 h-4 text-purple-400" />
          Sovereign Platinum-Iridium Catalyst Depository &amp; Hedging
        </button>

        <button
          type="button"
          data-testid="hfgw-cryptographic-perimeter-tab"
          onClick={() => setActiveTab("hfgw_gravitational_wave_cryptographic_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hfgw_gravitational_wave_cryptographic_perimeter"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-indigo-400" />
          High-Frequency Gravitational Wave Cryptographic Perimeter
        </button>

        <button
          type="button"
          data-testid="hypersonic-waverider-tab"
          onClick={() => setActiveTab("hypersonic_waverider_logistics_hypergrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hypersonic_waverider_logistics_hypergrid"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Send className="w-4 h-4 text-rose-400" />
          Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
        </button>

        <button
          type="button"
          data-testid="sovereign-lunar-ice-syndicate-tab"
          onClick={() => setActiveTab("sovereign_lunar_ice_hydration_syndicate")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_lunar_ice_hydration_syndicate"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-cyan-400" />
          Sovereign Lunar Polar Ice Hydration Syndicate &amp; Propellant Depository
        </button>

        <button
          type="button"
          data-testid="antimatter-graser-tab"
          onClick={() => setActiveTab("antimatter_graser_directed_energy_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "antimatter_graser_directed_energy_mesh"
              ? "border-red-400 text-red-300 bg-red-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Crosshair className="w-4 h-4 text-red-400" />
          Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh
        </button>

        <button
          type="button"
          data-testid="laser-thermal-propulsion-tab"
          onClick={() => setActiveTab("laser_thermal_propulsion_highway")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "laser_thermal_propulsion_highway"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Terrestrial-to-Orbital Laser Thermal Propulsion Highway
        </button>

        <button
          type="button"
          data-testid="sovereign-asteroid-clearing-tab"
          onClick={() => setActiveTab("sovereign_asteroid_platinum_nickel_clearing")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_asteroid_platinum_nickel_clearing"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Scale className="w-4 h-4 text-emerald-400" />
          Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse
        </button>

        <button
          type="button"
          data-testid="casimir-vacuum-entropy-tab"
          onClick={() => setActiveTab("casimir_cavity_vacuum_entropy_beacon")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "casimir_cavity_vacuum_entropy_beacon"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Lock className="w-4 h-4 text-violet-400" />
          Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
        </button>

        <button
          type="button"
          data-testid="planetary-magnetosphere-tab"
          onClick={() => setActiveTab("planetary_artificial_magnetosphere_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "planetary_artificial_magnetosphere_mesh"
              ? "border-sky-400 text-sky-300 bg-sky-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-sky-400" />
          Planetary Artificial Magnetosphere Superconducting Induction Mesh
        </button>

        <button
          type="button"
          data-testid="sovereign-fusion-fuel-tab"
          onClick={() => setActiveTab("sovereign_fusion_fuel_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sovereign_fusion_fuel_clearinghouse"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-amber-400" />
          Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Clearinghouse
        </button>

        <button
          type="button"
          data-testid="muon-tomography-tab"
          onClick={() => setActiveTab("relativistic_muon_cryptographic_tomography")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "relativistic_muon_cryptographic_tomography"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Activity className="w-4 h-4 text-emerald-400" />
          Relativistic Muon Collider Cryptographic Tomography Network
        </button>

        <button
          type="button"
          data-testid="oneill-cylinder-tab"
          onClick={() => setActiveTab("oneill_cylinder_biome_life_support")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "oneill_cylinder_biome_life_support"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Layers className="w-4 h-4 text-teal-400" />
          Stellar-Orbital O'Neill Cylinder Closed-Cycle Biome
        </button>

        <button
          type="button"
          data-testid="interplanetary-bond-tab"
          onClick={() => setActiveTab("interplanetary_bond_cds_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interplanetary_bond_cds_clearinghouse"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <TrendingUp className="w-4 h-4 text-amber-400" />
          Sovereign Inter-Planetary Bond Issuance &amp; CDS Clearinghouse
        </button>

        <button
          type="button"
          data-testid="tachyon-telemetry-tab"
          onClick={() => setActiveTab("tachyon_interstellar_telemetry_array")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyon_interstellar_telemetry_array"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Radio className="w-4 h-4 text-violet-400" />
          Tachyon-Horizon Quantum Entangled Interstellar Telemetry
        </button>

        <button
          type="button"
          data-testid="dyson-swarm-tab"
          onClick={() => setActiveTab("dyson_swarm_microwave_beaming_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "dyson_swarm_microwave_beaming_mesh"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-amber-400" />
          Dyson Swarm Solar Collector Ring Microwave Beaming Mesh
        </button>

        <button
          type="button"
          data-testid="interstellar-currency-tab"
          onClick={() => setActiveTab("interstellar_reserve_currency_mint")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_reserve_currency_mint"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Sovereign Inter-Stellar Reserve Currency (ISRC) Mint
        </button>

        <button
          type="button"
          data-testid="warp-metric-perimeter-tab"
          onClick={() => setActiveTab("warp_bubble_metric_perimeter_guard")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "warp_bubble_metric_perimeter_guard"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-cyan-400" />
          Warp-Bubble Spacetime Metric Distortion Perimeter Guard
        </button>

        <button
          type="button"
          data-testid="planetary-core-thermoelectric-tab"
          onClick={() => setActiveTab("planetary_core_thermoelectric_ring")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "planetary_core_thermoelectric_ring"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Flame className="w-4 h-4 text-rose-400" />
          Planetary Core Geothermal Thermoelectric Direct-Conversion Ring
        </button>

        <button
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
        </button>

        <button
          type="button"
          data-testid="shkadov-thruster-tab"
          onClick={() => setActiveTab("shkadov_stellar_thruster_propulsion_grid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "shkadov_stellar_thruster_propulsion_grid"
              ? "border-orange-400 text-orange-300 bg-orange-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <SunMedium className="w-4 h-4 text-orange-400" />
          Stellar Megastructure Shkadov Kinematic Propulsion Mesh
        </button>

        <button
          type="button"
          data-testid="intergalactic-reserve-tab"
          onClick={() => setActiveTab("intergalactic_reserve_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "intergalactic_reserve_clearinghouse"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Sovereign Intergalactic Reserve Basel VI Clearinghouse
        </button>

        <button
          type="button"
          data-testid="wormhole-transit-tab"
          onClick={() => setActiveTab("macro_wormhole_transit_perimeter")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "macro_wormhole_transit_perimeter"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Compass className="w-4 h-4 text-purple-400" />
          Traversable Einstein-Rosen Wormhole Metric Corridor Gate
        </button>

        <button
          type="button"
          data-testid="matrioshka-brain-tab"
          onClick={() => setActiveTab("matrioshka_brain_computation_mesh")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "matrioshka_brain_computation_mesh"
              ? "border-blue-400 text-blue-300 bg-blue-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-blue-400" />
          Matrioshka Brain Nested Circumsolar Computational Swarm
        </button>

        <button
          type="button"
          data-testid="galactic-qkd-tab"
          onClick={() => setActiveTab("galactic_arm_qkd_repeater_constellation")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "galactic_arm_qkd_repeater_constellation"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-teal-400" />
          Milky Way Galactic Arm Photonic QKD Repeater Network
        </button>

        <button
          type="button"
          data-testid="interstellar-entropy-tab"
          onClick={() => setActiveTab("interstellar_carbon_credit_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "interstellar_carbon_credit_dao"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Waves className="w-4 h-4 text-emerald-400" />
          Kardashev Type-II Interstellar Carbon &amp; Entropy Offset DAO
        </button>

        <button
          type="button"
          data-testid="galactic-hypergrid-tab"
          onClick={() => setActiveTab("kardashev_type3_galactic_megagrid")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kardashev_type3_galactic_megagrid"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-amber-400" />
          Galactic Core Supermassive Black Hole Penrose HyperGrid
        </button>

        <button
          type="button"
          data-testid="tachyonic-causal-tab"
          onClick={() => setActiveTab("tachyonic_neutrino_perimeter_shield")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyonic_neutrino_perimeter_shield"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldAlert className="w-4 h-4 text-purple-400" />
          Tachyonic Sterile Neutrino Galactic Causal Perimeter
        </button>

        <button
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
        </button>

        <button
          type="button"
          data-testid="quantum-foam-tab"
          onClick={() => setActiveTab("quantum_foam_wormhole_fabric")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_foam_wormhole_fabric"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-teal-400" />
          Quantum Foam Spacetime Wormhole Fabric
        </button>

        <button
          type="button"
          data-testid="tachyon-shield-tab"
          onClick={() => setActiveTab("tachyon_condensate_anti_entropy_shield")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tachyon_condensate_anti_entropy_shield"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Zap className="w-4 h-4 text-amber-400" />
          Tachyon Condensate Anti-Entropy PT Shield
        </button>

        <button
          type="button"
          data-testid="universal-expansion-tab"
          onClick={() => setActiveTab("universal_expansion_rate_perpetual_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "universal_expansion_rate_perpetual_clearinghouse"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Globe className="w-4 h-4 text-indigo-400" />
          Universal Expansion Clearinghouse &amp; Deceleration DAO
        </button>

        <button
          type="button"
          data-testid="topological-memory-tab"
          onClick={() => setActiveTab("topological_quantum_memory_array")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "topological_quantum_memory_array"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          Topological Quantum Memory Array
        </button>

        <button
          type="button"
          data-testid="vacuum-cloak-tab"
          onClick={() => setActiveTab("vacuum_birefringence_stealth_cloak")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "vacuum_birefringence_stealth_cloak"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-purple-400" />
          Vacuum Birefringence Stealth Cloak
        </button>

        <button
          type="button"
          data-testid="cosmic-neutrino-dex-tab"
          onClick={() => setActiveTab("cosmic_neutrino_background_liquidity_dex")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_neutrino_background_liquidity_dex"
              ? "border-rose-400 text-rose-300 bg-rose-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Cosmic Neutrino Background Arbitrage DEX
        </button>

        <button
          type="button"
          data-testid="holographic-rg-tab"
          onClick={() => setActiveTab("holographic_renormalization_group_flow")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "holographic_renormalization_group_flow"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Holographic RG Flow &amp; Dilaton Stabilizer
        </button>

        <button
          type="button"
          data-testid="quantum-hall-tab"
          onClick={() => setActiveTab("quantum_anomalous_hall_switch")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_anomalous_hall_switch"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Quantum Anomalous Hall Switch
        </button>

        <button
          type="button"
          data-testid="pbh-evaporation-tab"
          onClick={() => setActiveTab("primordial_black_hole_evaporation_clearinghouse")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "primordial_black_hole_evaporation_clearinghouse"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          PBH Hawking Evaporation Clearinghouse
        </button>

        <button
          type="button"
          data-testid="axion-string-tab"
          onClick={() => setActiveTab("axion_string_network_telecom_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "axion_string_network_telecom_backbone"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          Axion String-Wall Telecom Backbone
        </button>

        <button
          type="button"
          data-testid="unparticle-sentinel-tab"
          onClick={() => setActiveTab("unparticle_scale_invariance_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "unparticle_scale_invariance_sentinel"
              ? "border-indigo-400 text-indigo-300 bg-indigo-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-indigo-400" />
          Georgi Unparticle Missing-Energy Sentinel
        </button>

        <button
          type="button"
          data-testid="nuclear-pasta-tab"
          onClick={() => setActiveTab("neutron_star_crust_nuclear_pasta_yield_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "neutron_star_crust_nuclear_pasta_yield_dao"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-yellow-400" />
          Neutron Star Nuclear Pasta Yield DAO
        </button>

        <button
          type="button"
          data-testid="gravitational-wave-tab"
          onClick={() => setActiveTab("gravitational_wave_strain_interferometer")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "gravitational_wave_strain_interferometer"
              ? "border-cyan-400 text-cyan-300 bg-cyan-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Spaceborne Gravitational Wave Interferometer
        </button>

        <button
          type="button"
          data-testid="non-abelian-braid-tab"
          onClick={() => setActiveTab("non_abelian_anyon_braid_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "non_abelian_anyon_braid_sentinel"
              ? "border-violet-400 text-violet-300 bg-violet-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-violet-400" />
          Non-Abelian Anyon Braid Sentinel
        </button>

        <button
          type="button"
          data-testid="baryon-asymmetry-tab"
          onClick={() => setActiveTab("baryon_asymmetry_inflationary_yield_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "baryon_asymmetry_inflationary_yield_dao"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Cosmic Baryon Asymmetry Yield DAO
        </button>

        <button
          type="button"
          data-testid="quantum-hall-skyrmion-tab"
          onClick={() => setActiveTab("quantum_hall_skyrmion_spin_texture_telecom")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_hall_skyrmion_spin_texture_telecom"
              ? "border-emerald-400 text-emerald-300 bg-emerald-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          Quantum Hall Skyrmion Telecom Backbone
        </button>

        <button
          type="button"
          data-testid="chiral-anomaly-wzw-tab"
          onClick={() => setActiveTab("chiral_anomaly_wzw_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "chiral_anomaly_wzw_sentinel"
              ? "border-pink-400 text-pink-300 bg-pink-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-pink-400" />
          Chiral Anomaly WZW Sentinel
        </button>

        <button
          type="button"
          data-testid="cosmic-reionization-tab"
          onClick={() => setActiveTab("cosmic_reionization_21cm_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_reionization_21cm_dao"
              ? "border-amber-400 text-amber-300 bg-amber-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Cosmic Reionization 21cm DAO
        </button>

        <button
          type="button"
          data-testid="quantum-spin-liquid-tab"
          onClick={() => setActiveTab("quantum_spin_liquid_ribbon_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_spin_liquid_ribbon_backbone"
              ? "border-teal-400 text-teal-300 bg-teal-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          Quantum Spin Liquid Ribbon Backbone
        </button>

        <button
          type="button"
          data-testid="noncommutative-geometry-tab"
          onClick={() => setActiveTab("noncommutative_geometry_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "noncommutative_geometry_sentinel"
              ? "border-purple-400 text-purple-300 bg-purple-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-purple-400" />
          Noncommutative Geometry Sentinel
        </button>

        <button
          type="button"
          data-testid="cosmic-inflation-tensor-tab"
          onClick={() => setActiveTab("cosmic_inflation_tensor_mode_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_inflation_tensor_mode_dao"
              ? "border-yellow-400 text-yellow-300 bg-yellow-500/5"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-yellow-400" />
          Cosmic Inflation Tensor Mode DAO
        </button>

        <button
          type="button"
          data-testid="topological-crystalline-insulator-tab"
          onClick={() => setActiveTab("topological_crystalline_insulator_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "topological_crystalline_insulator_backbone"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          TCI SnTe Surface Bus
        </button>

        <button
          type="button"
          data-testid="supergravity-green-schwarz-tab"
          onClick={() => setActiveTab("supergravity_anomaly_green_schwarz_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "supergravity_anomaly_green_schwarz_sentinel"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-rose-400" />
          Supergravity Green-Schwarz
        </button>

        <button
          type="button"
          data-testid="bec-dark-energy-tab"
          onClick={() => setActiveTab("bose_einstein_condensate_dark_energy_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "bose_einstein_condensate_dark_energy_dao"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-cyan-400" />
          BEC Dark Energy DAO
        </button>

        <button
          type="button"
          data-testid="hoti-bismuth-tab"
          onClick={() => setActiveTab("higher_order_topological_insulator_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "higher_order_topological_insulator_backbone"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          HOTI Bismuth Corner Bus
        </button>

        <button
          type="button"
          data-testid="scft-bootstrap-tab"
          onClick={() => setActiveTab("superconformal_field_theory_bootstrap_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "superconformal_field_theory_bootstrap_sentinel"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-indigo-400" />
          SCFT Conformal Bootstrap
        </button>

        <button
          type="button"
          data-testid="cosmic-neutrino-relic-tab"
          onClick={() => setActiveTab("cosmic_neutrino_background_relic_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "cosmic_neutrino_background_relic_dao"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Cosmic Neutrino Relic DAO
        </button>

        <button
          type="button"
          data-testid="majorana-nanowire-tab"
          onClick={() => setActiveTab("majorana_zero_mode_nanowire_shuttle_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "majorana_zero_mode_nanowire_shuttle_backbone"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-teal-400" />
          Majorana Nanowire Shuttle
        </button>

        <button
          type="button"
          data-testid="supersymmetric-localization-tab"
          onClick={() => setActiveTab("supersymmetric_localization_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "supersymmetric_localization_sentinel"
              ? "border-purple-400 text-purple-400 bg-purple-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-purple-400" />
          Pestun SUSY Localization
        </button>

        <button
          type="button"
          data-testid="pbh-cluster-merger-tab"
          onClick={() => setActiveTab("primordial_black_hole_cluster_merger_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "primordial_black_hole_cluster_merger_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          PBH Cluster Merger DAO
        </button>

        <button
          type="button"
          data-testid="fibonacci-braid-tab"
          onClick={() => setActiveTab("anyon_nonabelian_fibonacci_braid_computer")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "anyon_nonabelian_fibonacci_braid_computer"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-amber-400" />
          Fibonacci Anyon Quantum Braid
        </button>

        <button
          type="button"
          data-testid="kerr-cft-tab"
          onClick={() => setActiveTab("conformal_bootstrap_kerr_cft_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "conformal_bootstrap_kerr_cft_sentinel"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-cyan-400" />
          Kerr/CFT Dual Sentinel
        </button>

        <button
          type="button"
          data-testid="hawking-area-tab"
          onClick={() => setActiveTab("hawking_area_theorem_irreversible_entropy_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hawking_area_theorem_irreversible_entropy_dao"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Hawking Area Entropy DAO
        </button>

        <button
          type="button"
          data-testid="ryu-takayanagi-tab"
          onClick={() => setActiveTab("ryu_takayanagi_entanglement_wedge_backbone")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "ryu_takayanagi_entanglement_wedge_backbone"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Ryu-Takayanagi Entanglement Wedge
        </button>

        <button
          type="button"
          data-testid="wald-entropy-tab"
          onClick={() => setActiveTab("wald_noether_charge_entropy_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wald_noether_charge_entropy_sentinel"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-rose-400" />
          Wald Noether Charge Sentinel
        </button>

        <button
          type="button"
          data-testid="cosmic-censorship-tab"
          onClick={() => setActiveTab("penrose_cosmic_censorship_singularity_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "penrose_cosmic_censorship_singularity_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Cosmic Censorship Horizon DAO
        </button>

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

        <button
          type="button"
          data-testid="grover-oracle-tab"
          onClick={() => setActiveTab("grover_search_oracle_indexing_accelerator")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "grover_search_oracle_indexing_accelerator"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Grover Oracle Accelerator
        </button>

        <button
          type="button"
          data-testid="aharonov-bohm-tab"
          onClick={() => setActiveTab("aharonov_bohm_phase_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "aharonov_bohm_phase_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Aharonov-Bohm Sentinel
        </button>

        <button
          type="button"
          data-testid="penrose-process-tab"
          onClick={() => setActiveTab("penrose_process_energy_arbitrage_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "penrose_process_energy_arbitrage_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Penrose Process DAO
        </button>

        <button
          type="button"
          data-testid="berry-holonomic-tab"
          onClick={() => setActiveTab("berry_geometric_phase_holonomic_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "berry_geometric_phase_holonomic_bus"
              ? "border-purple-400 text-purple-400 bg-purple-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-purple-400" />
          Berry Holonomic Bus
        </button>

        <button
          type="button"
          data-testid="wheeler-eraser-tab"
          onClick={() => setActiveTab("wheeler_delayed_choice_eraser_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wheeler_delayed_choice_eraser_sentinel"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-sky-400" />
          Wheeler Eraser Sentinel
        </button>

        <button
          type="button"
          data-testid="hawking-evaporation-tab"
          onClick={() => setActiveTab("hawking_radiation_evaporation_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "hawking_radiation_evaporation_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Hawking Evaporation DAO
        </button>

        <button
          type="button"
          data-testid="bec-superfluid-tab"
          onClick={() => setActiveTab("bec_superfluid_phonon_quantum_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "bec_superfluid_phonon_quantum_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          BEC Superfluid Bus
        </button>

        <button
          type="button"
          data-testid="fqhe-anyonic-tab"
          onClick={() => setActiveTab("fqhe_anyonic_braid_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fqhe_anyonic_braid_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          FQHE Anyonic Sentinel
        </button>

        <button
          type="button"
          data-testid="holo-screening-tab"
          onClick={() => setActiveTab("holo_screening_entropic_gravity_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "holo_screening_entropic_gravity_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Holo-Screening DAO
        </button>

        <button
          type="button"
          data-testid="fibonacci-anyon-tab"
          onClick={() => setActiveTab("fibonacci_anyon_topological_charge_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "fibonacci_anyon_topological_charge_bus"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-violet-400" />
          Fibonacci Anyon Bus
        </button>

        <button
          type="button"
          data-testid="kitaev-parity-tab"
          onClick={() => setActiveTab("kitaev_chain_majorana_parity_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kitaev_chain_majorana_parity_sentinel"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-cyan-400" />
          Kitaev Parity Sentinel
        </button>

        <button
          type="button"
          data-testid="rt-extremal-tab"
          onClick={() => setActiveTab("ryu_takayanagi_extremal_surface_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "ryu_takayanagi_extremal_surface_dao"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-rose-400" />
          Ryu-Takayanagi DAO
        </button>

        <button
          type="button"
          data-testid="topological-defect-tab"
          onClick={() => setActiveTab("topological_defect_flux_qubit_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "topological_defect_flux_qubit_bus"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Topological Defect Bus
        </button>

        <button
          type="button"
          data-testid="chiral-abj-tab"
          onClick={() => setActiveTab("quantum_hall_chiral_anomaly_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "quantum_hall_chiral_anomaly_sentinel"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-amber-400" />
          Chiral ABJ Sentinel
        </button>

        <button
          type="button"
          data-testid="swampland-cobordism-tab"
          onClick={() => setActiveTab("swampland_cobordism_gravity_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "swampland_cobordism_gravity_dao"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-emerald-400" />
          Swampland Cobordism DAO
        </button>

        <button
          type="button"
          data-testid="spinor-bec-tab"
          onClick={() => setActiveTab("spinor_bose_condensate_magnon_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "spinor_bose_condensate_magnon_bus"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-indigo-400" />
          Spinor BEC Bus
        </button>

        <button
          type="button"
          data-testid="witten-dyon-tab"
          onClick={() => setActiveTab("axion_string_witten_effect_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "axion_string_witten_effect_sentinel"
              ? "border-teal-400 text-teal-400 bg-teal-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-teal-400" />
          Witten Dyon Sentinel
        </button>

        <button
          type="button"
          data-testid="modave-attractor-tab"
          onClick={() => setActiveTab("modave_black_hole_attractor_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "modave_black_hole_attractor_dao"
              ? "border-fuchsia-400 text-fuchsia-400 bg-fuchsia-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-fuchsia-400" />
          Modave Attractor DAO
        </button>

        <button
          type="button"
          data-testid="lsm-spinon-tab"
          onClick={() => setActiveTab("lieb_schultz_mattis_spinon_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "lieb_schultz_mattis_spinon_bus"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-emerald-400" />
          LSM Spinon Bus
        </button>

        <button
          type="button"
          data-testid="jackiw-rebbi-tab"
          onClick={() => setActiveTab("jackiw_rebbi_soliton_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "jackiw_rebbi_soliton_sentinel"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-cyan-400" />
          Jackiw-Rebbi Sentinel
        </button>

        <button
          type="button"
          data-testid="sen-entropy-tab"
          onClick={() => setActiveTab("sen_entropy_microstate_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "sen_entropy_microstate_dao"
              ? "border-amber-400 text-amber-400 bg-amber-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-amber-400" />
          Sen Entropy DAO
        </button>

        <button
          type="button"
          data-testid="laughlin-anyonic-bus-tab"
          onClick={() => setActiveTab("laughlin_quasiparticle_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "laughlin_quasiparticle_bus"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Laughlin Quasiparticle Bus
        </button>

        <button
          type="button"
          data-testid="goldstone-wilczek-tab"
          onClick={() => setActiveTab("goldstone_wilczek_baryon_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "goldstone_wilczek_baryon_sentinel"
              ? "border-rose-400 text-rose-400 bg-rose-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-rose-400" />
          Goldstone-Wilczek Sentinel
        </button>

        <button
          type="button"
          data-testid="mock-modular-dao-tab"
          onClick={() => setActiveTab("mock_modular_black_hole_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "mock_modular_black_hole_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Mock Modular DAO
        </button>

        <button
          type="button"
          data-testid="moore-read-tab"
          onClick={() => setActiveTab("moore_read_pfaffian_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "moore_read_pfaffian_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Moore-Read Pfaffian Bus
        </button>

        <button
          type="button"
          data-testid="tknn-chern-tab"
          onClick={() => setActiveTab("tknn_chern_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "tknn_chern_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          TKNN Chern Sentinel
        </button>

        <button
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
        </button>

        <button
          type="button"
          data-testid="haag-kastler-tab"
          onClick={() => setActiveTab("haag_kastler_net_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "haag_kastler_net_bus"
              ? "border-sky-400 text-sky-400 bg-sky-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-sky-400" />
          Haag-Kastler Net Bus
        </button>

        <button
          type="button"
          data-testid="seiberg-witten-tab"
          onClick={() => setActiveTab("seiberg_witten_monopole_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "seiberg_witten_monopole_sentinel"
              ? "border-red-400 text-red-400 bg-red-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-red-400" />
          Seiberg-Witten Sentinel
        </button>

        <button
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
        </button>

        <button
          type="button"
          data-testid="voevodsky-slice-tab"
          onClick={() => setActiveTab("motives_voevodsky_slice_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "motives_voevodsky_slice_bus"
              ? "border-indigo-400 text-indigo-400 bg-indigo-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Network className="w-4 h-4 text-indigo-400" />
          Voevodsky Slice Bus
        </button>

        <button
          type="button"
          data-testid="connes-spectral-tab"
          onClick={() => setActiveTab("connes_ncg_spectral_triple_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "connes_ncg_spectral_triple_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Connes Spectral Sentinel
        </button>

        <button
          type="button"
          data-testid="geometric-langlands-tab"
          onClick={() => setActiveTab("langlands_geometric_automorphic_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "langlands_geometric_automorphic_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Geometric Langlands DAO
        </button>

















        <button
          type="button"
          data-testid="derived-morita-tab"
          onClick={() => setActiveTab("derived_morita_symplectic_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "derived_morita_symplectic_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Derived Morita Bus
        </button>

        <button
          type="button"
          data-testid="aps-boundary-tab"
          onClick={() => setActiveTab("aps_eta_boundary_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "aps_eta_boundary_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          APS Boundary Sentinel
        </button>

        <button
          type="button"
          data-testid="drinfeld-center-tab"
          onClick={() => setActiveTab("drinfeld_center_category_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "drinfeld_center_category_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          Drinfeld Center DAO
        </button>
        <button
          type="button"
          data-testid="lurie-topos-tab"
          onClick={() => setActiveTab("lurie_topos_spectral_bus")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "lurie_topos_spectral_bus"
              ? "border-cyan-400 text-cyan-400 bg-cyan-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Cpu className="w-4 h-4 text-cyan-400" />
          Lurie Topos Bus
        </button>

        <button
          type="button"
          data-testid="kontsevich-formality-tab"
          onClick={() => setActiveTab("kontsevich_formality_sentinel")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "kontsevich_formality_sentinel"
              ? "border-emerald-400 text-emerald-400 bg-emerald-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <Shield className="w-4 h-4 text-emerald-400" />
          Kontsevich Formality Sentinel
        </button>

        <button
          type="button"
          data-testid="wrt-tqft-tab"
          onClick={() => setActiveTab("wrt_tqft_quantum_dao")}
          className={`flex items-center gap-2 px-5 py-3 text-sm font-semibold border-b-2 transition-all whitespace-nowrap ${
            activeTab === "wrt_tqft_quantum_dao"
              ? "border-violet-400 text-violet-400 bg-violet-500/10 shadow-lg"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <DollarSign className="w-4 h-4 text-violet-400" />
          WRT TQFT DAO
        </button>
      </div>
      <PanelGroup1 s={s} />
      <PanelGroup2 s={s} />
      <PanelGroup3 s={s} />
      <PanelGroup4 s={s} />
      <PanelGroup5 s={s} />
      <PanelGroup6 s={s} />
    </div>
  );
}
