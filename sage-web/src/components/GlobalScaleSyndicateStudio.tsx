"use client";

import React, { useState, useEffect } from "react";
import {
  Globe,
  Radio,
  Server,
  DollarSign,
  Shield,
  ShieldCheck,
  ShieldAlert,
  AlertTriangle,
  CheckCircle2,
  RefreshCw,
  Cpu,
  Layers,
  ArrowRightLeft,
  FileCheck2,
  Users,
  Building,
  Check,
  Activity,
  Terminal,
  Crosshair,
  Target,
  Skull,
  Eye,
  Network,
  Share2,
  Flame,
  Lock,
  Unlock,
  Send,
  Download,
  Bell,
  FileText,
  Zap,
  Award,
  GitFork,
  TrendingUp,
  Key,
  Waves,
  Anchor,
  Scale,
  Compass,
  SunMedium,
} from "lucide-react";

interface DarkWebLeak {
  leak_id: string;
  domain: string;
  company_name: string;
  threat_actor: string;
  underground_source: string;
  leak_title: string;
  severity: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW";
  exposed_elements: string[];
  preemptive_ebpf_policy_id: string | null;
  status: string;
  discovered_at: number;
  merkle_record_hash?: string;
  shielded_at?: number;
}

interface PanopticonSummary {
  total_monitored_domains: number;
  total_darkweb_threats_intercepted: number;
  preemptively_shielded_threats: number;
  critical_severity_threats: number;
  predictive_containment_ratio: number;
  feed_status: string;
  last_synced_at: number;
}

interface SinkholeIntercept {
  adversary_ip: string;
  asn: string;
  country: string;
  city: string;
  user_agent: string;
  threat_actor: string;
  attribution_confidence_pct: number;
  attack_type: string;
  intercepted_at: number;
  ebpf_action: string;
}

interface SinkholeCampaign {
  campaign_id: string;
  domain: string;
  company_name: string;
  targeted_actor: string;
  bait_type: string;
  canary_token_id: string;
  underground_channel: string;
  sinkhole_listener_url: string;
  status: string;
  intercept_count: number;
  last_intercept: SinkholeIntercept | null;
  created_at: number;
}

interface SinkholeSummary {
  total_active_campaigns: number;
  total_adversary_probes_intercepted: number;
  de_masked_apt_actors: number;
  active_canary_bait_tokens: number;
  ebpf_xdp_ip_drops_enforced: number;
  sinkhole_gateway_status: string;
  last_synced_at: number;
}

interface DeMaskedActor {
  actor_id: string;
  aliases: string[];
  origin: string;
  targeted_vertical: string;
  associated_domain: string;
  attack_vector: string;
  c2_infrastructure: string[];
  mitigation_policy: string;
  de_masked_status: string;
}

interface GraphNode {
  id: string;
  label: string;
  type: string;
  severity: string;
  category: string;
  country: string;
  status: string;
}

interface GraphEdge {
  id: string;
  source: string;
  target: string;
  relation: string;
  status: string;
  latency_ns: number;
  sever_reason?: string;
  merkle_record_hash?: string;
}

interface GraphTopology {
  total_nodes: number;
  total_edges: number;
  active_links: number;
  severed_links: number;
  nodes: GraphNode[];
  edges: GraphEdge[];
  last_synced_at: number;
}

interface GraphMetrics {
  total_entities: number;
  total_relationships: number;
  severed_c2_vectors: number;
  graph_density: number;
  threat_clustering_coefficient: number;
  mean_attack_path_depth: number;
  ebpf_shield_coverage_pct: number;
  maltego_transform_status: string;
}

interface AnycastPop {
  pop_id: string;
  name: string;
  primary_account: string;
  region: string;
  bgp_status: string;
  bgp_asn: number;
  current_latency_ms: number;
  sla_ceiling_ms: number;
  is_active_primary: boolean;
  failover_target: string | null;
  last_heartbeat_at: number;
  failover_time_ms?: number;
  failover_reason?: string;
  merkle_record_hash?: string;
}

interface BgpStatusResponse {
  total_edge_pops: number;
  healthy_active_primaries: number;
  overall_mean_latency_ms: number;
  sla_threshold_ms: number;
  sla_enforcement_status: string;
  failover_convergence_sla_ms: number;
  pops: AnycastPop[];
}

interface SyndicateAllocation {
  syndicate_id: string;
  name: string;
  role: string;
  committed_usd: number;
  allocation_pct: number;
  status: string;
}

interface TermSheetModel {
  term_sheet_id: string;
  round_name: string;
  company_name: string;
  investment_amount_usd: number;
  pre_money_valuation_usd: number;
  post_money_valuation_usd: number;
  price_per_share_usd: number;
  investor_ownership_pct: number;
  liquidation_preference: string;
  board_composition: {
    total_seats: number;
    breakdown: string[];
  };
  option_pool_pct: number;
  protective_provisions: string[];
  syndicate_allocations: SyndicateAllocation[];
  closing_status: string;
  executed_at?: number;
  execution_certificate?: string;
  signatories?: {
    company: string;
    lead_investor: string;
  };
  merkle_record_hash?: string;
}

interface TermSheetResponse {
  term_sheet: TermSheetModel;
  total_committed_usd: number;
  target_raise_usd: number;
  subscription_rate_pct: number;
  is_fully_subscribed: boolean;
}

interface DisasterDrillStatus {
  drill_active: boolean;
  active_drill: {
    drill_id: string;
    scenario: string;
    status: string;
    affected_pops: string[];
    hot_standby_target: string;
    traffic_load_gbps: number;
    packet_rate_pps: number;
    convergence_time_ms: number;
    sla_ceiling_ms: number;
    sla_met: boolean;
    packet_loss_pct: number;
    merkle_record_hash: string;
  } | null;
  sla_boundary: {
    max_acceptable_convergence_ms: number;
    target_packet_loss_pct: number;
    guaranteed_availability_sla: string;
    hot_standby_node: string;
  };
  system_status: string;
}

interface SettlementInvestor {
  investor_id: string;
  name: string;
  role: string;
  wire_amount_usd: number;
  shares_allocated: number;
  price_per_share: number;
  ownership_pct: number;
  fedwire_confirmation: string;
  custody_bank: string;
  wire_status: string;
  tokenized_certificate_id: string;
  board_representative: string;
}

interface SettlementStatus {
  settlement_id: string;
  round_name: string;
  target_raise_usd: number;
  total_committed_usd: number;
  total_cleared_usd: number;
  total_shares_issued: number;
  price_per_share_usd: number;
  pre_money_valuation_usd: number;
  post_money_valuation_usd: number;
  is_fully_wired: boolean;
  is_ledger_locked: boolean;
  locked_at: number | null;
  merkle_root_seal: string | null;
  signatory_cfo: string;
  investor_allocations: SettlementInvestor[];
  receipt_path: string | null;
}

interface StixBundle {
  type: string;
  id: string;
  spec_version: string;
  total_objects: number;
  generated_at: string;
  objects: Array<{
    type: string;
    id: string;
    name?: string;
    confidence?: number;
    relationship_type?: string;
  }>;
}

interface StixBroadcastResult {
  broadcast_id: string;
  bundle_id: string;
  bundle_sha256: string;
  total_objects_broadcast: number;
  destinations_contacted: number;
  deliveries: Array<{
    destination: string;
    protocol: string;
    http_status: number;
    status: string;
  }>;
  merkle_record_hash: string;
  status: string;
}

interface RedTeamScenario {
  scenario_id: string;
  title: string;
  target_pop: string;
  adversary: string;
  mitre_techniques: string[];
  severity: string;
  attack_vector: string;
  target_service: string;
  expected_defense: string;
  containment_sla_ms: number;
  default_containment_ms: number;
  status: string;
}

interface RedTeamMetrics {
  total_scenarios_configured: number;
  completed_drill_runs: number;
  overall_resilience_score_pct: number;
  mean_containment_latency_ms: number;
  containment_sla_ms: number;
  sla_compliance_rate_pct: number;
  active_ebpf_clamps_enforced: number;
  threat_actors_modeled: string[];
  system_posture: string;
}

interface RedTeamDrillResult {
  run_id: string;
  scenario_id: string;
  scenario_title: string;
  target_pop: string;
  adversary: string;
  attack_vector: string;
  containment_latency_ms: number;
  containment_sla_ms: number;
  sla_met: boolean;
  defense_action: string;
  status: string;
  merkle_record_hash: string;
  executed_at: number;
}

interface SocIncident {
  incident_id: string;
  title: string;
  severity: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW";
  status: string;
  target_asset: string;
  threat_actor: string;
  mitre_techniques: string[];
  containment_latency_ms: number;
  ebpf_rule_applied: string;
  slack_broadcast: {
    channel: string;
    ts: string;
    delivered: boolean;
    broadcast_summary: string;
  };
  pagerduty_escalation: {
    incident_key: string;
    status: string;
    urgency: string;
    assignee: string;
  };
  nist_ir_category: string;
  compliance_tags: string[];
  created_at: number;
  resolved_at: number | null;
  merkle_record_hash: string;
}

interface SocMetrics {
  total_incidents_recorded: number;
  sev1_critical_count: number;
  mean_containment_latency_ms: number;
  containment_sla_ceiling_ms: number;
  sla_compliance_pct: number;
  slack_dispatch_rate_pct: number;
  pagerduty_ack_rate_pct: number;
  active_soc_tier: string;
  last_escalated_at: number;
}

interface SocIrReport {
  incident_id: string;
  report_title: string;
  generated_at: number;
  compliance_standard: string;
  incident_details: Record<string, unknown>;
  markdown_report: string;
  merkle_signature: string;
}

interface TrafficProfile {
  profile_id: string;
  name: string;
  description: string;
  target_rps: number;
  protocol: string;
  target_pop: string;
  simulated_actor: string;
  recommended_duration_sec: number;
}

interface TrafficPopTelemetry {
  pop_id: string;
  name: string;
  region: string;
  current_rps: number;
  dropped_packets_pct: number;
  latency_ms: number;
  bgp_route_flaps: number;
  ebpf_xdp_state: string;
  health_status: string;
}

interface TrafficTelemetry {
  is_test_running: boolean;
  active_test: {
    run_id: string;
    profile_id: string;
    profile_name: string;
    target_pop: string;
    target_rps: number;
    duration_sec: number;
    started_at: number;
    protocol: string;
  } | null;
  aggregate_cluster_rps: number;
  overall_mean_latency_ms: number;
  sla_ceiling_ms: number;
  sla_status: string;
  global_bgp_route_flaps: number;
  pops: TrafficPopTelemetry[];
  last_synced_at: number;
}

interface TrafficRunResult {
  run_id: string;
  profile_id: string;
  profile_name: string;
  target_pop: string;
  duration_sec: number;
  peak_rps_achieved: number;
  total_packets_sent: number;
  packets_scrubbed_by_ebpf: number;
  mean_edge_latency_ms: number;
  sla_preserved: boolean;
  bgp_flaps_observed: number;
  status: string;
  merkle_record_hash: string;
  completed_at: number;
}

interface LpDataRoomSummary {
  room_id: string;
  room_name: string;
  access_tier: string;
  round_name: string;
  target_raise_usd: number;
  total_cleared_usd: number;
  pre_money_valuation_usd: number;
  post_money_valuation_usd: number;
  total_shares_issued: number;
  cap_table_locked: boolean;
  lead_investor: string;
  syndicate_members: Array<{
    name: string;
    allocation_usd: number;
    status: string;
  }>;
  audit_posture: string;
  last_verified_at: number;
}

interface LpAuditCertificate {
  cert_id: string;
  title: string;
  domain: string;
  issuer: string;
  standard: string;
  audit_hash: string;
  status: string;
}

interface LpAuditDossier {
  dossier_id: string;
  title: string;
  generated_at: number;
  merkle_root_seal: string;
  corporate_entity: string;
  round_summary: LpDataRoomSummary;
  audit_certificates: LpAuditCertificate[];
  compliance_guarantees: {
    disaster_recovery_rto: string;
    edge_containment_sla: string;
    fund_settlement_status: string;
    soc2_type2_readiness: string;
    cap_table_immutability: string;
  };
  custody_signatories: {
    chief_executive_officer: string;
    chief_information_security_officer: string;
    lead_investor_signatory: string;
  };
}

interface BgpTransit {
  transit_id: string;
  asn: number;
  provider_name: string;
  target_pop: string;
  primary_ixp: string;
  current_jitter_ms: number;
  packet_loss_pct: number;
  route_flaps_last_hour: number;
  health_status: string;
  diverted: boolean;
  active_path: string;
  divert_latency_ms?: number;
}

interface BgpDiverterStatus {
  total_monitored_transit_asns: number;
  active_diverts_count: number;
  mean_transit_jitter_ms: number;
  convergence_sla_ceiling_ms: number;
  divert_sla_met: boolean;
  diverted_traffic_pct: number;
  automated_policy: string;
  last_synced_at: number;
  transits: BgpTransit[];
}

interface QuarterlyKpis {
  arr_usd: number;
  yoy_growth_pct: number;
  net_dollar_retention_pct: number;
  gross_margin_pct: number;
  enterprise_customers_count: number;
  cash_balance_usd: number;
  runway_months: number;
  burn_rate_monthly_usd: number;
  sla_uptime_pct: number;
  series_a_capital_cleared_usd?: number;
  pre_money_valuation_usd?: number;
  post_money_valuation_usd?: number;
  lead_investor?: string;
  compliance_certs?: string[];
  last_audited_at?: number;
}

interface QuarterlyReportLetter {
  report_id: string;
  quarter: string;
  fiscal_year: number;
  generated_at: number;
  financial_summary: QuarterlyKpis;
  markdown_letter: string;
  signatories: {
    ceo: string;
    cfo: string;
    lead_investor_gp: string;
  };
  merkle_record_seal: string;
  status: string;
}

interface EnclaveNode {
  node_id: string;
  pop_id: string;
  enclave_type: string;
  hardware_platform: string;
  quote_type: string;
  pcr0_measurement: string;
  protected_secrets: string[];
  attestation_status: string;
  memory_isolation_mb: number;
  last_attested_at: number;
}

interface EnclaveMetrics {
  total_enclave_nodes: number;
  hardware_verified_nodes: number;
  attestation_pass_rate_pct: number;
  total_isolated_memory_mb: number;
  active_enclave_architectures: string[];
  key_leakage_events: number;
  zero_trust_enforcement: string;
  last_synced_at: number;
}

interface EnclaveReceipt {
  attestation_token_id: string;
  node_id: string;
  pop_id: string;
  enclave_type: string;
  hardware_platform: string;
  quote_signature: string;
  pcr0_verified: string;
  verification_latency_ms: number;
  status: string;
  secrets_locked: string[];
  attested_at: number;
}

interface Soc2AuditorSummary {
  room_id: string;
  room_name: string;
  auditor_session_token: string;
  audit_period: string;
  governing_standard: string;
  overall_compliance_score_pct: number;
  total_controls_monitored: number;
  total_immutable_evidence_samples: number;
  observation_posture: string;
  auditor_access_tier: string;
  last_audited_at: number;
}

interface Soc2Control {
  control_id: string;
  category: string;
  description: string;
  automated_system: string;
  evidence_status: string;
  sample_count: number;
  latest_sample_hash: string;
  compliance_score_pct: number;
}

interface Soc2EvidenceItem {
  stream_id: string;
  control_id: string;
  timestamp: number;
  event: string;
  merkle_hash: string;
  verification_status: string;
}

interface Soc2AttestationCertificate {
  attestation_id: string;
  title: string;
  period: string;
  issued_at: number;
  auditor: {
    name: string;
    firm: string;
    credential: string;
    opinion: string;
  };
  trust_services_criteria_evaluated: string[];
  controls_satisfaction_rate: string;
  merkle_root_seal: string;
  auditor_notes: string;
  certificate_status: string;
}

interface PqcPopNode {
  pop_id: string;
  pop_name: string;
  kem_algorithm: string;
  dsa_algorithm: string;
  hybrid_cipher_suite: string;
  key_rotation_interval_sec: number;
  last_rotation_at: number;
  active_pqc_sessions: number;
  hndl_mitigation_score_pct: number;
  ntt_acceleration: string;
  ntt_transform_us: number;
  public_key_fingerprint: string;
  status: string;
}

interface PqcMetrics {
  total_active_pqc_sessions: number;
  quantum_safe_traffic_pct: number;
  hndl_risk_mitigation_pct: number;
  total_pqc_pops: number;
  fips_standards_verified: string[];
  average_ntt_transform_latency_us: number;
  total_rotations_completed: number;
  global_status: string;
  last_synced_at: number;
}

interface PqcRotationReceipt {
  rotation_id: string;
  pop_id: string;
  pop_name: string;
  kem_algorithm: string;
  dsa_algorithm: string;
  hybrid_cipher_suite: string;
  new_public_key_fingerprint: string;
  encapsulation_token: string;
  ntt_transform_latency_us: number;
  rotation_status: string;
  hndl_resistance_status: string;
  timestamp: number;
}

interface RpkiAnnouncement {
  announcement_id: string;
  prefix: string;
  origin_asn: string;
  as_name: string;
  max_length: number;
  trust_anchor: string;
  validation_state: string;
  detected_as_path: string;
  status: string;
  bgp_community: string;
  last_validated_at: number;
}

interface RpkiMetrics {
  total_prefixes_monitored: number;
  valid_roa_announcements: number;
  invalid_hijack_attempts: number;
  active_blackhole_filters: number;
  rpki_cache_sync_status: string;
  rtr_cache_servers: string[];
  bgp_spoof_drop_rate_pct: number;
  rpk_validator_engine: string;
  last_rtr_sync_timestamp: number;
}

interface RpkiBlackholeReceipt {
  mitigation_id: string;
  announcement_id: string;
  prefix: string;
  rogue_origin_asn: string;
  as_name: string;
  ebpf_action: string;
  bgp_community_injected: string;
  as_path_poisoned: string;
  mitigation_latency_ms: number;
  timestamp: number;
  status: string;
}

interface EdgeWafRule {
  rule_id: string;
  name: string;
  category: string;
  mode: string;
  target: string;
  latency_us: number;
  blocks_24h: number;
  status: string;
}

interface EdgeWafMetrics {
  total_blocked_attacks_24h: number;
  average_inspection_latency_us: number;
  ast_grammar_accuracy_pct: number;
  zero_day_coverage_score: number;
  ebpf_xdp_offload_status: string;
  active_rules_count: number;
  last_synced_at: number;
}

interface EdgeWafFuzzReceipt {
  fuzz_id: string;
  payload_type: string;
  tested_payload: string;
  ast_signature_hash: string;
  matched_rule_id: string;
  matched_rule_name: string;
  inspection_latency_us: number;
  decision: string;
  threat_confidence_pct: number;
  ast_nodes_parsed: number;
  ebpf_action: string;
  timestamp: number;
}

interface SovereignHsmNode {
  hsm_id: string;
  provider: string;
  region: string;
  shard_index: number;
  fips_compliance: string;
  tamper_resistance: string;
  status: string;
  last_heartbeat: number;
}

interface SovereignHsmMetrics {
  total_hsm_nodes: number;
  active_shards_online: number;
  quorum_threshold_required: string;
  quorum_status: string;
  zeroization_latency_sla_ms: number;
  tamper_detection_posture: string;
  last_quorum_sync_at: number;
}

interface SovereignHsmWipeReceipt {
  wipe_id: string;
  operator: string;
  shredded_shards_count: number;
  zeroization_hash: string;
  action: string;
  execution_duration_ms: number;
  tamper_reactive_status: string;
  timestamp: number;
}

interface EsopGrant {
  grant_id: string;
  employee_name: string;
  role: string;
  granted_shares: number;
  vested_shares: number;
  exercise_price_usd: number;
  tender_eligible_shares: number;
  tender_status: string;
  gross_payout_usd: number;
}

interface EsopMetrics {
  post_money_valuation_usd: number;
  series_a_preferred_price_usd: number;
  common_stock_409a_fmv_usd: number;
  dlom_discount_pct: number;
  total_esop_pool_shares: number;
  allocated_shares: number;
  total_vested_shares: number;
  unallocated_shares: number;
  total_tender_pool_capital_usd: number;
  cleared_tender_volume_usd: number;
  board_consent_standard: string;
  board_ratification_status: string;
  last_synced_at: number;
}

interface EsopExerciseReceipt {
  exercise_id: string;
  grant_id: string;
  employee_name: string;
  role: string;
  shares_tendered: number;
  preferred_share_price_usd: number;
  strike_cost_deducted_usd: number;
  net_liquidity_disbursed_usd: number;
  settlement_rail: string;
  dgcl_board_seal: string;
  status: string;
  timestamp: number;
}

interface EbpfWorkload {
  pod_id: string;
  namespace: string;
  service_account: string;
  spiffe_id: string;
  cgroup_v2_id: string;
  wireguard_peer: string;
  policy_state: string;
  packets_scanned: number;
  drops_24h: number;
  status: string;
}

interface EbpfMeshMetrics {
  total_workload_pods: number;
  active_ebpf_cgroup_programs: number;
  spiffe_attestation_rate_pct: number;
  wireguard_mtls_links: number;
  packet_inspection_overhead_ns: number;
  lateral_movement_attempts_blocked_24h: number;
  mesh_status: string;
  last_synced_at: number;
}

interface EbpfIsolationReceipt {
  isolation_id: string;
  pod_id: string;
  namespace: string;
  cgroup_v2_id: string;
  action: string;
  ebpf_filter: string;
  reason: string;
  merkle_seal: string;
  containment_latency_us: number;
  timestamp: number;
  status: string;
}

interface DbQuorumNode {
  node_id: string;
  provider: string;
  region: string;
  shard_id: string;
  raft_role: string;
  replication_lag_ms: number;
  storage_engine: string;
  status: string;
}

interface DbQuorumMetrics {
  total_db_nodes: number;
  raft_term: number;
  current_leader_id: string;
  raft_quorum_status: string;
  rpo_seconds: number;
  rto_failover_sla_ms: number;
  committed_wal_index: number;
  immutable_worm_sync_status: string;
  last_synced_at: number;
}

interface DbEvacuationReceipt {
  evacuation_id: string;
  evacuated_region: string;
  demoted_node: string;
  promoted_leader: string;
  promoted_provider: string;
  new_raft_term: number;
  wal_commit_index: number;
  failover_duration_ms: number;
  rto_sla_ceiling_ms: number;
  worm_merkle_seal: string;
  reason: string;
  timestamp: number;
  status: string;
}

interface SeriesBOverview {
  current_arr_usd: number;
  net_revenue_retention_pct: number;
  gross_margin_pct: number;
  rule_of_40_score: number;
  cac_payback_months: number;
  series_b_target_raise_usd: number;
  series_b_pre_money_valuation_usd: number;
  series_b_post_money_valuation_usd: number;
  lead_investor_terms: string;
  runway_months: number;
  last_updated: number;
}

interface SeriesBTreasuryAccount {
  account_id: string;
  currency: string;
  balance: number;
  balance_usd: number;
  custody_bank: string;
  instrument: string;
  yield_apy_pct: number;
}

interface SeriesBTreasury {
  total_reserves_usd_equivalent: number;
  fx_hedging_posture: string;
  accounts: SeriesBTreasuryAccount[];
}

interface SeriesBS1Receipt {
  prospectus_id: string;
  filing_entity: string;
  sec_form: string;
  regulatory_framework: string;
  arr_audited_usd: number;
  shares_registered_offering: string;
  edgar_submission_seal: string;
  sections_compiled: number;
  sections: Array<{
    item_code: string;
    title: string;
    summary: string;
  }>;
  timestamp: number;
  status: string;
}

interface DspmMetrics {
  total_prompts_scanned: number;
  pii_secrets_intercepted: number;
  in_memory_redaction_latency_us: number;
  leak_prevention_rate: string;
  active_quarantine_zones: number;
  compliance_alignment: Record<string, string>;
}

interface DspmFinding {
  id: string;
  timestamp: string;
  source_channel: string;
  severity: string;
  detection_type: string;
  masked_sample: string;
  origin_workload: string;
  status: string;
  policy_rule: string;
  action_taken: string;
}

interface DspmSanitizeReceipt {
  receipt_id: string;
  timestamp: string;
  source_channel: string;
  target_finding_id: string;
  memory_purge_enforced: boolean;
  redacted_token_hash: string;
  quarantine_status: string;
  audit_compliance_seal: string;
}

interface FinopsTelemetry {
  hourly_burn_usd: number;
  daily_burn_usd: number;
  cost_per_scan_usd: number;
  target_cost_per_scan_usd: number;
  gross_margin_pct: number;
  gross_margin_floor_pct: number;
  margin_buffer_bps: number;
  h100_gpu_utilization_pct: number;
  cloud_run_cold_start_ms: number;
  budget_status: string;
  currency: string;
}

interface FinopsWorkload {
  id: string;
  name: string;
  provider: string;
  resource_type: string;
  cost_per_hour_usd: number;
  utilization_pct: number;
  cost_per_scan_usd: number;
  efficiency_tier: string;
  auto_scale_mode: string;
}

interface FinopsOptimizationReceipt {
  receipt_id: string;
  timestamp: string;
  workload_id: string;
  workload_name: string;
  action_executed: string;
  throttle_budget_pct: number;
  cost_reduction_achieved_usd: number;
  projected_annual_savings_usd: number;
  gross_margin_impact_bps: number;
  governor_status: string;
  finops_verification_seal: string;
}

interface MnaOverview {
  target_valuation_range: string;
  implied_ev_arr_multiple: string;
  current_arr_usd: number;
  gross_margin_pct: number;
  net_revenue_retention_pct: number;
  nda_acquirers_active: number;
  cleanroom_session_status: string;
  ip_merkle_root: string;
  patent_portfolio_count: number;
  defense_score: string;
}

interface MnaAcquirer {
  id: string;
  acquirer_name: string;
  tier: string;
  nda_status: string;
  cleanroom_clearance: string;
  last_access: string;
  diligence_focus: string;
  watermark_id: string;
}

interface MnaCleanroomReceipt {
  disclosure_id: string;
  timestamp: string;
  acquirer_id: string;
  acquirer_name: string;
  access_level: string;
  validity_hours: number;
  ephemeral_watermark_hash: string;
  merkle_asset_tree_root: string;
  cleanroom_status: string;
  audit_compliance_seal: string;
}

interface AutonomousRedteamMetrics {
  total_attacks_synthesized: number;
  swarm_bypass_resistance_rate: string;
  mean_time_to_mitigate_ms: number;
  active_adversarial_agents: number;
  zero_day_jailbreaks_discovered: number;
  auto_generated_guardrails: number;
  swarm_status: string;
}

interface AutonomousRedteamCampaign {
  id: string;
  name: string;
  target_component: string;
  adversarial_method: string;
  attempts_count: number;
  mitigated_count: number;
  success_rate_pct: number;
  severity: string;
  status: string;
  mitigation_rule_id: string;
}

interface AutonomousRedteamDrillReceipt {
  drill_id: string;
  timestamp: string;
  target_component: string;
  attack_vector: string;
  intensity_level: string;
  attacks_generated: number;
  attacks_neutralized: number;
  evasion_attempts_discovered: number;
  synthesized_mitigation_rule: string;
  mitigation_latency_ms: number;
  drill_status: string;
  audit_verification_seal: string;
}

interface MulticloudWanTelemetry {
  inter_cloud_latency_ms: number;
  inter_cloud_sla_ms: number;
  monthly_egress_cost_avoided_usd: number;
  active_overlay_links: number;
  bgp_evpn_peering_health_pct: number;
  packet_jitter_ms: number;
  mesh_status: string;
}

interface MulticloudWanRoute {
  id: string;
  source: string;
  destination: string;
  latency_ms: number;
  jitter_ms: number;
  throughput_gbps: number;
  egress_fee_status: string;
  bgp_asn: string;
  status: string;
}

interface MulticloudWanOptimizationReceipt {
  optimization_id: string;
  timestamp: string;
  routing_policy: string;
  rebalance_ratio_pct: number;
  routes_optimized_count: number;
  latency_reduction_ms: number;
  monthly_projected_savings_usd: number;
  bgp_convergence_latency_ms: number;
  mesh_status: string;
  audit_verification_seal: string;
}

interface AlgorithmicDividendPool {
  total_pool_balance_usd: number;
  annualized_distribution_yield_pct: number;
  retained_earnings_usd: number;
  sec_rule_144_compliance_status: string;
  irs_withholding_engine: string;
  total_distributions_ytd_usd: number;
  currency: string;
}

interface AlgorithmicDividendBeneficiary {
  id: string;
  entity_name: string;
  share_class: string;
  equity_share_pct: number;
  distribution_allocation_usd: number;
  tax_withholding_rate_pct: number;
  jurisdiction: string;
  status: string;
}

interface AlgorithmicDividendReceipt {
  disbursement_id: string;
  timestamp: string;
  distribution_round: string;
  disburse_amount_usd: number;
  beneficiaries_settled_count: number;
  sec_rule_144_volume_check: string;
  tax_withholding_processed_usd: number;
  disbursement_status: string;
  audit_verification_seal: string;
}

interface FirmwareRotMetrics {
  total_nodes_monitored: number;
  verified_attestation_rate: number;
  mean_attestation_cycle_ms: number;
  active_enclaves_count: number;
  firmware_drift_events: number;
  tpm_spec_version: string;
  nist_compliance: string;
  last_attestation_timestamp: string;
}

interface FirmwareRotEnclave {
  node_id: string;
  hardware_silicon: string;
  cloud_provider: string;
  enclave_type: string;
  pcr_composite_hash: string;
  dice_layer_chain: string;
  pqc_signature_scheme: string;
  status: string;
  drift_detected: boolean;
  uptime_hours: number;
  last_measured_ms_ago: number;
}

interface FirmwareRotAttestationReceipt {
  receipt_id: string;
  node_id: string;
  nonce: string;
  timestamp: string;
  hardware_silicon: string;
  pcr_composite_hash: string;
  dice_layer_chain: string;
  pqc_signature_scheme: string;
  measurement_duration_ms: number;
  pcr_valid: boolean;
  signature_verified: boolean;
  firmware_drift_detected: boolean;
  status: string;
}

interface K8sFleetTelemetry {
  total_clusters: number;
  healthy_clusters: number;
  total_node_capacity: number;
  global_qps: number;
  ingress_mean_latency_ms: number;
  spillover_active: boolean;
  anycast_vip: string;
  fleet_orchestrator: string;
  last_rebalance_timestamp: string;
}

interface K8sFleetCluster {
  cluster_id: string;
  cloud_provider: string;
  region: string;
  node_count: number;
  traffic_weight_pct: number;
  cpu_utilization_pct: number;
  health_status: string;
  ingress_latency_ms: number;
  cilium_mesh_connected: boolean;
}

interface K8sFleetRebalanceReceipt {
  receipt_id: string;
  timestamp: string;
  strategy: string;
  clusters_updated: number;
  traffic_diverted_pct: number;
  new_ingress_mean_latency_ms: number;
  spillover_active: boolean;
  status: string;
  audit_trail_signature: string;
}

interface SovereignBondPortfolio {
  total_debt_authorized_usd: number;
  total_debt_issued_usd: number;
  remaining_debt_capacity_usd: number;
  composite_yield_curve_pct: number;
  credit_rating: string;
  dscr_ratio: number;
  active_syndicate_institutions: number;
  covenant_compliance_status: string;
  last_coupon_settlement: string;
}

interface SovereignBondTranche {
  tranche_id: string;
  note_name: string;
  principal_amount_usd: number;
  coupon_rate_pct: number;
  maturity_years: number;
  investor_syndicate: string;
  covenant_terms: string;
  status: string;
  next_coupon_date: string;
}

interface SovereignBondIssuanceReceipt {
  receipt_id: string;
  tranche_id: string;
  note_name: string;
  amount_issued_usd: number;
  timestamp: string;
  clearing_agent: string;
  dscr_ratio_post_issuance: number;
  covenant_status: string;
  settlement_wire_reference: string;
  status: string;
}

interface ContinuousCompliancePosture {
  overall_compliance_score_pct: number;
  frameworks_evaluated_count: number;
  total_controls_automated: number;
  passing_controls_count: number;
  continuous_evidence_collectors_active: number;
  auditor_access_mode: string;
  zero_trust_attestation_status: string;
  last_evidence_sync_timestamp: string;
}

interface ContinuousComplianceFramework {
  framework_id: string;
  framework_name: string;
  issuing_body: string;
  controls_count: number;
  compliance_rate_pct: number;
  auditor: string;
  status: string;
  next_renewal_date: string;
}

interface ContinuousComplianceReceipt {
  collection_id: string;
  framework_id: string;
  framework_name: string;
  timestamp: string;
  evidence_bundle_hash: string;
  controls_verified: number;
  auditor_notified: boolean;
  merkle_verification_root: string;
  status: string;
}

interface LeoSatelliteTelemetry {
  total_satellites_linked: number;
  active_constellations_count: number;
  inter_satellite_laser_links: number;
  uplink_bandwidth_gbps: number;
  leo_mean_latency_ms: number;
  terrestrial_fiber_bypass_active: boolean;
  mesh_encryption: string;
  last_orbital_switch_timestamp: string;
}

interface LeoSatelliteConstellation {
  constellation_id: string;
  operator: string;
  altitude_km: number;
  laser_crosslinks_active: number;
  downlink_speed_gbps: number;
  rtt_latency_ms: number;
  signal_quality_pct: number;
  status: string;
}

interface LeoSatelliteSwitchReceipt {
  switch_id: string;
  constellation_id: string;
  operator: string;
  timestamp: string;
  reason: string;
  switch_duration_ms: number;
  packet_loss_pct: number;
  laser_crosslinks_verified: number;
  encryption_seal: string;
  status: string;
}

interface ShareBuybackSummary {
  total_authorized_buyback_usd: number;
  executed_repurchases_usd: number;
  remaining_facility_usd: number;
  shares_retired_count: number;
  avg_execution_price_usd: number;
  sec_rule_10b18_status: string;
  vwap_price_improvement_pct: number;
  eps_accretion_pct: number;
  last_execution_timestamp: string;
}

interface ShareBuybackOrder {
  order_id: string;
  tranche_name: string;
  authorized_amount_usd: number;
  shares_acquired: number;
  execution_venue: string;
  algorithm: string;
  status: string;
  fill_timestamp: string;
}

interface ShareBuybackReceipt {
  receipt_id: string;
  order_id: string;
  tranche_name: string;
  shares_repurchased: number;
  amount_spent_usd: number;
  avg_price_usd: number;
  timestamp: string;
  safe_harbor_volume_cap_pct: number;
  sec_rule_10b18_compliant: boolean;
  shares_cancelled_ledger_seal: string;
  status: string;
}

interface QuantumEntropyConsumer {
  service: string;
  consumption_rate_mbps: number;
  entropy_standard: string;
}

interface QuantumRngPosture {
  pool_id: string;
  status: string;
  min_entropy_bits_per_byte: number;
  nist_sp800_90b_compliant: boolean;
  entropy_generation_rate_gbps: number;
  buffered_entropy_bytes: number;
  active_devices: number;
  total_bytes_streamed: number;
  last_reseeding_timestamp: string;
  consumers: QuantumEntropyConsumer[];
}

interface QuantumRngDevice {
  device_id: string;
  model: string;
  source_physics: string;
  sampling_rate_ghz: number;
  entropy_rate_gbps: number;
  health_state: string;
  location: string;
  purity_score: number;
  last_health_check: string;
}

interface QuantumRngReceipt {
  success: boolean;
  reseed_id: string;
  source_device: string;
  bytes_injected: number;
  min_entropy: number;
  digest_sha256: string;
  timestamp: string;
  pool_status: string;
}

interface DatacenterThermalTelemetry {
  fleet_id: string;
  status: string;
  aggregate_pue: number;
  target_pue: number;
  total_cooling_capacity_mw: number;
  current_thermal_load_mw: number;
  average_fluid_temp_c: number;
  subsea_heat_dissipation_kw_m2: number;
  renewable_mix_percentage: number;
  active_immersion_pods: number;
  total_subsea_servers: number;
}

interface ImmersionPod {
  pod_id: string;
  name: string;
  location: string;
  cooling_technology: string;
  server_count: number;
  power_draw_mw: number;
  fluid_temp_c: number;
  target_temp_c: number;
  pue: number;
  coolant_flow_lpm: number;
  status: string;
  last_telemetry: string;
}

interface DatacenterCoolingReceipt {
  success: boolean;
  opt_id: string;
  target_pod: string;
  previous_pue: number;
  optimized_pue: number;
  new_fluid_temp_c: number;
  fleet_aggregate_pue: number;
  status: string;
}

interface SecondaryExchangeMarketSummary {
  ats_venue_id: string;
  name: string;
  status: string;
  sec_crd_number: string;
  regulatory_framework: string;
  total_notional_volume_crossed_usd: number;
  settled_blocks_count: number;
  clearing_latency_ms: number;
  crossing_spread_bps: number;
  midpoint_reference_price_usd: number;
  total_buy_interest_usd: number;
  total_sell_interest_usd: number;
  market_depth_match_ratio: number;
}

interface SecondaryExchangeOrder {
  order_id: string;
  side: string;
  participant_type: string;
  shares: number;
  price_limit_usd: number;
  notional_usd: number;
  order_type: string;
  status: string;
  timestamp: string;
}

interface SecondaryExchangeReceipt {
  success: boolean;
  cross_id: string;
  shares_cleared: number;
  clearing_price_usd: number;
  gross_notional_usd: number;
  merkle_root: string;
  timestamp: string;
  settlement_status: string;
}

interface ZkGovCloudPosture {
  gateway_id: string;
  status: string;
  fedramp_baseline: string;
  il_classification: string;
  continuous_attestation_score_pct: number;
  total_nist_controls_certified: number;
  zero_knowledge_verifier_type: string;
  open_poam_items_count: number;
  proof_generation_latency_ms: number;
  last_proof_verification_timestamp: string;
}

interface ZkGovCloudControl {
  control_id: string;
  name: string;
  family: string;
  zk_proof_status: string;
  telemetry_stream: string;
  sampling_cadence: string;
  last_proven_at: string;
}

interface ZkGovCloudReceipt {
  success: boolean;
  proof_id: string;
  target_control: string;
  public_input_hash: string;
  zk_proof_hex: string;
  verification_result: string;
  timestamp: string;
  status: string;
}

interface SpaceQuantumTelemetry {
  mesh_id: string;
  status: string;
  optical_bandwidth_gbps: number;
  mean_quantum_ber_pct: number;
  active_optical_transceivers: number;
  max_link_distance_km: number;
  pointing_accuracy_microrad: number;
  entangled_photon_pairs_rate_hz: number;
  secret_key_rate_kbps: number;
  atmospheric_scintillation_mitigation: string;
}

interface SpaceQuantumGroundStation {
  station_id: string;
  name: string;
  location: string;
  telescope_aperture_m: number;
  optical_channel_status: string;
  laser_wavelength_nm: number;
  qber_pct: number;
  snr_db: number;
  last_alignment: string;
}

interface SpaceQuantumAlignmentReceipt {
  success: boolean;
  alignment_id: string;
  station_id: string;
  target_satellite: string;
  qber_pct: number;
  snr_db: number;
  timestamp: string;
  status: string;
}

interface SyntheticIpoMarketSummary {
  venue_id: string;
  name: string;
  status: string;
  ticker_symbol: string;
  exchange_target: string;
  implied_market_cap_usd: number;
  shares_offered_count: number;
  clearing_price_usd: number;
  total_bids_submitted_count: number;
  total_demand_shares: number;
  oversubscription_ratio: number;
  greenshoe_overallotment_shares: number;
  greenshoe_stabilization_active: boolean;
  gross_proceeds_usd: number;
  last_clearing_timestamp: string;
}

interface SyntheticIpoBid {
  bid_id: string;
  bidder_name: string;
  shares_requested: number;
  bid_price_usd: number;
  allocation_shares: number;
  allocation_value_usd: number;
  status: string;
  timestamp: string;
}

interface SyntheticIpoReceipt {
  success: boolean;
  receipt_id: string;
  clearing_price_usd: number;
  shares_distributed: number;
  gross_capital_raised_usd: number;
  merkle_root: string;
  timestamp: string;
  status: string;
}

interface ConfidentialAiPosture {
  enclave_id: string;
  status: string;
  gpu_architecture: string;
  total_confidential_gpus: number;
  hardware_attestation_standard: string;
  enclave_integrity_score_pct: number;
  mpc_secret_sharing_scheme: string;
  zero_plaintext_leakage_verified: boolean;
  memory_encryption_cipher: string;
  last_attestation_timestamp: string;
}

interface ConfidentialAiCluster {
  cluster_id: string;
  region: string;
  gpu_count: number;
  model_hosted: string;
  attestation_status: string;
  pci_encryption_state: string;
  mpc_participants_online: number;
  last_health_check: string;
}

interface ConfidentialAiReceipt {
  success: boolean;
  receipt_id: string;
  cluster_id: string;
  spdm_cert_chain_hash: string;
  attestation_verdict: string;
  timestamp: string;
  status: string;
}

interface OrbitalDatacenterTelemetry {
  constellation_id: string;
  status: string;
  orbit_type: string;
  inclination_deg: number;
  total_satellite_nodes: number;
  orbital_compute_capacity_pflops: number;
  solar_power_efficiency_pct: number;
  cooling_sink: string;
  optical_isl_latency_ms: number;
  carbon_footprint_g_co2_per_kwh: number;
  debris_avoidance_status: string;
}

interface OrbitalDatacenterNode {
  node_id: string;
  name: string;
  altitude_km: number;
  solar_power_generation_kw: number;
  active_gpus: number;
  inference_throughput_tps: number;
  laser_crosslinks_online: number;
  status: string;
  last_telemetry: string;
}

interface OrbitalDatacenterReceipt {
  success: boolean;
  job_id: string;
  target_node: string;
  workload: string;
  tokens_processed: number;
  latency_downlink_ms: number;
  timestamp: string;
  status: string;
}

interface SovereignFxPoolSummary {
  pool_id: string;
  name: string;
  status: string;
  total_facility_size_usd: number;
  active_capital_deployed_usd: number;
  annualized_carry_yield_pct: number;
  fx_delta_exposure_bps: number;
  forward_hedge_ratio_pct: number;
  central_bank_repo_facilities: number;
  daily_carry_income_usd: number;
  last_rebalance_timestamp: string;
}

interface SovereignFxPosition {
  position_id: string;
  currency_pair: string;
  notional_usd: number;
  base_rate_spread_bps: number;
  forward_hedge_status: string;
  annualized_yield_pct: number;
  settlement_venue: string;
  status: string;
}

interface SovereignFxReceipt {
  success: boolean;
  receipt_id: string;
  rebalance_action: string;
  notional_rolled_usd: number;
  net_fx_delta: string;
  cls_seal: string;
  timestamp: string;
  status: string;
}

interface NeuromorphicPufPosture {
  sentinel_id: string;
  status: string;
  silicon_technology_node: string;
  total_enrolled_devices: number;
  crp_entropy_bits: number;
  silicon_uniqueness_score_pct: number;
  intra_chip_hamming_distance_pct: number;
  inter_chip_hamming_distance_pct: number;
  zero_cloning_guarantee: boolean;
  anti_tamper_sensor_state: string;
  last_challenge_timestamp: string;
}

interface NeuromorphicPufDevice {
  device_id: string;
  device_name: string;
  silicon_lot: string;
  puf_cores_count: number;
  challenge_latency_ms: number;
  hamming_stability_pct: number;
  tamper_evidence_status: string;
  status: string;
}

interface NeuromorphicPufReceipt {
  success: boolean;
  receipt_id: string;
  device_id: string;
  challenge_nonce: string;
  response_digest: string;
  authenticity_verdict: string;
  timestamp: string;
  status: string;
}

interface FsoUrbanMeshTelemetry {
  mesh_id: string;
  status: string;
  total_optical_transceivers: number;
  aggregate_bandwidth_tbps: number;
  laser_wavelength_nm: number;
  adaptive_optics_correction_hz: number;
  optical_beam_divergence_mrad: number;
  atmospheric_availability_pct: number;
  average_urban_latency_us: number;
  weather_degradation_margin_db: number;
}

interface FsoUrbanMeshLink {
  link_id: string;
  link_name: string;
  distance_km: number;
  link_capacity_tbps: number;
  measured_latency_us: number;
  optical_snr_db: number;
  beam_steering_status: string;
  status: string;
}

interface FsoUrbanMeshReceipt {
  success: boolean;
  receipt_id: string;
  link_id: string;
  calibrated_snr_db: number;
  residual_jitter_urad: number;
  wavefront_correction_mode: string;
  timestamp: string;
  status: string;
}

interface CarbonCreditPoolSummary {
  exchange_id: string;
  status: string;
  registry_standard: string;
  total_credit_pool_tco2e: number;
  active_credits_available_tco2e: number;
  retired_credits_cumulative_tco2e: number;
  credit_spot_price_usd_per_ton: number;
  datacenter_power_offset_ratio_pct: number;
  green_bond_settlement_currency: string;
  dual_counting_prevention_guarantee: boolean;
  last_settlement_timestamp: string;
}

interface CarbonCreditTranche {
  tranche_id: string;
  project_name: string;
  host_nation: string;
  volume_tco2e: number;
  price_per_ton_usd: number;
  vintage_year: number;
  additionality_score_pct: number;
  status: string;
}

interface CarbonCreditReceipt {
  success: boolean;
  receipt_id: string;
  tranche_id: string;
  tons_retired: number;
  total_value_usd: number;
  unfccc_retirement_serial: string;
  timestamp: string;
  status: string;
}

interface DroneDefensePosture {
  grid_id: string;
  status: string;
  radar_detection_band: string;
  total_sensor_turrets: number;
  kinetic_interceptor_drones: number;
  rf_jamming_channels: number;
  airspace_interdiction_rate_pct: number;
  average_target_lock_latency_ms: number;
  gps_spoofing_containment: string;
  last_interception_timestamp: string;
}

interface DroneDefensePerimeter {
  perimeter_id: string;
  campus_name: string;
  coverage_radius_km: number;
  turrets_online: number;
  active_interceptors: number;
  rf_emitter_power_kw: number;
  threat_level: string;
  status: string;
}

interface DroneDefenseReceipt {
  success: boolean;
  receipt_id: string;
  perimeter_id: string;
  target_class: string;
  countermeasure_type: string;
  timestamp: string;
  status: string;
}

interface GeothermalTelemetry {
  reactor_id: string;
  status: string;
  thermal_source_depth_km: number;
  borehole_steam_temp_c: number;
  borehole_pressure_bar: number;
  total_electrical_generation_mw: number;
  active_compute_load_mw: number;
  power_usage_effectiveness_pue: number;
  carbon_footprint_g_co2_per_kwh: number;
  binary_cycle_cooling_sink: string;
  seismic_damping_status: string;
}

interface GeothermalBorehole {
  borehole_id: string;
  name: string;
  depth_m: number;
  flow_rate_kg_s: number;
  wellhead_temp_c: number;
  turbine_output_mw: number;
  cooling_efficiency_cop: number;
  status: string;
}

interface GeothermalReceipt {
  success: boolean;
  receipt_id: string;
  borehole_id: string;
  turbine_throttle_pct: number;
  generator_output_mw: number;
  timestamp: string;
  status: string;
}

interface CatBondSummary {
  syndicate_id: string;
  status: string;
  total_underwriting_capacity_usd: number;
  collateral_in_sovereign_escrow_usd: number;
  weighted_coupon_yield_pct: number;
  cumulative_claims_paid_usd: number;
  loss_ratio_pct: number;
  parametric_oracle_source: string;
  smart_contract_escrow_standard: string;
  last_audit_timestamp: string;
}

interface CatBond {
  bond_id: string;
  peril_name: string;
  principal_usd: number;
  coupon_pct: number;
  trigger_condition: string;
  underwriting_lead: string;
  rating: string;
  status: string;
}

interface CatBondReceipt {
  success: boolean;
  receipt_id: string;
  bond_id: string;
  oracle_verified_trigger: string;
  settlement_action: string;
  net_drawdown_usd: number;
  timestamp: string;
  status: string;
}

interface SubseaSonarPosture {
  grid_id: string;
  status: string;
  sensor_technology: string;
  monitored_subsea_cables_km: number;
  acoustic_hydrophone_nodes: number;
  quantum_magnetometer_buoys: number;
  threat_detection_probability_pct: number;
  mean_acoustic_localization_error_m: number;
  surface_vessel_signature_filtering: string;
  last_tamper_event_timestamp: string;
}

interface SubseaCable {
  cable_id: string;
  corridor_name: string;
  length_km: number;
  hydrophones_online: number;
  quantum_mag_online: number;
  acoustic_noise_floor_db: number;
  tamper_detection_state: string;
  status: string;
}

interface SubseaSonarReceipt {
  success: boolean;
  receipt_id: string;
  cable_id: string;
  acoustic_signature: string;
  timestamp: string;
  status: string;
}

interface MhdCryoTelemetry {
  datacenter_id: string;
  status: string;
  ocean_depth_m: number;
  ambient_seawater_temp_c: number;
  cryo_coolant_temp_c: number;
  mhd_pump_magnetic_field_tesla: number;
  seawater_volumetric_flow_m3_s: number;
  total_compute_capacity_mw: number;
  cooling_pue: number;
  moving_mechanical_parts: number;
  acoustic_stealth_db: number;
  last_modulation_timestamp: string;
}

interface MhdAbyssalPod {
  pod_id: string;
  name: string;
  depth_m: number;
  compute_capacity_mw: number;
  coolant_temp_c: number;
  flow_rate_m3_s: number;
  magnetic_field_t: number;
  status: string;
}

interface MhdPumpReceipt {
  success: boolean;
  receipt_id: string;
  pod_id: string;
  target_magnetic_field_tesla: number;
  seawater_volumetric_flow_m3_s: number;
  timestamp: string;
  status: string;
}

interface SovereignCdsSummary {
  clearinghouse_id: string;
  status: string;
  total_gross_notional_usd: number;
  netted_exposure_usd: number;
  multilateral_netting_efficiency_pct: number;
  initial_margin_in_escrow_usd: number;
  daily_variation_margin_settled_usd: number;
  clearinghouse_collateral_ratio_pct: number;
  isda_credit_derivatives_standard: string;
  last_settlement_timestamp: string;
}

interface SovereignCdsSwap {
  swap_id: string;
  reference_entity: string;
  gross_notional_usd: number;
  tenor: string;
  spread_bps: number;
  margin_collateral_usd: number;
  clearing_status: string;
  rating: string;
}

interface SovereignCdsReceipt {
  success: boolean;
  receipt_id: string;
  swap_id: string;
  variation_margin_applied_usd: number;
  timestamp: string;
  status: string;
}

interface HapsSurveillancePosture {
  dome_id: string;
  status: string;
  operating_altitude_ft: number;
  persistent_station_duration_days: number;
  active_haps_airships: number;
  optical_laser_crosslinks: number;
  sigint_spectrum_coverage_ghz: string;
  resolution_ground_gsd_cm: number;
  coverage_aperture_sq_km: number;
  last_tasking_timestamp: string;
}

interface HapsPlatform {
  platform_id: string;
  callsign: string;
  station_corridor: string;
  altitude_ft: number;
  optical_crosslinks_online: number;
  solar_battery_charge_pct: number;
  payload_sensors: string;
  status: string;
}

interface HapsTaskReceipt {
  success: boolean;
  receipt_id: string;
  platform_id: string;
  target_corridor: string;
  timestamp: string;
  status: string;
}

interface FusionTokamakTelemetry {
  reactor_id: string;
  status: string;
  plasma_core_temp_million_c: number;
  confinement_time_tau_s: number;
  magnetic_toroidal_field_tesla: number;
  fusion_gain_q_factor: number;
  total_thermal_generation_mw: number;
  net_electrical_output_mw: number;
  active_datacenter_load_mw: number;
  cooling_water_loop: string;
  power_usage_effectiveness_pue: number;
  last_modulation_timestamp: string;
}

interface FusionTokamakReactor {
  reactor_id: string;
  name: string;
  core_temp_m_c: number;
  toroidal_field_tesla: number;
  fusion_q_gain: number;
  net_output_mw: number;
  tritium_breeding_ratio: number;
  status: string;
}

interface FusionTokamakReceipt {
  success: boolean;
  receipt_id: string;
  reactor_id: string;
  plasma_throttle_pct: number;
  net_output_mw: number;
  timestamp: string;
  status: string;
}

interface CbdcLiquiditySummary {
  bridge_id: string;
  status: string;
  daily_settlement_volume_usd: number;
  connected_central_banks: number;
  average_settlement_latency_ms: number;
  pvp_atomic_guarantee: string;
  active_cbdc_corridors: number;
  collateral_pool_in_escrow_usd: number;
  counterparty_slippage_bps: number;
  compliance_standard: string;
  last_settlement_timestamp: string;
}

interface CbdcCorridor {
  corridor_id: string;
  currency_pair: string;
  central_banks: string;
  daily_volume_usd: number;
  settlement_latency_ms: number;
  liquidity_pool_usd: number;
  pvp_status: string;
  status: string;
}

interface CbdcTransferReceipt {
  success: boolean;
  receipt_id: string;
  corridor_id: string;
  settled_amount_usd: number;
  timestamp: string;
  status: string;
}

// --- Phase XIX: Directives 55, 56, 57 Interfaces ---
interface LidarPosture {
  system_id: string;
  status: string;
  guide_star_laser_wavelength_nm: number;
  optical_turbulence_coherence_r0_cm: number;
  atmospheric_strehl_ratio: number;
  active_lidar_stations: number;
  laser_power_kw: number;
  isoplanatic_angle_arcsec: number;
  bandwidth_khz: number;
  last_beam_compensation_timestamp: string;
}

interface LidarStation {
  station_id: string;
  name: string;
  elevation_m: number;
  laser_power_kw: number;
  strehl_ratio: number;
  tracking_target: string;
  turbulence_r0_cm: number;
  status: string;
}

interface LidarCompensationReceipt {
  success: boolean;
  receipt_id: string;
  station_id: string;
  station_name: string;
  deformable_actuators: number;
  timestamp: string;
  status: string;
}

interface AntimatterTelemetry {
  facility_id: string;
  status: string;
  positron_storage_capacity: number;
  current_positron_count: number;
  trap_magnetic_field_tesla: number;
  containment_vacuum_torr: number;
  storage_half_life_days: number;
  microfusion_peak_power_gw: number;
  pulse_frequency_hz: number;
  net_power_efficiency_pct: number;
  cooling_temperature_kelvin: number;
  last_microfusion_pulse_timestamp: string;
}

interface AntimatterTrap {
  trap_id: string;
  name: string;
  positron_inventory: number;
  magnetic_field_tesla: number;
  electrode_potential_volts: number;
  cryo_temp_kelvin: number;
  status: string;
}

interface AntimatterPulseReceipt {
  success: boolean;
  receipt_id: string;
  trap_id: string;
  trap_name: string;
  positrons_annihilated: number;
  peak_power_gw: number;
  timestamp: string;
  status: string;
}

interface SwfSummary {
  matrix_id: string;
  status: string;
  total_sovereign_aum_usd: number;
  participating_funds: number;
  daily_rebalance_capacity_usd: number;
  maximum_market_impact_bps: number;
  cross_asset_correlations_tracked: number;
  sharpe_ratio_composite: number;
  esg_sovereign_compliance_score: number;
  last_macro_rebalance_timestamp: string;
}

interface SwfAllocation {
  allocation_id: string;
  asset_class: string;
  sovereign_target_pct: number;
  current_allocation_pct: number;
  notional_aum_usd: number;
  liquidity_tier: string;
  hedging_instrument: string;
  risk_weight: number;
  status: string;
}

interface SwfRebalanceReceipt {
  success: boolean;
  receipt_id: string;
  allocation_id: string;
  asset_class: string;
  rebalance_amount_usd: number;
  timestamp: string;
  status: string;
}

// --- Phase XX: Directives 58, 59, 60 Interfaces ---
interface SpaceSolarTelemetry {
  grid_id: string;
  status: string;
  orbital_solar_capacity_gw: number;
  downlink_frequency_ghz: number;
  phased_array_aperture_km: number;
  rectenna_ground_conversion_efficiency_pct: number;
  atmospheric_penetration_loss_pct: number;
  delivered_terrestrial_power_gw: number;
  active_rectenna_farms: number;
  last_beam_steering_timestamp: string;
}

interface RectennaArray {
  array_id: string;
  name: string;
  surface_area_sq_km: number;
  reception_capacity_gw: number;
  current_output_gw: number;
  diode_conversion_efficiency_pct: number;
  grid_intertie: string;
  status: string;
}

interface RectennaSteerReceipt {
  success: boolean;
  receipt_id: string;
  array_id: string;
  array_name: string;
  phase_shift_deg: number;
  power_delivered_gw: number;
  timestamp: string;
  status: string;
}

interface PqcPosture {
  sandbox_id: string;
  status: string;
  simulated_surface_code_distance: number;
  logical_qubits_emulated: number;
  physical_error_rate_threshold: number;
  evaluated_pqc_suites: number;
  kyber_lattice_dimension: number;
  dilithium_security_level: string;
  automated_reratchet_interval_s: number;
  last_reratchet_timestamp: string;
}

interface PqcAlgorithm {
  algorithm_id: string;
  name: string;
  standard: string;
  lattice_dimension: number;
  quantum_security_bits: number;
  qubits_needed_for_break: number;
  re_ratchet_state: string;
  status: string;
}

interface PqcReratchetReceipt {
  success: boolean;
  receipt_id: string;
  algorithm_id: string;
  algorithm_name: string;
  epoch_rotation_index: number;
  timestamp: string;
  status: string;
}

interface SynFuelSummary {
  exchange_id: string;
  status: string;
  total_co2_sequestered_metric_tons: number;
  daily_synfuel_production_barrels: number;
  fischer_tropsch_catalytic_efficiency_pct: number;
  lifecycle_carbon_intensity_gco2e_per_mj: number;
  sovereign_strategic_reserve_barrels: number;
  cleared_trade_volume_usd: number;
  active_refineries: number;
  last_fuel_settlement_timestamp: string;
}

interface SynFuelRefinery {
  refinery_id: string;
  name: string;
  fuel_grade: string;
  daily_output_barrels: number;
  co2_capture_source: string;
  h2_source: string;
  carbon_intensity_gco2e: number;
  status: string;
}

interface SynFuelReceipt {
  success: boolean;
  receipt_id: string;
  contract_id: string;
  refinery_id: string;
  refinery_name: string;
  fuel_barrels_settled: number;
  settled_amount_usd: number;
  timestamp: string;
  status: string;
}

// Directive 61: Terahertz Stealth Radar
interface TerahertzPosture {
  system_id: string;
  status: string;
  operating_frequency_band_thz: string;
  spatial_resolution_submillimeter_mm: number;
  quantum_entangled_photon_pairs_sec: number;
  stealth_ram_penetration_depth_cm: number;
  synthetic_aperture_scan_radius_km: number;
  active_radar_apertures: number;
  detected_low_observable_signatures: number;
  last_airspace_scan_timestamp: string;
}

interface RadarAperture {
  aperture_id: string;
  name: string;
  elevation_m: number;
  frequency_thz: number;
  resolution_mm: number;
  stealth_targets_tracked: number;
  quantum_snr_db: number;
  status: string;
}

interface TerahertzScanReceipt {
  success: boolean;
  receipt_id: string;
  aperture_id: string;
  aperture_name: string;
  scan_sector: string;
  targets_de_cloaked: number;
  timestamp: string;
  status: string;
}

// Directive 62: Stellarator HyperGrid
interface StellaratorTelemetry {
  reactor_id: string;
  status: string;
  magnetic_configuration: string;
  steady_state_plasma_runtime_hours: number;
  peak_magnetic_field_tesla: number;
  fuel_mixture: string;
  tritium_blanket_required: boolean;
  net_electrical_output_mw: number;
  direct_mhd_tap_efficiency_pct: number;
  datacenter_pue: number;
  active_modular_coils: number;
  last_modulation_timestamp: string;
}

interface ModularCoil {
  coil_id: string;
  name: string;
  current_density_ma_per_sq_m: number;
  magnetic_field_tesla: number;
  quench_margin_kelvin: number;
  coolant: string;
  status: string;
}

interface StellaratorReceipt {
  success: boolean;
  receipt_id: string;
  coil_id: string;
  coil_name: string;
  magnetic_shear_correction_pct: number;
  mhd_tap_output_mw: number;
  timestamp: string;
  status: string;
}

// Directive 63: Programmable Carbon Repo
interface CarbonRepoSummary {
  facility_id: string;
  status: string;
  total_eligible_carbon_collateral_usd: number;
  active_overnight_repo_volume_usd: number;
  overnight_repo_rate_pct: number;
  haircut_pct: number;
  participating_tier1_banks: number;
  verified_geological_co2_certificates_tons: number;
  sovereign_green_reserve_guarantee: string;
  last_repo_settlement_timestamp: string;
}

interface RepoFacility {
  facility_id: string;
  name: string;
  borrower_type: string;
  credit_limit_usd: number;
  utilized_amount_usd: number;
  collateral_coverage_pct: number;
  settlement_tenor: string;
  status: string;
}

interface CarbonRepoReceipt {
  success: boolean;
  receipt_id: string;
  facility_id: string;
  facility_name: string;
  repo_notional_usd: number;
  carbon_certificates_pledged_tons: number;
  repo_rate_pct: number;
  timestamp: string;
  status: string;
}

// Directive 64: Orbital Space Quantum Memory
interface SpaceQuantumMemoryPosture {
  system_id: string;
  status: string;
  memory_medium: string;
  optical_coherence_time_ms: number;
  photon_storage_fidelity_pct: number;
  buffered_entangled_pairs: number;
  orbital_repeater_nodes: number;
  active_optical_memory_cells: number;
  qber_post_buffer_pct: number;
  last_buffer_swap_timestamp: string;
}

interface QuantumMemoryNode {
  node_id: string;
  name: string;
  altitude_km: number;
  memory_cells: number;
  coherence_ms: number;
  fidelity_pct: number;
  buffered_pairs_m: number;
  status: string;
}

interface SpaceQuantumMemoryReceipt {
  success: boolean;
  receipt_id: string;
  node_id: string;
  node_name: string;
  buffered_bits: number;
  fidelity_pct: number;
  timestamp: string;
  status: string;
}

// Directive 65: Geothermal Supercritical Magma Tap
interface GeothermalSupercriticalTelemetry {
  tap_system_id: string;
  status: string;
  well_drilling_depth_meters: number;
  subsurface_rock_temperature_celsius: number;
  supercritical_fluid_pressure_bar: number;
  gross_thermal_power_mwt: number;
  net_electrical_output_mw: number;
  closed_loop_binary_efficiency_pct: number;
  datacenter_pue: number;
  active_supercritical_wells: number;
  last_thermal_cycle_timestamp: string;
}

interface SupercriticalWell {
  well_id: string;
  name: string;
  depth_m: number;
  temp_c: number;
  pressure_bar: number;
  output_mw: number;
  status: string;
}

interface GeothermalSupercriticalReceipt {
  success: boolean;
  receipt_id: string;
  well_id: string;
  well_name: string;
  flow_rate_kg_s: number;
  net_power_mw: number;
  timestamp: string;
  status: string;
}

// Directive 66: Sovereign Gold Tokenization Rail
interface SovereignGoldSummary {
  vault_system_id: string;
  status: string;
  total_allocated_gold_metric_tons: number;
  custody_vault_locations: string;
  gold_backing_notional_usd: number;
  tokenized_bullion_supply_oz: number;
  audit_verification_standard: string;
  instant_dvp_settlement_sla_sec: number;
  active_participating_central_banks: number;
  last_dvp_settlement_timestamp: string;
}

interface GoldVault {
  vault_id: string;
  name: string;
  location: string;
  allocated_tons: number;
  bar_serial_count: number;
  purity_fineness: number;
  audit_status: string;
  status: string;
}

interface GoldDvpReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  allocated_oz_transferred: number;
  dvp_speed_sec: number;
  timestamp: string;
  status: string;
}

// Directive 67: Dark Fiber Soliton Mesh
interface DarkFiberSolitonPosture {
  system_id: string;
  status: string;
  fiber_ring_topology: string;
  total_route_length_km: number;
  soliton_pulse_width_ps: number;
  optical_wavelength_nm: number;
  line_rate_throughput_tbps: number;
  active_subsea_cables: number;
  dispersion_managed_repeaters: number;
  polarization_tracking_accuracy_pct: number;
  last_soliton_recalibration_timestamp: string;
}

interface SolitonCable {
  cable_id: string;
  name: string;
  route: string;
  length_km: number;
  throughput_tbps: number;
  repeaters: number;
  qber_pct: number;
  status: string;
}

interface DarkFiberSolitonReceipt {
  success: boolean;
  receipt_id: string;
  cable_id: string;
  cable_name: string;
  pulse_bias_mw: number;
  soliton_snr_db: number;
  timestamp: string;
  status: string;
}

// Directive 68: Magnetocaloric Sub-Kelvin Cryo Loop
interface MagnetocaloricCryoTelemetry {
  cryo_system_id: string;
  status: string;
  refrigeration_technology: string;
  magnetic_refrigerant: string;
  base_temperature_millikelvin: number;
  cryogenic_cooling_power_microwatts: number;
  supported_exascale_qubits: number;
  cryocooler_pue: number;
  active_adr_stages: number;
  last_demagnetization_cycle_timestamp: string;
}

interface CadrStage {
  stage_id: string;
  name: string;
  temp_k: number;
  magnetic_field_t: number;
  cooling_power_w: number;
  status: string;
}

interface MagnetocaloricCryoReceipt {
  success: boolean;
  receipt_id: string;
  stage_id: string;
  stage_name: string;
  field_ramp_t_per_s: number;
  base_temp_mk: number;
  timestamp: string;
  status: string;
}

// Directive 69: Sovereign Lithium Reserve Facility
interface SovereignLithiumSummary {
  facility_id: string;
  status: string;
  total_physical_reserve_metric_tons: number;
  reserve_market_value_usd: number;
  allocated_warehouse_jurisdictions: string;
  active_battery_swap_volume_usd: number;
  swap_tenor_months: number;
  purity_grade_standard: string;
  participating_gigafactories: number;
  last_reserve_swap_timestamp: string;
}

interface LithiumDepot {
  facility_id: string;
  name: string;
  location: string;
  physical_stock_tons: number;
  capacity_gwh_equivalent: number;
  warehouse_receipt_audit: string;
  status: string;
}

interface SovereignLithiumReceipt {
  success: boolean;
  receipt_id: string;
  facility_id: string;
  facility_name: string;
  swap_amount_usd: number;
  lithium_tons_allocated: number;
  timestamp: string;
  status: string;
}

// Directive 70: Gravitational Gradient Radar
interface GravitationalRadarPosture {
  system_id: string;
  status: string;
  interferometer_arm_length_km: number;
  strain_sensitivity_h_per_sqrt_hz: number;
  laser_wavelength_nm: number;
  mass_gradient_resolution_eotvos: number;
  tracked_stealth_mass_vectors: number;
  active_interferometer_constellations: number;
  inertial_navigation_drift_arcsec_yr: number;
  last_gradient_sweep_timestamp: string;
}

interface GravAperture {
  aperture_id: string;
  name: string;
  position: string;
  baseline_km: number;
  laser_power_w: number;
  strain_floor: number;
  status: string;
}

interface GravRadarReceipt {
  success: boolean;
  receipt_id: string;
  aperture_id: string;
  aperture_name: string;
  sector: string;
  mass_signatures_resolved: number;
  gradient_resolution_eotvos: number;
  status: string;
  timestamp: string;
}

// Directive 71: Micro-Pumped Hydro Energy Storage
interface MicroHydroTelemetry {
  grid_system_id: string;
  status: string;
  total_installed_capacity_mw: number;
  stored_energy_gwh: number;
  hydraulic_head_meters: number;
  round_trip_efficiency_pct: number;
  response_time_milliseconds: number;
  active_subterranean_caverns: number;
  datacenter_transient_buffer_pct: number;
  datacenter_pue: number;
  last_pumping_cycle_timestamp: string;
}

interface PhesCavern {
  facility_id: string;
  name: string;
  location: string;
  head_m: number;
  capacity_mw: number;
  storage_mwh: number;
  roundtrip_eff_pct: number;
  status: string;
}

interface MicroHydroReceipt {
  success: boolean;
  receipt_id: string;
  facility_id: string;
  facility_name: string;
  dispatch_mw: number;
  response_time_ms: number;
  status: string;
  timestamp: string;
}

// Directive 72: Sovereign Helium-3 Depository
interface Helium3DepositorySummary {
  depository_id: string;
  status: string;
  total_allocated_he3_kg: number;
  fusion_energy_equivalent_petajoules: number;
  depository_valuation_usd: number;
  cleared_fusion_futures_volume_usd: number;
  isotopic_purity_pct: number;
  lunar_mining_surface_concessions: number;
  participating_sovereign_fusion_grids: number;
  last_depository_audit_timestamp: string;
}

interface Helium3Vault {
  vault_id: string;
  name: string;
  location: string;
  allocated_kg: number;
  cryo_temp_k: number;
  canister_serial_count: number;
  audit_status: string;
  status: string;
}

interface Helium3ClearingReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  he3_kg_allocated: number;
  status: string;
  timestamp: string;
}

// Directive 73: Quantum-Entangled Clock Network
interface QuantumClockPosture {
  network_id: string;
  status: string;
  clock_technology: string;
  systematic_frequency_uncertainty: number;
  femtosecond_timing_jitter_fs: number;
  relativistic_geodesy_height_res_mm: number;
  active_optical_lattice_nodes: number;
  satellite_free_space_optical_links: number;
  tamper_proof_timestamps_per_sec: number;
  last_frequency_comb_sync_timestamp: string;
}

interface OpticalClockNode {
  node_id: string;
  name: string;
  location: string;
  altitude_m: number;
  optical_freq_thz: number;
  allen_deviation_1s: number;
  status: string;
}

interface QuantumClockReceipt {
  success: boolean;
  receipt_id: string;
  node_id: string;
  node_name: string;
  target_geoid_height_mm: number;
  femtosecond_jitter_fs: number;
  status: string;
  timestamp: string;
}

// Directive 74: Subsea Basaltic CO2 Mineralization Grid
interface SubseaCo2Telemetry {
  system_id: string;
  status: string;
  total_annual_capacity_mt: number;
  cumulative_mineralized_co2_mt: number;
  reaction_kinetics_dissolution_months: number;
  injection_pressure_bar: number;
  seismic_integrity_index: number;
  active_offshore_wellheads: number;
  subterranean_basalt_formation_km2: number;
  permanence_guarantee_years: number;
  last_injection_pulse_timestamp: string;
}

interface BasaltWell {
  well_id: string;
  name: string;
  location: string;
  depth_m: number;
  flow_rate_t_per_h: number;
  mineralization_pct: number;
  seismic_risk: string;
  status: string;
}

interface SubseaCo2Receipt {
  success: boolean;
  receipt_id: string;
  well_id: string;
  well_name: string;
  injected_co2_metric_tons: number;
  mineralization_ratio_pct: number;
  status: string;
  timestamp: string;
}

// Directive 75: Sovereign Rare-Earth Neodymium Depository
interface NeodymiumDepositorySummary {
  depository_id: string;
  status: string;
  total_stock_ndfeb_metric_tons: number;
  depository_valuation_usd: number;
  allocated_forward_offtake_usd: number;
  dysprosium_terbium_heavy_fraction_pct: number;
  licensed_strategic_vaults: number;
  participating_turbine_defense_oems: number;
  remanence_br_tesla: number;
  coercivity_hcj_ka_per_m: number;
  last_depository_audit_timestamp: string;
}

interface NeodymiumVault {
  vault_id: string;
  name: string;
  location: string;
  stock_metric_tons: number;
  grade: string;
  offtake_coverage_pct: number;
  audit_standard: string;
  status: string;
}

interface NeodymiumOfftakeReceipt {
  success: boolean;
  receipt_id: string;
  vault_id: string;
  vault_name: string;
  settlement_usd: number;
  ndfeb_metric_tons_allocated: number;
  status: string;
  timestamp: string;
}








export default function GlobalScaleSyndicateStudio() {
  const [activeTab, setActiveTab] = useState<
    | "cti"
    | "sinkhole"
    | "graph"
    | "bgp"
    | "syndicate"
    | "redteam"
    | "soc"
    | "traffic"
    | "dataroom"
    | "diverter"
    | "lp_report"
    | "enclave"
    | "auditor"
    | "pqc"
    | "rpki"
    | "waf"
    | "hsm"
    | "esop"
    | "mesh"
    | "quorum"
    | "s1"
    | "dspm"
    | "finops"
    | "mna"
    | "swarm_redteam"
    | "wan_sdn"
    | "dividend"
    | "firmware_attestation"
    | "k8s_fleet"
    | "bond_syndicate"
    | "compliance_auditor"
    | "satellite_uplink"
    | "share_buyback"
    | "quantum_rng"
    | "datacenter_thermal"
    | "secondary_exchange"
    | "zk_govcloud"
    | "space_quantum_link"
    | "synthetic_ipo_auction"
    | "confidential_ai"
    | "orbital_datacenter"
    | "sovereign_fx_carry"
    | "neuromorphic_puf"
    | "fso_urban_mesh"
    | "carbon_credit_exchange"
    | "drone_defense"
    | "geothermal_datacenter"
    | "cat_bond_syndicate"
    | "subsea_sonar"
    | "mhd_cryo"
    | "sovereign_cds"
    | "haps_surveillance"
    | "fusion_tokamak"
    | "cbdc_liquidity"
    | "atmospheric_lidar"
    | "antimatter_trap"
    | "sovereign_wealth"
    | "space_solar_rectenna"
    | "quantum_cryptanalytic"
    | "carbon_negative_fuel"
    | "terahertz_stealth_radar"
    | "stellarator_hypergrid"
    | "programmable_carbon_repo"
    | "space_quantum_memory"
    | "geothermal_supercritical"
    | "sovereign_gold_tokenization"
    | "dark_fiber_soliton"
    | "magnetocaloric_cryo"
    | "sovereign_lithium_reserve"
    | "gravitational_gradient_radar"
    | "micro_hydro_pumped_storage"
    | "sovereign_helium3_depository"
    | "quantum_entangled_clock_network"
    | "subsea_co2_mineralization_grid"
    | "sovereign_neodymium_depository"
  >("cti");

  // Tab 1 States
  const [panopticonSummary, setPanopticonSummary] = useState<PanopticonSummary | null>(null);
  const [leaks, setLeaks] = useState<DarkWebLeak[]>([]);
  const [selectedDomainFilter, setSelectedDomainFilter] = useState<string>("ALL");
  const [synthesizingLeakId, setSynthesizingLeakId] = useState<string | null>(null);
  const [synthesisResult, setSynthesisResult] = useState<Record<string, string> | null>(null);

  // Tab 2: Sinkhole States
  const [sinkholeSummary, setSinkholeSummary] = useState<SinkholeSummary | null>(null);
  const [campaigns, setCampaigns] = useState<SinkholeCampaign[]>([]);
  const [actors, setActors] = useState<DeMaskedActor[]>([]);
  const [selectedSinkholeDomain, setSelectedSinkholeDomain] = useState<string>("ALL");
  const [interceptingCampaignId, setInterceptingCampaignId] = useState<string | null>(null);
  const [interceptResult, setInterceptResult] = useState<Record<string, unknown> | null>(null);
  const [deployingBait, setDeployingBait] = useState<boolean>(false);
  const [deployedBaitResult, setDeployedBaitResult] = useState<Record<string, unknown> | null>(null);

  // Tab 3: Link Graph States
  const [graphTopology, setGraphTopology] = useState<GraphTopology | null>(null);
  const [graphMetrics, setGraphMetrics] = useState<GraphMetrics | null>(null);
  const [selectedGraphActor, setSelectedGraphActor] = useState<string>("ALL");
  const [severingEdgeId, setSeveringEdgeId] = useState<string | null>(null);
  const [severResult, setSeverResult] = useState<Record<string, unknown> | null>(null);

  // Tab 4: BGP States
  const [bgpStatus, setBgpStatus] = useState<BgpStatusResponse | null>(null);
  const [failingOverPopId, setFailingOverPopId] = useState<string | null>(null);
  const [failoverNotification, setFailoverNotification] = useState<string | null>(null);

  // Tab 5: Term Sheet States
  const [termSheetData, setTermSheetData] = useState<TermSheetResponse | null>(null);
  const [executingTermSheet, setExecutingTermSheet] = useState<boolean>(false);
  const [executionReceipt, setExecutionReceipt] = useState<Record<string, unknown> | null>(null);

  // Tab 3: Stix & Taxii States
  const [stixBundle, setStixBundle] = useState<StixBundle | null>(null);
  const [exportingStix, setExportingStix] = useState<boolean>(false);
  const [broadcastingStix, setBroadcastingStix] = useState<boolean>(false);
  const [broadcastResult, setBroadcastResult] = useState<StixBroadcastResult | null>(null);

  // Tab 4: Disaster Drill States
  const [drillStatus, setDrillStatus] = useState<DisasterDrillStatus | null>(null);
  const [launchingDrill, setLaunchingDrill] = useState<boolean>(false);
  const [recoveringDrill, setRecoveringDrill] = useState<boolean>(false);
  const [drillResult, setDrillResult] = useState<Record<string, unknown> | null>(null);

  // Tab 5: Wire Settlement States
  const [settlementStatus, setSettlementStatus] = useState<SettlementStatus | null>(null);
  const [processingWires, setProcessingWires] = useState<boolean>(false);
  const [lockingLedger, setLockingLedger] = useState<boolean>(false);
  const [wireResult, setWireResult] = useState<Record<string, unknown> | null>(null);
  const [ledgerResult, setLedgerResult] = useState<Record<string, unknown> | null>(null);

  // Tab 6: Red Team States
  const [redteamScenarios, setRedteamScenarios] = useState<RedTeamScenario[]>([]);
  const [redteamMetrics, setRedteamMetrics] = useState<RedTeamMetrics | null>(null);
  const [launchingScenarioId, setLaunchingScenarioId] = useState<string | null>(null);
  const [launchingAllRedteam, setLaunchingAllRedteam] = useState<boolean>(false);
  const [redteamDrillResult, setRedteamDrillResult] = useState<RedTeamDrillResult | null>(null);

  // Tab 7: SOC Incident Escalation States
  const [socIncidents, setSocIncidents] = useState<SocIncident[]>([]);
  const [socMetrics, setSocMetrics] = useState<SocMetrics | null>(null);
  const [triggeringSocIncident, setTriggeringSocIncident] = useState<boolean>(false);
  const [triggeredSocIncidentResult, setTriggeredSocIncidentResult] = useState<SocIncident | null>(null);
  const [viewingReportId, setViewingReportId] = useState<string | null>(null);
  const [activeReport, setActiveReport] = useState<SocIrReport | null>(null);
  const [loadingReport, setLoadingReport] = useState<boolean>(false);

  // Tab 8: Synthetic Traffic States
  const [trafficProfiles, setTrafficProfiles] = useState<TrafficProfile[]>([]);
  const [trafficTelemetry, setTrafficTelemetry] = useState<TrafficTelemetry | null>(null);
  const [selectedProfileId, setSelectedProfileId] = useState<string>("SYN_FLOOD_VOLUMETRIC");
  const [startingStressTest, setStartingStressTest] = useState<boolean>(false);
  const [stoppingStressTest, setStoppingStressTest] = useState<boolean>(false);
  const [trafficRunResult, setTrafficRunResult] = useState<TrafficRunResult | null>(null);

  // Tab 9: LP Data Room States
  const [dataRoomSummary, setDataRoomSummary] = useState<LpDataRoomSummary | null>(null);
  const [dataRoomCertificates, setDataRoomCertificates] = useState<LpAuditCertificate[]>([]);
  const [generatingDossier, setGeneratingDossier] = useState<boolean>(false);
  const [auditDossier, setAuditDossier] = useState<LpAuditDossier | null>(null);

  // Tab 10: BGP Geo Diverter States
  const [bgpTransits, setBgpTransits] = useState<BgpTransit[]>([]);
  const [diverterStatus, setDiverterStatus] = useState<BgpDiverterStatus | null>(null);
  const [divertingTransitId, setDivertingTransitId] = useState<string | null>(null);
  const [restoringTransitId, setRestoringTransitId] = useState<string | null>(null);
  const [divertNotification, setDivertNotification] = useState<string | null>(null);

  // Tab 11: Quarterly LP Report States
  const [quarterlyKpis, setQuarterlyKpis] = useState<QuarterlyKpis | null>(null);
  const [latestReportLetter, setLatestReportLetter] = useState<QuarterlyReportLetter | null>(null);
  const [generatingQuarterlyReport, setGeneratingQuarterlyReport] = useState<boolean>(false);

  // Tab 12: Hardware Enclave Attestation States
  const [enclaveNodes, setEnclaveNodes] = useState<EnclaveNode[]>([]);
  const [enclaveMetrics, setEnclaveMetrics] = useState<EnclaveMetrics | null>(null);
  const [attestingNodeId, setAttestingNodeId] = useState<string | null>(null);
  const [attestationReceipt, setAttestationReceipt] = useState<EnclaveReceipt | null>(null);

  // Tab 13: SOC 2 Type II Auditor Observation Room States
  const [soc2Summary, setSoc2Summary] = useState<Soc2AuditorSummary | null>(null);
  const [soc2Controls, setSoc2Controls] = useState<Soc2Control[]>([]);
  const [soc2Evidence, setSoc2Evidence] = useState<Soc2EvidenceItem[]>([]);
  const [soc2Attestation, setSoc2Attestation] = useState<Soc2AttestationCertificate | null>(null);
  const [issuingAttestation, setIssuingAttestation] = useState<boolean>(false);

  // Tab 14: Post-Quantum Lattice Key Exchange States
  const [pqcPops, setPqcPops] = useState<PqcPopNode[]>([]);
  const [pqcMetrics, setPqcMetrics] = useState<PqcMetrics | null>(null);
  const [rotatingPopId, setRotatingPopId] = useState<string | null>(null);
  const [pqcRotationReceipt, setPqcRotationReceipt] = useState<PqcRotationReceipt | null>(null);

  // Tab 15: RPKI ROA BGP Route Hijack Guard States
  const [rpkiAnnouncements, setRpkiAnnouncements] = useState<RpkiAnnouncement[]>([]);
  const [rpkiMetrics, setRpkiMetrics] = useState<RpkiMetrics | null>(null);
  const [blackholingId, setBlackholingId] = useState<string | null>(null);
  const [rpkiMitigationReceipt, setRpkiMitigationReceipt] = useState<RpkiBlackholeReceipt | null>(null);

  // Tab 16: Edge AI WAF & AST Defense States
  const [wafRules, setWafRules] = useState<EdgeWafRule[]>([]);
  const [wafMetrics, setWafMetrics] = useState<EdgeWafMetrics | null>(null);
  const [fuzzingPayloadType, setFuzzingPayloadType] = useState<string | null>(null);
  const [wafFuzzReceipt, setWafFuzzReceipt] = useState<EdgeWafFuzzReceipt | null>(null);

  // Tab 17: Sovereign HSM Remote Quorum States
  const [hsmNodes, setHsmNodes] = useState<SovereignHsmNode[]>([]);
  const [hsmMetrics, setHsmMetrics] = useState<SovereignHsmMetrics | null>(null);
  const [zeroizing, setZeroizing] = useState<boolean>(false);
  const [hsmWipeReceipt, setHsmWipeReceipt] = useState<SovereignHsmWipeReceipt | null>(null);

  // Tab 18: ESOP Liquidity & 409A Portal States
  const [esopGrants, setEsopGrants] = useState<EsopGrant[]>([]);
  const [esopMetrics, setEsopMetrics] = useState<EsopMetrics | null>(null);
  const [exercisingGrantId, setExercisingGrantId] = useState<string | null>(null);
  const [esopExerciseReceipt, setEsopExerciseReceipt] = useState<EsopExerciseReceipt | null>(null);

  // Tab 19: eBPF Zero-Trust Microsegmentation States
  const [ebpfWorkloads, setEbpfWorkloads] = useState<EbpfWorkload[]>([]);
  const [ebpfMetrics, setEbpfMetrics] = useState<EbpfMeshMetrics | null>(null);
  const [isolatingPodId, setIsolatingPodId] = useState<string | null>(null);
  const [ebpfIsolationReceipt, setEbpfIsolationReceipt] = useState<EbpfIsolationReceipt | null>(null);

  // Tab 20: Global DB Shard Quorum & Chaos Evacuation States
  const [dbNodes, setDbNodes] = useState<DbQuorumNode[]>([]);
  const [dbMetrics, setDbMetrics] = useState<DbQuorumMetrics | null>(null);
  const [evacuatingRegion, setEvacuatingRegion] = useState<boolean>(false);
  const [dbEvacuationReceipt, setDbEvacuationReceipt] = useState<DbEvacuationReceipt | null>(null);

  // Tab 21: Series B Expansion & SEC S-1 Treasury States
  const [seriesBOverview, setSeriesBOverview] = useState<SeriesBOverview | null>(null);
  const [seriesBTreasury, setSeriesBTreasury] = useState<SeriesBTreasury | null>(null);
  const [generatingProspectus, setGeneratingProspectus] = useState<boolean>(false);
  const [seriesBS1Receipt, setSeriesBS1Receipt] = useState<SeriesBS1Receipt | null>(null);

  // Tab 22: AI DSPM & Real-Time PII/Secret Shadow Leak Firewall States
  const [dspmMetrics, setDspmMetrics] = useState<DspmMetrics | null>(null);
  const [dspmFindings, setDspmFindings] = useState<DspmFinding[]>([]);
  const [sanitizingSource, setSanitizingSource] = useState<boolean>(false);
  const [dspmReceipt, setDspmReceipt] = useState<DspmSanitizeReceipt | null>(null);

  // Tab 23: Multi-Cloud GPU/CPU FinOps Cost Governor & Fluid Optimizer States
  const [finopsTelemetry, setFinopsTelemetry] = useState<FinopsTelemetry | null>(null);
  const [finopsWorkloads, setFinopsWorkloads] = useState<FinopsWorkload[]>([]);
  const [optimizingWorkloadId, setOptimizingWorkloadId] = useState<string | null>(null);
  const [finopsReceipt, setFinopsReceipt] = useState<FinopsOptimizationReceipt | null>(null);

  // Tab 24: Strategic M&A Due Diligence VDR & Confidential Clean-Room States
  const [mnaOverview, setMnaOverview] = useState<MnaOverview | null>(null);
  const [mnaAcquirers, setMnaAcquirers] = useState<MnaAcquirer[]>([]);
  const [sealingCleanroom, setSealingCleanroom] = useState<boolean>(false);
  const [mnaReceipt, setMnaReceipt] = useState<MnaCleanroomReceipt | null>(null);

  // Tab 25: Autonomous Continuous LLM Jailbreak & Red-Team Swarm States
  const [swarmRedteamMetrics, setSwarmRedteamMetrics] = useState<AutonomousRedteamMetrics | null>(null);
  const [swarmRedteamCampaigns, setSwarmRedteamCampaigns] = useState<AutonomousRedteamCampaign[]>([]);
  const [launchingSwarmDrill, setLaunchingSwarmDrill] = useState<boolean>(false);
  const [swarmRedteamReceipt, setSwarmRedteamReceipt] = useState<AutonomousRedteamDrillReceipt | null>(null);

  // Tab 26: Global Multi-Cloud Overlay WAN SDN & BGP Peering Mesh States
  const [wanTelemetry, setWanTelemetry] = useState<MulticloudWanTelemetry | null>(null);
  const [wanRoutes, setWanRoutes] = useState<MulticloudWanRoute[]>([]);
  const [optimizingWan, setOptimizingWan] = useState<boolean>(false);
  const [wanReceipt, setWanReceipt] = useState<MulticloudWanOptimizationReceipt | null>(null);

  // Tab 27: Algorithmic Dividend Pool & Cap Table Liquidity States
  const [dividendPool, setDividendPool] = useState<AlgorithmicDividendPool | null>(null);
  const [dividendBeneficiaries, setDividendBeneficiaries] = useState<AlgorithmicDividendBeneficiary[]>([]);
  const [disbursingDividend, setDisbursingDividend] = useState<boolean>(false);
  const [dividendReceipt, setDividendReceipt] = useState<AlgorithmicDividendReceipt | null>(null);

  // Tab 28: Autonomous Continuous Post-Quantum Firmware Attestation States
  const [firmwareMetrics, setFirmwareMetrics] = useState<FirmwareRotMetrics | null>(null);
  const [firmwareEnclaves, setFirmwareEnclaves] = useState<FirmwareRotEnclave[]>([]);
  const [attestingFirmwareNode, setAttestingFirmwareNode] = useState<boolean>(false);
  const [firmwareReceipt, setFirmwareReceipt] = useState<FirmwareRotAttestationReceipt | null>(null);

  // Tab 29: Dynamic Multi-Cloud Kubernetes Anycast Ingress & Fleet Balancer States
  const [fleetTelemetry, setFleetTelemetry] = useState<K8sFleetTelemetry | null>(null);
  const [fleetClusters, setFleetClusters] = useState<K8sFleetCluster[]>([]);
  const [rebalancingFleet, setRebalancingFleet] = useState<boolean>(false);
  const [fleetReceipt, setFleetReceipt] = useState<K8sFleetRebalanceReceipt | null>(null);

  // Tab 30: Decentralized Sovereign Enterprise Bond Syndicate States
  const [bondPortfolio, setBondPortfolio] = useState<SovereignBondPortfolio | null>(null);
  const [bondTranches, setBondTranches] = useState<SovereignBondTranche[]>([]);
  const [issuingBond, setIssuingBond] = useState<boolean>(false);
  const [bondReceipt, setBondReceipt] = useState<SovereignBondIssuanceReceipt | null>(null);

  // Tab 31: Continuous SOC 2, ISO 27001 & FedRAMP Automated Evidence Auditor States
  const [compliancePosture, setCompliancePosture] = useState<ContinuousCompliancePosture | null>(null);
  const [complianceFrameworks, setComplianceFrameworks] = useState<ContinuousComplianceFramework[]>([]);
  const [collectingEvidence, setCollectingEvidence] = useState<boolean>(false);
  const [complianceReceipt, setComplianceReceipt] = useState<ContinuousComplianceReceipt | null>(null);

  // Tab 32: LEO Satellite Interconnect & Direct-to-Cell Sovereign Uplink States
  const [satelliteTelemetry, setSatelliteTelemetry] = useState<LeoSatelliteTelemetry | null>(null);
  const [satelliteConstellations, setSatelliteConstellations] = useState<LeoSatelliteConstellation[]>([]);
  const [switchingUplink, setSwitchingUplink] = useState<boolean>(false);
  const [satelliteReceipt, setSatelliteReceipt] = useState<LeoSatelliteSwitchReceipt | null>(null);

  // Tab 33: Programmatic Share Buyback & Capital Return States
  const [buybackSummary, setBuybackSummary] = useState<ShareBuybackSummary | null>(null);
  const [buybackOrders, setBuybackOrders] = useState<ShareBuybackOrder[]>([]);
  const [executingBuyback, setExecutingBuyback] = useState<boolean>(false);
  const [buybackReceipt, setBuybackReceipt] = useState<ShareBuybackReceipt | null>(null);

  // Tab 34: Quantum Hardware RNG & Entropy Pool Sentinel States
  const [quantumEntropy, setQuantumEntropy] = useState<QuantumRngPosture | null>(null);
  const [quantumDevices, setQuantumDevices] = useState<QuantumRngDevice[]>([]);
  const [reseedingPool, setReseedingPool] = useState<boolean>(false);
  const [quantumReceipt, setQuantumReceipt] = useState<QuantumRngReceipt | null>(null);

  // Tab 35: Subsea & Immersion-Cooled Datacenter Thermal Governor States
  const [thermalTelemetry, setThermalTelemetry] = useState<DatacenterThermalTelemetry | null>(null);
  const [immersionPods, setImmersionPods] = useState<ImmersionPod[]>([]);
  const [optimizingCooling, setOptimizingCooling] = useState<boolean>(false);
  const [coolingReceipt, setCoolingReceipt] = useState<DatacenterCoolingReceipt | null>(null);

  // Tab 36: Institutional ATS Dark Pool Secondary Crossing States
  const [exchangeMarket, setExchangeMarket] = useState<SecondaryExchangeMarketSummary | null>(null);
  const [exchangeOrders, setExchangeOrders] = useState<SecondaryExchangeOrder[]>([]);
  const [executingCross, setExecutingCross] = useState<boolean>(false);
  const [exchangeReceipt, setExchangeReceipt] = useState<SecondaryExchangeReceipt | null>(null);

  // Tab 37: FedRAMP High ZK GovCloud Attestation Gateway States
  const [govcloudPosture, setGovcloudPosture] = useState<ZkGovCloudPosture | null>(null);
  const [govcloudControls, setGovcloudControls] = useState<ZkGovCloudControl[]>([]);
  const [generatingProof, setGeneratingProof] = useState<boolean>(false);
  const [govcloudReceipt, setGovcloudReceipt] = useState<ZkGovCloudReceipt | null>(null);

  // Tab 38: Deep-Space Optical Laser Mesh & Entanglement QKD States
  const [spaceQuantumTelemetry, setSpaceQuantumTelemetry] = useState<SpaceQuantumTelemetry | null>(null);
  const [spaceGroundStations, setSpaceGroundStations] = useState<SpaceQuantumGroundStation[]>([]);
  const [aligningLaser, setAligningLaser] = useState<boolean>(false);
  const [spaceAlignmentReceipt, setSpaceAlignmentReceipt] = useState<SpaceQuantumAlignmentReceipt | null>(null);

  // Tab 39: Synthetic IPO Dutch Auction & Greenshoe Engine States
  const [ipoMarket, setIpoMarket] = useState<SyntheticIpoMarketSummary | null>(null);
  const [ipoBids, setIpoBids] = useState<SyntheticIpoBid[]>([]);
  const [clearingIpo, setClearingIpo] = useState<boolean>(false);
  const [ipoReceipt, setIpoReceipt] = useState<SyntheticIpoReceipt | null>(null);

  // Tab 40: NVIDIA H100 Confidential AI Enclave & Sovereign MPC Guard States
  const [confidentialAiPosture, setConfidentialAiPosture] = useState<ConfidentialAiPosture | null>(null);
  const [confidentialClusters, setConfidentialClusters] = useState<ConfidentialAiCluster[]>([]);
  const [attestingAiEnclave, setAttestingAiEnclave] = useState<boolean>(false);
  const [confidentialAiReceipt, setConfidentialAiReceipt] = useState<ConfidentialAiReceipt | null>(null);

  // Tab 41: Sun-Synchronous Polar Orbit Datacenter Mesh States
  const [orbitalTelemetry, setOrbitalTelemetry] = useState<OrbitalDatacenterTelemetry | null>(null);
  const [orbitalNodes, setOrbitalNodes] = useState<OrbitalDatacenterNode[]>([]);
  const [dispatchingOrbitalJob, setDispatchingOrbitalJob] = useState<boolean>(false);
  const [orbitalReceipt, setOrbitalReceipt] = useState<OrbitalDatacenterReceipt | null>(null);

  // Tab 42: Sovereign Wealth FX Arbitrage & Carry Syndicate States
  const [sovereignFxSummary, setSovereignFxSummary] = useState<SovereignFxPoolSummary | null>(null);
  const [sovereignFxPositions, setSovereignFxPositions] = useState<SovereignFxPosition[]>([]);
  const [rebalancingFx, setRebalancingFx] = useState<boolean>(false);
  const [sovereignFxReceipt, setSovereignFxReceipt] = useState<SovereignFxReceipt | null>(null);

  // Tab 43: Neuromorphic PUF Sentinel States
  const [pufPosture, setPufPosture] = useState<NeuromorphicPufPosture | null>(null);
  const [pufDevices, setPufDevices] = useState<NeuromorphicPufDevice[]>([]);
  const [challengingPufDevice, setChallengingPufDevice] = useState<boolean>(false);
  const [pufReceipt, setPufReceipt] = useState<NeuromorphicPufReceipt | null>(null);

  // Tab 44: FSO Urban Mesh States
  const [fsoTelemetry, setFsoTelemetry] = useState<FsoUrbanMeshTelemetry | null>(null);
  const [fsoLinks, setFsoLinks] = useState<FsoUrbanMeshLink[]>([]);
  const [calibratingFsoOptics, setCalibratingFsoOptics] = useState<boolean>(false);
  const [fsoReceipt, setFsoReceipt] = useState<FsoUrbanMeshReceipt | null>(null);

  // Tab 45: Carbon Credit Exchange States
  const [carbonSummary, setCarbonSummary] = useState<CarbonCreditPoolSummary | null>(null);
  const [carbonTranches, setCarbonTranches] = useState<CarbonCreditTranche[]>([]);
  const [retiringCarbonCredits, setRetiringCarbonCredits] = useState<boolean>(false);
  const [carbonReceipt, setCarbonReceipt] = useState<CarbonCreditReceipt | null>(null);

  // Tab 46: Drone Defense Grid States
  const [dronePosture, setDronePosture] = useState<DroneDefensePosture | null>(null);
  const [dronePerimeters, setDronePerimeters] = useState<DroneDefensePerimeter[]>([]);
  const [neutralizingDrone, setNeutralizingDrone] = useState<boolean>(false);
  const [droneReceipt, setDroneReceipt] = useState<DroneDefenseReceipt | null>(null);

  // Tab 47: Geothermal Datacenter States
  const [geothermalTelemetry, setGeothermalTelemetry] = useState<GeothermalTelemetry | null>(null);
  const [geothermalBoreholes, setGeothermalBoreholes] = useState<GeothermalBorehole[]>([]);
  const [modulatingReactor, setModulatingReactor] = useState<boolean>(false);
  const [geothermalReceipt, setGeothermalReceipt] = useState<GeothermalReceipt | null>(null);

  // Tab 48: Cat Bond Syndicate States
  const [catBondSummary, setCatBondSummary] = useState<CatBondSummary | null>(null);
  const [catBonds, setCatBonds] = useState<CatBond[]>([]);
  const [triggeringParametric, setTriggeringParametric] = useState<boolean>(false);
  const [catBondReceipt, setCatBondReceipt] = useState<CatBondReceipt | null>(null);

  // Tab 49: Subsea Sonar Grid States
  const [subseaPosture, setSubseaPosture] = useState<SubseaSonarPosture | null>(null);
  const [subseaCables, setSubseaCables] = useState<SubseaCable[]>([]);
  const [neutralizingSubsea, setNeutralizingSubsea] = useState<boolean>(false);
  const [subseaReceipt, setSubseaReceipt] = useState<SubseaSonarReceipt | null>(null);

  // Tab 50: MHD Cryo Datacenter States
  const [mhdTelemetry, setMhdTelemetry] = useState<MhdCryoTelemetry | null>(null);
  const [mhdPods, setMhdPods] = useState<MhdAbyssalPod[]>([]);
  const [modulatingMhd, setModulatingMhd] = useState<boolean>(false);
  const [mhdReceipt, setMhdReceipt] = useState<MhdPumpReceipt | null>(null);

  // Tab 51: Sovereign CDS Clearing States
  const [cdsSummary, setCdsSummary] = useState<SovereignCdsSummary | null>(null);
  const [cdsSwaps, setCdsSwaps] = useState<SovereignCdsSwap[]>([]);
  const [rebalancingCds, setRebalancingCds] = useState<boolean>(false);
  const [cdsReceipt, setCdsReceipt] = useState<SovereignCdsReceipt | null>(null);

  // Tab 52: HAPS Surveillance States
  const [hapsPosture, setHapsPosture] = useState<HapsSurveillancePosture | null>(null);
  const [hapsPlatforms, setHapsPlatforms] = useState<HapsPlatform[]>([]);
  const [taskingHaps, setTaskingHaps] = useState<boolean>(false);
  const [hapsReceipt, setHapsReceipt] = useState<HapsTaskReceipt | null>(null);

  // Tab 53: Fusion Tokamak States
  const [fusionTelemetry, setFusionTelemetry] = useState<FusionTokamakTelemetry | null>(null);
  const [fusionReactors, setFusionReactors] = useState<FusionTokamakReactor[]>([]);
  const [modulatingFusion, setModulatingFusion] = useState<boolean>(false);
  const [fusionReceipt, setFusionReceipt] = useState<FusionTokamakReceipt | null>(null);

  // Tab 54: CBDC Liquidity States
  const [cbdcSummary, setCbdcSummary] = useState<CbdcLiquiditySummary | null>(null);
  const [cbdcCorridors, setCbdcCorridors] = useState<CbdcCorridor[]>([]);
  const [settlingCbdc, setSettlingCbdc] = useState<boolean>(false);
  const [cbdcReceipt, setCbdcReceipt] = useState<CbdcTransferReceipt | null>(null);

  // Tab 55: Atmospheric Lidar States
  const [lidarPosture, setLidarPosture] = useState<LidarPosture | null>(null);
  const [lidarStations, setLidarStations] = useState<LidarStation[]>([]);
  const [compensatingLidar, setCompensatingLidar] = useState<boolean>(false);
  const [lidarReceipt, setLidarReceipt] = useState<LidarCompensationReceipt | null>(null);

  // Tab 56: Antimatter Trap States
  const [antimatterTelemetry, setAntimatterTelemetry] = useState<AntimatterTelemetry | null>(null);
  const [antimatterTraps, setAntimatterTraps] = useState<AntimatterTrap[]>([]);
  const [pulsingAntimatter, setPulsingAntimatter] = useState<boolean>(false);
  const [antimatterReceipt, setAntimatterReceipt] = useState<AntimatterPulseReceipt | null>(null);

  // Tab 57: Sovereign Wealth States
  const [swfSummary, setSwfSummary] = useState<SwfSummary | null>(null);
  const [swfAllocations, setSwfAllocations] = useState<SwfAllocation[]>([]);
  const [rebalancingSwf, setRebalancingSwf] = useState<boolean>(false);
  const [swfReceipt, setSwfReceipt] = useState<SwfRebalanceReceipt | null>(null);

  // Tab 58: Space Solar Rectenna States
  const [spaceSolarTelemetry, setSpaceSolarTelemetry] = useState<SpaceSolarTelemetry | null>(null);
  const [rectennaArrays, setRectennaArrays] = useState<RectennaArray[]>([]);
  const [steeringRectenna, setSteeringRectenna] = useState<boolean>(false);
  const [rectennaReceipt, setRectennaReceipt] = useState<RectennaSteerReceipt | null>(null);

  // Tab 59: Quantum Cryptanalytic States
  const [pqcPosture, setPqcPosture] = useState<PqcPosture | null>(null);
  const [pqcAlgorithms, setPqcAlgorithms] = useState<PqcAlgorithm[]>([]);
  const [reratchetingPqc, setReratchetingPqc] = useState<boolean>(false);
  const [pqcReceipt, setPqcReceipt] = useState<PqcReratchetReceipt | null>(null);

  // Tab 60: Carbon Negative Fuel States
  const [synFuelSummary, setSynFuelSummary] = useState<SynFuelSummary | null>(null);
  const [synFuelRefineries, setSynFuelRefineries] = useState<SynFuelRefinery[]>([]);
  const [settlingFuel, setSettlingFuel] = useState<boolean>(false);
  const [synFuelReceipt, setSynFuelReceipt] = useState<SynFuelReceipt | null>(null);

  // Tab 61: Terahertz Stealth Radar States
  const [thzPosture, setThzPosture] = useState<TerahertzPosture | null>(null);
  const [thzApertures, setThzApertures] = useState<RadarAperture[]>([]);
  const [scanningThz, setScanningThz] = useState<boolean>(false);
  const [thzReceipt, setThzReceipt] = useState<TerahertzScanReceipt | null>(null);

  // Tab 62: Stellarator HyperGrid States
  const [stellaratorTelemetry, setStellaratorTelemetry] = useState<StellaratorTelemetry | null>(null);
  const [modularCoils, setModularCoils] = useState<ModularCoil[]>([]);
  const [modulatingStellarator, setModulatingStellarator] = useState<boolean>(false);
  const [stellaratorReceipt, setStellaratorReceipt] = useState<StellaratorReceipt | null>(null);

  // Tab 63: Programmable Carbon Repo States
  const [carbonRepoSummary, setCarbonRepoSummary] = useState<CarbonRepoSummary | null>(null);
  const [repoFacilities, setRepoFacilities] = useState<RepoFacility[]>([]);
  const [executingRepo, setExecutingRepo] = useState<boolean>(false);
  const [repoReceipt, setRepoReceipt] = useState<CarbonRepoReceipt | null>(null);

  // Tab 64: Space Quantum Memory States
  const [sqmPosture, setSqmPosture] = useState<SpaceQuantumMemoryPosture | null>(null);
  const [sqmNodes, setSqmNodes] = useState<QuantumMemoryNode[]>([]);
  const [bufferingKeys, setBufferingKeys] = useState<boolean>(false);
  const [sqmReceipt, setSqmReceipt] = useState<SpaceQuantumMemoryReceipt | null>(null);

  // Tab 65: Geothermal Supercritical States
  const [geoSuperTelemetry, setGeoSuperTelemetry] = useState<GeothermalSupercriticalTelemetry | null>(null);
  const [geoSuperWells, setGeoSuperWells] = useState<SupercriticalWell[]>([]);
  const [modulatingTurbine, setModulatingTurbine] = useState<boolean>(false);
  const [geoSuperReceipt, setGeoSuperReceipt] = useState<GeothermalSupercriticalReceipt | null>(null);

  // Tab 66: Sovereign Gold Tokenization States
  const [goldSummary, setGoldSummary] = useState<SovereignGoldSummary | null>(null);
  const [goldVaults, setGoldVaults] = useState<GoldVault[]>([]);
  const [settlingGoldDvp, setSettlingGoldDvp] = useState<boolean>(false);
  const [goldReceipt, setGoldReceipt] = useState<GoldDvpReceipt | null>(null);

  // Tab 67: Dark Fiber Soliton States
  const [solitonPosture, setSolitonPosture] = useState<DarkFiberSolitonPosture | null>(null);
  const [solitonCables, setSolitonCables] = useState<SolitonCable[]>([]);
  const [recalibratingSoliton, setRecalibratingSoliton] = useState<boolean>(false);
  const [solitonReceipt, setSolitonReceipt] = useState<DarkFiberSolitonReceipt | null>(null);

  // Tab 68: Magnetocaloric Cryo States
  const [cryoTelemetry, setCryoTelemetry] = useState<MagnetocaloricCryoTelemetry | null>(null);
  const [cadrStages, setCadrStages] = useState<CadrStage[]>([]);
  const [demagnetizingCryo, setDemagnetizingCryo] = useState<boolean>(false);
  const [cryoReceipt, setCryoReceipt] = useState<MagnetocaloricCryoReceipt | null>(null);

  // Tab 69: Sovereign Lithium Reserve States
  const [lithiumSummary, setLithiumSummary] = useState<SovereignLithiumSummary | null>(null);
  const [lithiumDepots, setLithiumDepots] = useState<LithiumDepot[]>([]);
  const [executingLithiumSwap, setExecutingLithiumSwap] = useState<boolean>(false);
  const [lithiumReceipt, setLithiumReceipt] = useState<SovereignLithiumReceipt | null>(null);

  // Tab 70: Gravitational Gradient Radar States
  const [gravRadarPosture, setGravRadarPosture] = useState<GravitationalRadarPosture | null>(null);
  const [gravApertures, setGravApertures] = useState<GravAperture[]>([]);
  const [sweepingGravAirspace, setSweepingGravAirspace] = useState<boolean>(false);
  const [gravRadarReceipt, setGravRadarReceipt] = useState<GravRadarReceipt | null>(null);

  // Tab 71: Micro Hydro Pumped Storage States
  const [hydroTelemetry, setHydroTelemetry] = useState<MicroHydroTelemetry | null>(null);
  const [hydroFacilities, setHydroFacilities] = useState<PhesCavern[]>([]);
  const [dispatchingHydroPower, setDispatchingHydroPower] = useState<boolean>(false);
  const [hydroReceipt, setHydroReceipt] = useState<MicroHydroReceipt | null>(null);

  // Tab 72: Sovereign Helium-3 Depository States
  const [he3Summary, setHe3Summary] = useState<Helium3DepositorySummary | null>(null);
  const [he3Vaults, setHe3Vaults] = useState<Helium3Vault[]>([]);
  const [settlingHe3Forward, setSettlingHe3Forward] = useState<boolean>(false);
  const [he3Receipt, setHe3Receipt] = useState<Helium3ClearingReceipt | null>(null);

  // Tab 73: Quantum Entangled Clock States
  const [clockPosture, setClockPosture] = useState<QuantumClockPosture | null>(null);
  const [clockNodes, setClockNodes] = useState<OpticalClockNode[]>([]);
  const [syncingClockMesh, setSyncingClockMesh] = useState<boolean>(false);
  const [clockReceipt, setClockReceipt] = useState<QuantumClockReceipt | null>(null);

  // Tab 74: Subsea CO2 Mineralization States
  const [co2Telemetry, setCo2Telemetry] = useState<SubseaCo2Telemetry | null>(null);
  const [co2Wells, setCo2Wells] = useState<BasaltWell[]>([]);
  const [injectingCo2, setInjectingCo2] = useState<boolean>(false);
  const [co2Receipt, setCo2Receipt] = useState<SubseaCo2Receipt | null>(null);

  // Tab 75: Sovereign Neodymium Depository States
  const [neodymiumSummary, setNeodymiumSummary] = useState<NeodymiumDepositorySummary | null>(null);
  const [neodymiumVaults, setNeodymiumVaults] = useState<NeodymiumVault[]>([]);
  const [settlingNeodymiumOfftake, setSettlingNeodymiumOfftake] = useState<boolean>(false);
  const [neodymiumReceipt, setNeodymiumReceipt] = useState<NeodymiumOfftakeReceipt | null>(null);


  // Global Loading State
  const [loading, setLoading] = useState<boolean>(true);

  const fetchPanopticon = async () => {
    try {
      const [sumRes, leaksRes] = await Promise.all([
        fetch("/api/intelligence/panopticon/summary"),
        fetch("/api/intelligence/panopticon/leaks"),
      ]);
      if (sumRes.ok) {
        const sumData: PanopticonSummary = await sumRes.json();
        setPanopticonSummary(sumData);
      }
      if (leaksRes.ok) {
        const leaksData: DarkWebLeak[] = await leaksRes.json();
        setLeaks(leaksData);
      }
    } catch (err) {
      console.error("Failed to load Panopticon CTI data:", err);
    }
  };

  const fetchSinkhole = async () => {
    try {
      const [sumRes, campRes, actRes] = await Promise.all([
        fetch("/api/intelligence/sinkhole/summary"),
        fetch("/api/intelligence/sinkhole/campaigns"),
        fetch("/api/intelligence/sinkhole/actors"),
      ]);
      if (sumRes.ok) {
        const sumData: SinkholeSummary = await sumRes.json();
        setSinkholeSummary(sumData);
      }
      if (campRes.ok) {
        const campData: SinkholeCampaign[] = await campRes.json();
        setCampaigns(campData);
      }
      if (actRes.ok) {
        const actData: DeMaskedActor[] = await actRes.json();
        setActors(actData);
      }
    } catch (err) {
      console.error("Failed to load Sinkhole data:", err);
    }
  };

  const fetchGraph = async (actorFilter = "ALL") => {
    try {
      const query = actorFilter !== "ALL" ? `?actor=${encodeURIComponent(actorFilter)}` : "";
      const [topoRes, metRes] = await Promise.all([
        fetch(`/api/intelligence/link-graph/topology${query}`),
        fetch("/api/intelligence/link-graph/metrics"),
      ]);
      if (topoRes.ok) {
        const topoData: GraphTopology = await topoRes.json();
        setGraphTopology(topoData);
      }
      if (metRes.ok) {
        const metData: GraphMetrics = await metRes.json();
        setGraphMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load Link Graph data:", err);
    }
  };

  const fetchBgp = async () => {
    try {
      const res = await fetch("/api/infrastructure/bgp-failover/status");
      if (res.ok) {
        const data: BgpStatusResponse = await res.json();
        setBgpStatus(data);
      }
    } catch (err) {
      console.error("Failed to load BGP status:", err);
    }
  };

  const fetchTermSheet = async () => {
    try {
      const res = await fetch("/api/finance/term-sheet/model");
      if (res.ok) {
        const data: TermSheetResponse = await res.json();
        setTermSheetData(data);
      }
    } catch (err) {
      console.error("Failed to load Term Sheet data:", err);
    }
  };

  const fetchDisasterDrill = async () => {
    try {
      const res = await fetch("/api/infrastructure/disaster-drill/status");
      if (res.ok) {
        const data: DisasterDrillStatus = await res.json();
        setDrillStatus(data);
      }
    } catch (err) {
      console.error("Failed to load disaster drill status:", err);
    }
  };

  const fetchSettlement = async () => {
    try {
      const res = await fetch("/api/finance/settlement/status");
      if (res.ok) {
        const data: SettlementStatus = await res.json();
        setSettlementStatus(data);
      }
    } catch (err) {
      console.error("Failed to load settlement status:", err);
    }
  };

  const fetchStixBundle = async () => {
    try {
      const res = await fetch("/api/intelligence/stix/bundle");
      if (res.ok) {
        const data: StixBundle = await res.json();
        setStixBundle(data);
      }
    } catch (err) {
      console.error("Failed to load STIX bundle:", err);
    }
  };

  const fetchRedteam = async () => {
    try {
      const [scenRes, metRes] = await Promise.all([
        fetch("/api/simulation/redteam-pop/scenarios"),
        fetch("/api/simulation/redteam-pop/metrics"),
      ]);
      if (scenRes.ok) {
        const scenData = await scenRes.json();
        setRedteamScenarios(scenData.scenarios);
      }
      if (metRes.ok) {
        const metData = await metRes.json();
        setRedteamMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load red team scenarios:", err);
    }
  };

  const fetchSoc = async () => {
    try {
      const [incRes, metRes] = await Promise.all([
        fetch("/api/soc/escalation/incidents"),
        fetch("/api/soc/escalation/metrics"),
      ]);
      if (incRes.ok) {
        const incData: SocIncident[] = await incRes.json();
        setSocIncidents(incData);
      }
      if (metRes.ok) {
        const metData: SocMetrics = await metRes.json();
        setSocMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load SOC escalation data:", err);
    }
  };

  const fetchTraffic = async () => {
    try {
      const [profRes, telemRes] = await Promise.all([
        fetch("/api/simulation/traffic-generator/profiles"),
        fetch("/api/simulation/traffic-generator/telemetry"),
      ]);
      if (profRes.ok) {
        const profData: TrafficProfile[] = await profRes.json();
        setTrafficProfiles(profData);
      }
      if (telemRes.ok) {
        const telemData: TrafficTelemetry = await telemRes.json();
        setTrafficTelemetry(telemData);
      }
    } catch (err) {
      console.error("Failed to load synthetic traffic telemetry:", err);
    }
  };

  const fetchDataRoom = async () => {
    try {
      const [sumRes, certRes] = await Promise.all([
        fetch("/api/finance/investor-data-room/summary"),
        fetch("/api/finance/investor-data-room/certificates"),
      ]);
      if (sumRes.ok) {
        const sumData: LpDataRoomSummary = await sumRes.json();
        setDataRoomSummary(sumData);
      }
      if (certRes.ok) {
        const certData: LpAuditCertificate[] = await certRes.json();
        setDataRoomCertificates(certData);
      }
    } catch (err) {
      console.error("Failed to load LP data room:", err);
    }
  };

  const fetchDiverter = async () => {
    try {
      const [tranRes, statRes] = await Promise.all([
        fetch("/api/infrastructure/geo-diverter/transits"),
        fetch("/api/infrastructure/geo-diverter/status"),
      ]);
      if (tranRes.ok) {
        const tranData: BgpTransit[] = await tranRes.json();
        setBgpTransits(tranData);
      }
      if (statRes.ok) {
        const statData: BgpDiverterStatus = await statRes.json();
        setDiverterStatus(statData);
      }
    } catch (err) {
      console.error("Failed to load BGP diverter data:", err);
    }
  };

  const fetchQuarterlyReport = async () => {
    try {
      const [metRes, latRes] = await Promise.all([
        fetch("/api/finance/quarterly-report/metrics"),
        fetch("/api/finance/quarterly-report/latest"),
      ]);
      if (metRes.ok) {
        const metData: QuarterlyKpis = await metRes.json();
        setQuarterlyKpis(metData);
      }
      if (latRes.ok) {
        const latData: QuarterlyReportLetter = await latRes.json();
        setLatestReportLetter(latData);
      }
    } catch (err) {
      console.error("Failed to load quarterly report data:", err);
    }
  };

  const fetchEnclaves = async () => {
    try {
      const [nodeRes, metRes] = await Promise.all([
        fetch("/api/security/hardware-enclave/nodes"),
        fetch("/api/security/hardware-enclave/metrics"),
      ]);
      if (nodeRes.ok) {
        const nodeData: EnclaveNode[] = await nodeRes.json();
        setEnclaveNodes(nodeData);
      }
      if (metRes.ok) {
        const metData: EnclaveMetrics = await metRes.json();
        setEnclaveMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load hardware enclave data:", err);
    }
  };

  const fetchSoc2Auditor = async () => {
    try {
      const [sumRes, ctrlRes, evRes] = await Promise.all([
        fetch("/api/compliance/soc2-auditor/summary"),
        fetch("/api/compliance/soc2-auditor/controls"),
        fetch("/api/compliance/soc2-auditor/evidence-stream"),
      ]);
      if (sumRes.ok) {
        const sumData: Soc2AuditorSummary = await sumRes.json();
        setSoc2Summary(sumData);
      }
      if (ctrlRes.ok) {
        const ctrlData: Soc2Control[] = await ctrlRes.json();
        setSoc2Controls(ctrlData);
      }
      if (evRes.ok) {
        const evData: Soc2EvidenceItem[] = await evRes.json();
        setSoc2Evidence(evData);
      }
    } catch (err) {
      console.error("Failed to load SOC 2 auditor room data:", err);
    }
  };

  const fetchPqc = async () => {
    try {
      const [popsRes, metRes] = await Promise.all([
        fetch("/api/security/pqc-lattice/pops"),
        fetch("/api/security/pqc-lattice/metrics"),
      ]);
      if (popsRes.ok) {
        const popsData: PqcPopNode[] = await popsRes.json();
        setPqcPops(popsData);
      }
      if (metRes.ok) {
        const metData: PqcMetrics = await metRes.json();
        setPqcMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load PQC lattice data:", err);
    }
  };

  const fetchRpki = async () => {
    try {
      const [annRes, metRes] = await Promise.all([
        fetch("/api/infrastructure/rpki-roa/announcements"),
        fetch("/api/infrastructure/rpki-roa/metrics"),
      ]);
      if (annRes.ok) {
        const annData: RpkiAnnouncement[] = await annRes.json();
        setRpkiAnnouncements(annData);
      }
      if (metRes.ok) {
        const metData: RpkiMetrics = await metRes.json();
        setRpkiMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load RPKI ROA data:", err);
    }
  };

  const fetchWaf = async () => {
    try {
      const [rulesRes, metRes] = await Promise.all([
        fetch("/api/security/edge-waf/rules"),
        fetch("/api/security/edge-waf/metrics"),
      ]);
      if (rulesRes.ok) {
        const rulesData: EdgeWafRule[] = await rulesRes.json();
        setWafRules(rulesData);
      }
      if (metRes.ok) {
        const metData: EdgeWafMetrics = await metRes.json();
        setWafMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load Edge WAF data:", err);
    }
  };

  const fetchHsm = async () => {
    try {
      const [nodesRes, metRes] = await Promise.all([
        fetch("/api/security/sovereign-hsm/nodes"),
        fetch("/api/security/sovereign-hsm/metrics"),
      ]);
      if (nodesRes.ok) {
        const nodesData: SovereignHsmNode[] = await nodesRes.json();
        setHsmNodes(nodesData);
      }
      if (metRes.ok) {
        const metData: SovereignHsmMetrics = await metRes.json();
        setHsmMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load Sovereign HSM data:", err);
    }
  };

  const fetchEsop = async () => {
    try {
      const [grantsRes, metRes] = await Promise.all([
        fetch("/api/finance/esop-liquidity/grants"),
        fetch("/api/finance/esop-liquidity/metrics"),
      ]);
      if (grantsRes.ok) {
        const grantsData: EsopGrant[] = await grantsRes.json();
        setEsopGrants(grantsData);
      }
      if (metRes.ok) {
        const metData: EsopMetrics = await metRes.json();
        setEsopMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load ESOP liquidity data:", err);
    }
  };

  const fetchMesh = async () => {
    try {
      const [workloadsRes, metRes] = await Promise.all([
        fetch("/api/security/ebpf-mesh/workloads"),
        fetch("/api/security/ebpf-mesh/metrics"),
      ]);
      if (workloadsRes.ok) {
        const workloadsData: EbpfWorkload[] = await workloadsRes.json();
        setEbpfWorkloads(workloadsData);
      }
      if (metRes.ok) {
        const metData: EbpfMeshMetrics = await metRes.json();
        setEbpfMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load eBPF mesh data:", err);
    }
  };

  const fetchQuorum = async () => {
    try {
      const [nodesRes, metRes] = await Promise.all([
        fetch("/api/infrastructure/db-quorum/nodes"),
        fetch("/api/infrastructure/db-quorum/metrics"),
      ]);
      if (nodesRes.ok) {
        const nodesData: DbQuorumNode[] = await nodesRes.json();
        setDbNodes(nodesData);
      }
      if (metRes.ok) {
        const metData: DbQuorumMetrics = await metRes.json();
        setDbMetrics(metData);
      }
    } catch (err) {
      console.error("Failed to load DB quorum data:", err);
    }
  };

  const fetchSeriesB = async () => {
    try {
      const [ovRes, trRes] = await Promise.all([
        fetch("/api/finance/series-b-s1/overview"),
        fetch("/api/finance/series-b-s1/treasury"),
      ]);
      if (ovRes.ok) {
        const ovData: SeriesBOverview = await ovRes.json();
        setSeriesBOverview(ovData);
      }
      if (trRes.ok) {
        const trData: SeriesBTreasury = await trRes.json();
        setSeriesBTreasury(trData);
      }
    } catch (err) {
      console.error("Failed to load Series B & S-1 data:", err);
    }
  };

  const fetchDspm = async () => {
    try {
      const [metRes, fndRes] = await Promise.all([
        fetch("/api/security/dspm/metrics"),
        fetch("/api/security/dspm/findings"),
      ]);
      if (metRes.ok) {
        const metData: DspmMetrics = await metRes.json();
        setDspmMetrics(metData);
      }
      if (fndRes.ok) {
        const fndData: DspmFinding[] = await fndRes.json();
        setDspmFindings(fndData);
      }
    } catch (err) {
      console.error("Failed to load DSPM data:", err);
    }
  };

  const fetchFinops = async () => {
    try {
      const [telemRes, wklRes] = await Promise.all([
        fetch("/api/finance/finops/telemetry"),
        fetch("/api/finance/finops/workloads"),
      ]);
      if (telemRes.ok) {
        const telemData: FinopsTelemetry = await telemRes.json();
        setFinopsTelemetry(telemData);
      }
      if (wklRes.ok) {
        const wklData: FinopsWorkload[] = await wklRes.json();
        setFinopsWorkloads(wklData);
      }
    } catch (err) {
      console.error("Failed to load FinOps data:", err);
    }
  };

  const fetchMna = async () => {
    try {
      const [ovRes, acqRes] = await Promise.all([
        fetch("/api/finance/mna-vdr/overview"),
        fetch("/api/finance/mna-vdr/acquirers"),
      ]);
      if (ovRes.ok) {
        const ovData: MnaOverview = await ovRes.json();
        setMnaOverview(ovData);
      }
      if (acqRes.ok) {
        const acqData: MnaAcquirer[] = await acqRes.json();
        setMnaAcquirers(acqData);
      }
    } catch (err) {
      console.error("Failed to load M&A VDR data:", err);
    }
  };

  const fetchAutonomousRedteam = async () => {
    try {
      const [metRes, campRes] = await Promise.all([
        fetch("/api/security/autonomous-redteam/metrics"),
        fetch("/api/security/autonomous-redteam/campaigns"),
      ]);
      if (metRes.ok) {
        const metData: AutonomousRedteamMetrics = await metRes.json();
        setSwarmRedteamMetrics(metData);
      }
      if (campRes.ok) {
        const campData: AutonomousRedteamCampaign[] = await campRes.json();
        setSwarmRedteamCampaigns(campData);
      }
    } catch (err) {
      console.error("Failed to load Autonomous Redteam data:", err);
    }
  };

  const fetchMulticloudWan = async () => {
    try {
      const [telemRes, rtRes] = await Promise.all([
        fetch("/api/infrastructure/multicloud-wan/telemetry"),
        fetch("/api/infrastructure/multicloud-wan/routes"),
      ]);
      if (telemRes.ok) {
        const telemData: MulticloudWanTelemetry = await telemRes.json();
        setWanTelemetry(telemData);
      }
      if (rtRes.ok) {
        const rtData: MulticloudWanRoute[] = await rtRes.json();
        setWanRoutes(rtData);
      }
    } catch (err) {
      console.error("Failed to load Multi-Cloud WAN data:", err);
    }
  };

  const fetchAlgorithmicDividend = async () => {
    try {
      const [poolRes, benRes] = await Promise.all([
        fetch("/api/finance/algorithmic-dividend/pool"),
        fetch("/api/finance/algorithmic-dividend/beneficiaries"),
      ]);
      if (poolRes.ok) {
        const poolData: AlgorithmicDividendPool = await poolRes.json();
        setDividendPool(poolData);
      }
      if (benRes.ok) {
        const benData: AlgorithmicDividendBeneficiary[] = await benRes.json();
        setDividendBeneficiaries(benData);
      }
    } catch (err) {
      console.error("Failed to load Algorithmic Dividend data:", err);
    }
  };

  const fetchFirmwareRot = async () => {
    try {
      const [metRes, encRes] = await Promise.all([
        fetch("/api/security/firmware-rot/metrics"),
        fetch("/api/security/firmware-rot/enclaves"),
      ]);
      if (metRes.ok) {
        const data: FirmwareRotMetrics = await metRes.json();
        setFirmwareMetrics(data);
      }
      if (encRes.ok) {
        const data: FirmwareRotEnclave[] = await encRes.json();
        setFirmwareEnclaves(data);
      }
    } catch (err) {
      console.error("Failed to load Firmware RoT data:", err);
    }
  };

  const fetchK8sFleet = async () => {
    try {
      const [telRes, clsRes] = await Promise.all([
        fetch("/api/infrastructure/k8s-fleet/telemetry"),
        fetch("/api/infrastructure/k8s-fleet/clusters"),
      ]);
      if (telRes.ok) {
        const data: K8sFleetTelemetry = await telRes.json();
        setFleetTelemetry(data);
      }
      if (clsRes.ok) {
        const data: K8sFleetCluster[] = await clsRes.json();
        setFleetClusters(data);
      }
    } catch (err) {
      console.error("Failed to load K8s Fleet data:", err);
    }
  };

  const fetchSovereignBond = async () => {
    try {
      const [portRes, trRes] = await Promise.all([
        fetch("/api/finance/sovereign-bond/portfolio"),
        fetch("/api/finance/sovereign-bond/tranches"),
      ]);
      if (portRes.ok) {
        const data: SovereignBondPortfolio = await portRes.json();
        setBondPortfolio(data);
      }
      if (trRes.ok) {
        const data: SovereignBondTranche[] = await trRes.json();
        setBondTranches(data);
      }
    } catch (err) {
      console.error("Failed to load Sovereign Bond data:", err);
    }
  };

  const fetchContinuousCompliance = async () => {
    try {
      const [posRes, frmRes] = await Promise.all([
        fetch("/api/security/continuous-compliance/posture"),
        fetch("/api/security/continuous-compliance/frameworks"),
      ]);
      if (posRes.ok) {
        const data: ContinuousCompliancePosture = await posRes.json();
        setCompliancePosture(data);
      }
      if (frmRes.ok) {
        const data: ContinuousComplianceFramework[] = await frmRes.json();
        setComplianceFrameworks(data);
      }
    } catch (err) {
      console.error("Failed to load Continuous Compliance data:", err);
    }
  };

  const fetchSatelliteUplink = async () => {
    try {
      const [telRes, conRes] = await Promise.all([
        fetch("/api/infrastructure/satellite-uplink/telemetry"),
        fetch("/api/infrastructure/satellite-uplink/constellations"),
      ]);
      if (telRes.ok) {
        const data: LeoSatelliteTelemetry = await telRes.json();
        setSatelliteTelemetry(data);
      }
      if (conRes.ok) {
        const data: LeoSatelliteConstellation[] = await conRes.json();
        setSatelliteConstellations(data);
      }
    } catch (err) {
      console.error("Failed to load Satellite Uplink data:", err);
    }
  };

  const fetchShareBuyback = async () => {
    try {
      const [sumRes, ordRes] = await Promise.all([
        fetch("/api/finance/share-buyback/summary"),
        fetch("/api/finance/share-buyback/orders"),
      ]);
      if (sumRes.ok) {
        const data: ShareBuybackSummary = await sumRes.json();
        setBuybackSummary(data);
      }
      if (ordRes.ok) {
        const data: ShareBuybackOrder[] = await ordRes.json();
        setBuybackOrders(data);
      }
    } catch (err) {
      console.error("Failed to load Share Buyback data:", err);
    }
  };

  const fetchQuantumRng = async () => {
    try {
      const [entRes, devRes] = await Promise.all([
        fetch("/api/security/quantum-rng/entropy"),
        fetch("/api/security/quantum-rng/devices"),
      ]);
      if (entRes.ok) {
        const data: QuantumRngPosture = await entRes.json();
        setQuantumEntropy(data);
      }
      if (devRes.ok) {
        const data: QuantumRngDevice[] = await devRes.json();
        setQuantumDevices(data);
      }
    } catch (err) {
      console.error("Failed to load Quantum RNG data:", err);
    }
  };

  const fetchDatacenterThermal = async () => {
    try {
      const [telRes, podRes] = await Promise.all([
        fetch("/api/infrastructure/datacenter-thermal/telemetry"),
        fetch("/api/infrastructure/datacenter-thermal/pods"),
      ]);
      if (telRes.ok) {
        const data: DatacenterThermalTelemetry = await telRes.json();
        setThermalTelemetry(data);
      }
      if (podRes.ok) {
        const data: ImmersionPod[] = await podRes.json();
        setImmersionPods(data);
      }
    } catch (err) {
      console.error("Failed to load Datacenter Thermal data:", err);
    }
  };

  const fetchSecondaryExchange = async () => {
    try {
      const [mktRes, ordRes] = await Promise.all([
        fetch("/api/finance/secondary-exchange/market"),
        fetch("/api/finance/secondary-exchange/orders"),
      ]);
      if (mktRes.ok) {
        const data: SecondaryExchangeMarketSummary = await mktRes.json();
        setExchangeMarket(data);
      }
      if (ordRes.ok) {
        const data: SecondaryExchangeOrder[] = await ordRes.json();
        setExchangeOrders(data);
      }
    } catch (err) {
      console.error("Failed to load Secondary Exchange data:", err);
    }
  };

  const fetchZkGovCloud = async () => {
    try {
      const [posRes, ctrlRes] = await Promise.all([
        fetch("/api/security/zk-govcloud/posture"),
        fetch("/api/security/zk-govcloud/controls"),
      ]);
      if (posRes.ok) {
        const data: ZkGovCloudPosture = await posRes.json();
        setGovcloudPosture(data);
      }
      if (ctrlRes.ok) {
        const data: ZkGovCloudControl[] = await ctrlRes.json();
        setGovcloudControls(data);
      }
    } catch (err) {
      console.error("Failed to load ZK GovCloud data:", err);
    }
  };

  const fetchSpaceQuantumLink = async () => {
    try {
      const [telRes, gsRes] = await Promise.all([
        fetch("/api/infrastructure/space-quantum-link/telemetry"),
        fetch("/api/infrastructure/space-quantum-link/ground-stations"),
      ]);
      if (telRes.ok) {
        const data: SpaceQuantumTelemetry = await telRes.json();
        setSpaceQuantumTelemetry(data);
      }
      if (gsRes.ok) {
        const data: SpaceQuantumGroundStation[] = await gsRes.json();
        setSpaceGroundStations(data);
      }
    } catch (err) {
      console.error("Failed to load Space Quantum Link data:", err);
    }
  };

  const fetchSyntheticIpo = async () => {
    try {
      const [mktRes, bidRes] = await Promise.all([
        fetch("/api/finance/synthetic-ipo/market"),
        fetch("/api/finance/synthetic-ipo/bids"),
      ]);
      if (mktRes.ok) {
        const data: SyntheticIpoMarketSummary = await mktRes.json();
        setIpoMarket(data);
      }
      if (bidRes.ok) {
        const data: SyntheticIpoBid[] = await bidRes.json();
        setIpoBids(data);
      }
    } catch (err) {
      console.error("Failed to load Synthetic IPO data:", err);
    }
  };

  const fetchConfidentialAi = async () => {
    try {
      const [posRes, clsRes] = await Promise.all([
        fetch("/api/security/confidential-ai/posture"),
        fetch("/api/security/confidential-ai/clusters"),
      ]);
      if (posRes.ok) {
        const data: ConfidentialAiPosture = await posRes.json();
        setConfidentialAiPosture(data);
      }
      if (clsRes.ok) {
        const data: ConfidentialAiCluster[] = await clsRes.json();
        setConfidentialClusters(data);
      }
    } catch (err) {
      console.error("Failed to load Confidential AI Enclave data:", err);
    }
  };

  const fetchOrbitalDatacenter = async () => {
    try {
      const [telRes, nodRes] = await Promise.all([
        fetch("/api/infrastructure/orbital-datacenter/telemetry"),
        fetch("/api/infrastructure/orbital-datacenter/nodes"),
      ]);
      if (telRes.ok) {
        const data: OrbitalDatacenterTelemetry = await telRes.json();
        setOrbitalTelemetry(data);
      }
      if (nodRes.ok) {
        const data: OrbitalDatacenterNode[] = await nodRes.json();
        setOrbitalNodes(data);
      }
    } catch (err) {
      console.error("Failed to load Orbital Datacenter data:", err);
    }
  };

  const fetchSovereignFx = async () => {
    try {
      const [sumRes, posRes] = await Promise.all([
        fetch("/api/finance/sovereign-fx/summary"),
        fetch("/api/finance/sovereign-fx/positions"),
      ]);
      if (sumRes.ok) {
        const data: SovereignFxPoolSummary = await sumRes.json();
        setSovereignFxSummary(data);
      }
      if (posRes.ok) {
        const data: SovereignFxPosition[] = await posRes.json();
        setSovereignFxPositions(data);
      }
    } catch (err) {
      console.error("Failed to load Sovereign FX Carry data:", err);
    }
  };

  const fetchNeuromorphicPuf = async () => {
    try {
      const [posRes, devRes] = await Promise.all([
        fetch("/api/security/neuromorphic-puf/posture"),
        fetch("/api/security/neuromorphic-puf/devices"),
      ]);
      if (posRes.ok) {
        const data: NeuromorphicPufPosture = await posRes.json();
        setPufPosture(data);
      }
      if (devRes.ok) {
        const data: NeuromorphicPufDevice[] = await devRes.json();
        setPufDevices(data);
      }
    } catch (err) {
      console.error("Failed to load Neuromorphic PUF data:", err);
    }
  };

  const fetchFsoUrbanMesh = async () => {
    try {
      const [telRes, lnkRes] = await Promise.all([
        fetch("/api/infrastructure/fso-urban-mesh/telemetry"),
        fetch("/api/infrastructure/fso-urban-mesh/links"),
      ]);
      if (telRes.ok) {
        const data: FsoUrbanMeshTelemetry = await telRes.json();
        setFsoTelemetry(data);
      }
      if (lnkRes.ok) {
        const data: FsoUrbanMeshLink[] = await lnkRes.json();
        setFsoLinks(data);
      }
    } catch (err) {
      console.error("Failed to load FSO Urban Mesh data:", err);
    }
  };

  const fetchCarbonCreditExchange = async () => {
    try {
      const [sumRes, trnRes] = await Promise.all([
        fetch("/api/finance/carbon-credit-exchange/summary"),
        fetch("/api/finance/carbon-credit-exchange/credits"),
      ]);
      if (sumRes.ok) {
        const data: CarbonCreditPoolSummary = await sumRes.json();
        setCarbonSummary(data);
      }
      if (trnRes.ok) {
        const data: CarbonCreditTranche[] = await trnRes.json();
        setCarbonTranches(data);
      }
    } catch (err) {
      console.error("Failed to load Carbon Credit Exchange data:", err);
    }
  };

  const fetchDroneDefense = async () => {
    try {
      const [posRes, perRes] = await Promise.all([
        fetch("/api/security/drone-defense/posture"),
        fetch("/api/security/drone-defense/perimeters"),
      ]);
      if (posRes.ok) {
        const data: DroneDefensePosture = await posRes.json();
        setDronePosture(data);
      }
      if (perRes.ok) {
        const data: DroneDefensePerimeter[] = await perRes.json();
        setDronePerimeters(data);
      }
    } catch (err) {
      console.error("Failed to load Drone Defense data:", err);
    }
  };

  const fetchGeothermalDatacenter = async () => {
    try {
      const [telRes, borRes] = await Promise.all([
        fetch("/api/infrastructure/geothermal-datacenter/telemetry"),
        fetch("/api/infrastructure/geothermal-datacenter/boreholes"),
      ]);
      if (telRes.ok) {
        const data: GeothermalTelemetry = await telRes.json();
        setGeothermalTelemetry(data);
      }
      if (borRes.ok) {
        const data: GeothermalBorehole[] = await borRes.json();
        setGeothermalBoreholes(data);
      }
    } catch (err) {
      console.error("Failed to load Geothermal Datacenter data:", err);
    }
  };

  const fetchCatBondSyndicate = async () => {
    try {
      const [sumRes, bndRes] = await Promise.all([
        fetch("/api/finance/cat-bond-syndicate/summary"),
        fetch("/api/finance/cat-bond-syndicate/bonds"),
      ]);
      if (sumRes.ok) {
        const data: CatBondSummary = await sumRes.json();
        setCatBondSummary(data);
      }
      if (bndRes.ok) {
        const data: CatBond[] = await bndRes.json();
        setCatBonds(data);
      }
    } catch (err) {
      console.error("Failed to load Cat Bond Syndicate data:", err);
    }
  };

  const fetchSubseaSonar = async () => {
    try {
      const [posRes, cabRes] = await Promise.all([
        fetch("/api/security/subsea-sonar/posture"),
        fetch("/api/security/subsea-sonar/cables"),
      ]);
      if (posRes.ok) {
        const data: SubseaSonarPosture = await posRes.json();
        setSubseaPosture(data);
      }
      if (cabRes.ok) {
        const data: SubseaCable[] = await cabRes.json();
        setSubseaCables(data);
      }
    } catch (err) {
      console.error("Failed to load Subsea Sonar data:", err);
    }
  };

  const fetchMhdCryo = async () => {
    try {
      const [telRes, podRes] = await Promise.all([
        fetch("/api/infrastructure/mhd-cryo-datacenter/telemetry"),
        fetch("/api/infrastructure/mhd-cryo-datacenter/pods"),
      ]);
      if (telRes.ok) {
        const data: MhdCryoTelemetry = await telRes.json();
        setMhdTelemetry(data);
      }
      if (podRes.ok) {
        const data: MhdAbyssalPod[] = await podRes.json();
        setMhdPods(data);
      }
    } catch (err) {
      console.error("Failed to load MHD Cryo data:", err);
    }
  };

  const fetchSovereignCds = async () => {
    try {
      const [sumRes, swpRes] = await Promise.all([
        fetch("/api/finance/sovereign-cds-clearing/summary"),
        fetch("/api/finance/sovereign-cds-clearing/swaps"),
      ]);
      if (sumRes.ok) {
        const data: SovereignCdsSummary = await sumRes.json();
        setCdsSummary(data);
      }
      if (swpRes.ok) {
        const data: SovereignCdsSwap[] = await swpRes.json();
        setCdsSwaps(data);
      }
    } catch (err) {
      console.error("Failed to load Sovereign CDS data:", err);
    }
  };

  const fetchHapsSurveillance = async () => {
    try {
      const [posRes, pltRes] = await Promise.all([
        fetch("/api/security/haps-surveillance/posture"),
        fetch("/api/security/haps-surveillance/platforms"),
      ]);
      if (posRes.ok) {
        const data: HapsSurveillancePosture = await posRes.json();
        setHapsPosture(data);
      }
      if (pltRes.ok) {
        const data: HapsPlatform[] = await pltRes.json();
        setHapsPlatforms(data);
      }
    } catch (err) {
      console.error("Failed to load HAPS Surveillance data:", err);
    }
  };

  const fetchFusionTokamak = async () => {
    try {
      const [telRes, rctRes] = await Promise.all([
        fetch("/api/infrastructure/fusion-tokamak/telemetry"),
        fetch("/api/infrastructure/fusion-tokamak/reactors"),
      ]);
      if (telRes.ok) {
        const data: FusionTokamakTelemetry = await telRes.json();
        setFusionTelemetry(data);
      }
      if (rctRes.ok) {
        const data: FusionTokamakReactor[] = await rctRes.json();
        setFusionReactors(data);
      }
    } catch (err) {
      console.error("Failed to load Fusion Tokamak data:", err);
    }
  };

  const fetchCbdcLiquidity = async () => {
    try {
      const [sumRes, crdRes] = await Promise.all([
        fetch("/api/finance/cbdc-liquidity/summary"),
        fetch("/api/finance/cbdc-liquidity/corridors"),
      ]);
      if (sumRes.ok) {
        const data: CbdcLiquiditySummary = await sumRes.json();
        setCbdcSummary(data);
      }
      if (crdRes.ok) {
        const data: CbdcCorridor[] = await crdRes.json();
        setCbdcCorridors(data);
      }

      // Fetch Phase XIX Directives 55, 56, 57
      const [
        lidarPosRes, lidarStnRes,
        antiTelRes, antiTrpRes,
        swfSumRes, swfAlcRes,
      ] = await Promise.all([
        fetch("/api/security/atmospheric-lidar/posture"),
        fetch("/api/security/atmospheric-lidar/stations"),
        fetch("/api/infrastructure/antimatter-trap/telemetry"),
        fetch("/api/infrastructure/antimatter-trap/traps"),
        fetch("/api/finance/sovereign-wealth/summary"),
        fetch("/api/finance/sovereign-wealth/allocations"),
      ]);
      if (lidarPosRes.ok) {
        const data: LidarPosture = await lidarPosRes.json();
        setLidarPosture(data);
      }
      if (lidarStnRes.ok) {
        const data: LidarStation[] = await lidarStnRes.json();
        setLidarStations(data);
      }
      if (antiTelRes.ok) {
        const data: AntimatterTelemetry = await antiTelRes.json();
        setAntimatterTelemetry(data);
      }
      if (antiTrpRes.ok) {
        const data: AntimatterTrap[] = await antiTrpRes.json();
        setAntimatterTraps(data);
      }
      if (swfSumRes.ok) {
        const data: SwfSummary = await swfSumRes.json();
        setSwfSummary(data);
      }
      if (swfAlcRes.ok) {
        const data: SwfAllocation[] = await swfAlcRes.json();
        setSwfAllocations(data);
      }

      // Fetch Phase XX Directives 58, 59, 60
      const [
        sbspTelRes, sbspArrRes,
        pqcPosRes, pqcAlgRes,
        fuelSumRes, fuelRefRes,
      ] = await Promise.all([
        fetch("/api/infrastructure/space-solar-rectenna/telemetry"),
        fetch("/api/infrastructure/space-solar-rectenna/arrays"),
        fetch("/api/security/quantum-cryptanalytic/posture"),
        fetch("/api/security/quantum-cryptanalytic/algorithms"),
        fetch("/api/finance/carbon-negative-fuel/summary"),
        fetch("/api/finance/carbon-negative-fuel/refineries"),
      ]);
      if (sbspTelRes.ok) {
        const data: SpaceSolarTelemetry = await sbspTelRes.json();
        setSpaceSolarTelemetry(data);
      }
      if (sbspArrRes.ok) {
        const data: RectennaArray[] = await sbspArrRes.json();
        setRectennaArrays(data);
      }
      if (pqcPosRes.ok) {
        const data: PqcPosture = await pqcPosRes.json();
        setPqcPosture(data);
      }
      if (pqcAlgRes.ok) {
        const data: PqcAlgorithm[] = await pqcAlgRes.json();
        setPqcAlgorithms(data);
      }
      if (fuelSumRes.ok) {
        const data: SynFuelSummary = await fuelSumRes.json();
        setSynFuelSummary(data);
      }
      if (fuelRefRes.ok) {
        const data: SynFuelRefinery[] = await fuelRefRes.json();
        setSynFuelRefineries(data);
      }

      // Fetch Phase XXI Directives 61, 62, 63
      const [
        thzPosRes, thzApRes,
        stelTelRes, stelCoilRes,
        repoSumRes, repoFacRes,
      ] = await Promise.all([
        fetch("/api/security/terahertz-stealth-radar/posture"),
        fetch("/api/security/terahertz-stealth-radar/apertures"),
        fetch("/api/infrastructure/stellarator-hypergrid/telemetry"),
        fetch("/api/infrastructure/stellarator-hypergrid/coils"),
        fetch("/api/finance/programmable-carbon-repo/summary"),
        fetch("/api/finance/programmable-carbon-repo/facilities"),
      ]);
      if (thzPosRes.ok) {
        const data: TerahertzPosture = await thzPosRes.json();
        setThzPosture(data);
      }
      if (thzApRes.ok) {
        const data: RadarAperture[] = await thzApRes.json();
        setThzApertures(data);
      }
      if (stelTelRes.ok) {
        const data: StellaratorTelemetry = await stelTelRes.json();
        setStellaratorTelemetry(data);
      }
      if (stelCoilRes.ok) {
        const data: ModularCoil[] = await stelCoilRes.json();
        setModularCoils(data);
      }
      if (repoSumRes.ok) {
        const data: CarbonRepoSummary = await repoSumRes.json();
        setCarbonRepoSummary(data);
      }
      if (repoFacRes.ok) {
        const data: RepoFacility[] = await repoFacRes.json();
        setRepoFacilities(data);
      }

      // Fetch Phase XXII Directives 64, 65, 66
      const [
        sqmPosRes, sqmNodeRes,
        geoTelRes, geoWellRes,
        goldSumRes, goldVaultRes,
      ] = await Promise.all([
        fetch("/api/security/space-quantum-memory/posture"),
        fetch("/api/security/space-quantum-memory/nodes"),
        fetch("/api/infrastructure/geothermal-supercritical/telemetry"),
        fetch("/api/infrastructure/geothermal-supercritical/wells"),
        fetch("/api/finance/sovereign-gold-tokenization/summary"),
        fetch("/api/finance/sovereign-gold-tokenization/vaults"),
      ]);
      if (sqmPosRes.ok) {
        const data: SpaceQuantumMemoryPosture = await sqmPosRes.json();
        setSqmPosture(data);
      }
      if (sqmNodeRes.ok) {
        const data: QuantumMemoryNode[] = await sqmNodeRes.json();
        setSqmNodes(data);
      }
      if (geoTelRes.ok) {
        const data: GeothermalSupercriticalTelemetry = await geoTelRes.json();
        setGeoSuperTelemetry(data);
      }
      if (geoWellRes.ok) {
        const data: SupercriticalWell[] = await geoWellRes.json();
        setGeoSuperWells(data);
      }
      if (goldSumRes.ok) {
        const data: SovereignGoldSummary = await goldSumRes.json();
        setGoldSummary(data);
      }
      if (goldVaultRes.ok) {
        const data: GoldVault[] = await goldVaultRes.json();
        setGoldVaults(data);
      }

      // Fetch Phase XXIII Directives 67, 68, 69
      const [
        solPosRes, solCabRes,
        cryoTelRes, cryoStgRes,
        liSumRes, liDepRes,
      ] = await Promise.all([
        fetch("/api/security/dark-fiber-soliton/posture"),
        fetch("/api/security/dark-fiber-soliton/cables"),
        fetch("/api/infrastructure/magnetocaloric-cryo/telemetry"),
        fetch("/api/infrastructure/magnetocaloric-cryo/stages"),
        fetch("/api/finance/sovereign-lithium-reserve/summary"),
        fetch("/api/finance/sovereign-lithium-reserve/facilities"),
      ]);
      if (solPosRes.ok) {
        const data: DarkFiberSolitonPosture = await solPosRes.json();
        setSolitonPosture(data);
      }
      if (solCabRes.ok) {
        const data: SolitonCable[] = await solCabRes.json();
        setSolitonCables(data);
      }
      if (cryoTelRes.ok) {
        const data: MagnetocaloricCryoTelemetry = await cryoTelRes.json();
        setCryoTelemetry(data);
      }
      if (cryoStgRes.ok) {
        const data: CadrStage[] = await cryoStgRes.json();
        setCadrStages(data);
      }
      if (liSumRes.ok) {
        const data: SovereignLithiumSummary = await liSumRes.json();
        setLithiumSummary(data);
      }
      if (liDepRes.ok) {
        const data: LithiumDepot[] = await liDepRes.json();
        setLithiumDepots(data);
      }

      // Fetch Phase XXIV Directives 70, 71, 72
      const [
        gravPosRes, gravApRes,
        hydTelRes, hydFacRes,
        he3SumRes, he3VltRes,
      ] = await Promise.all([
        fetch("/api/security/gravitational-gradient-radar/posture"),
        fetch("/api/security/gravitational-gradient-radar/apertures"),
        fetch("/api/infrastructure/micro-hydro-pumped-storage/telemetry"),
        fetch("/api/infrastructure/micro-hydro-pumped-storage/facilities"),
        fetch("/api/finance/sovereign-helium3-depository/summary"),
        fetch("/api/finance/sovereign-helium3-depository/vaults"),
      ]);
      if (gravPosRes && gravPosRes.ok) {
        const data: GravitationalRadarPosture = await gravPosRes.json();
        setGravRadarPosture(data);
      }
      if (gravApRes && gravApRes.ok) {
        const data: GravAperture[] = await gravApRes.json();
        setGravApertures(data);
      }
      if (hydTelRes && hydTelRes.ok) {
        const data: MicroHydroTelemetry = await hydTelRes.json();
        setHydroTelemetry(data);
      }
      if (hydFacRes && hydFacRes.ok) {
        const data: PhesCavern[] = await hydFacRes.json();
        setHydroFacilities(data);
      }
      if (he3SumRes && he3SumRes.ok) {
        const data: Helium3DepositorySummary = await he3SumRes.json();
        setHe3Summary(data);
      }
      if (he3VltRes && he3VltRes.ok) {
        const data: Helium3Vault[] = await he3VltRes.json();
        setHe3Vaults(data);
      }

      // Fetch Phase XXV Directives 73, 74, 75
      const [
        clkPosRes, clkNodeRes,
        co2TelRes, co2WellRes,
        neoSumRes, neoVltRes,
      ] = await Promise.all([
        fetch("/api/security/quantum-entangled-clock/posture"),
        fetch("/api/security/quantum-entangled-clock/nodes"),
        fetch("/api/infrastructure/subsea-co2-mineralization/telemetry"),
        fetch("/api/infrastructure/subsea-co2-mineralization/injection-wells"),
        fetch("/api/finance/sovereign-neodymium-depository/summary"),
        fetch("/api/finance/sovereign-neodymium-depository/vaults"),
      ]);
      if (clkPosRes && clkPosRes.ok) {
        const data: QuantumClockPosture = await clkPosRes.json();
        setClockPosture(data);
      }
      if (clkNodeRes && clkNodeRes.ok) {
        const data: OpticalClockNode[] = await clkNodeRes.json();
        setClockNodes(data);
      }
      if (co2TelRes && co2TelRes.ok) {
        const data: SubseaCo2Telemetry = await co2TelRes.json();
        setCo2Telemetry(data);
      }
      if (co2WellRes && co2WellRes.ok) {
        const data: BasaltWell[] = await co2WellRes.json();
        setCo2Wells(data);
      }
      if (neoSumRes && neoSumRes.ok) {
        const data: NeodymiumDepositorySummary = await neoSumRes.json();
        setNeodymiumSummary(data);
      }
      if (neoVltRes && neoVltRes.ok) {
        const data: NeodymiumVault[] = await neoVltRes.json();
        setNeodymiumVaults(data);
      }
    } catch (err) {
      console.error("Failed to load CBDC Liquidity data:", err);
    }
  };


  const refreshAll = async () => {
    setLoading(true);
    await Promise.all([
      fetchPanopticon(),
      fetchSinkhole(),
      fetchGraph(selectedGraphActor),
      fetchBgp(),
      fetchTermSheet(),
      fetchDisasterDrill(),
      fetchSettlement(),
      fetchStixBundle(),
      fetchRedteam(),
      fetchSoc(),
      fetchTraffic(),
      fetchDataRoom(),
      fetchDiverter(),
      fetchQuarterlyReport(),
      fetchEnclaves(),
      fetchSoc2Auditor(),
      fetchPqc(),
      fetchRpki(),
      fetchWaf(),
      fetchHsm(),
      fetchEsop(),
      fetchMesh(),
      fetchQuorum(),
      fetchSeriesB(),
      fetchDspm(),
      fetchFinops(),
      fetchMna(),
      fetchAutonomousRedteam(),
      fetchMulticloudWan(),
      fetchAlgorithmicDividend(),
      fetchFirmwareRot(),
      fetchK8sFleet(),
      fetchSovereignBond(),
      fetchContinuousCompliance(),
      fetchSatelliteUplink(),
      fetchShareBuyback(),
      fetchQuantumRng(),
      fetchDatacenterThermal(),
      fetchSecondaryExchange(),
      fetchZkGovCloud(),
      fetchSpaceQuantumLink(),
      fetchSyntheticIpo(),
      fetchConfidentialAi(),
      fetchOrbitalDatacenter(),
      fetchSovereignFx(),
      fetchNeuromorphicPuf(),
      fetchFsoUrbanMesh(),
      fetchCarbonCreditExchange(),
      fetchDroneDefense(),
      fetchGeothermalDatacenter(),
      fetchCatBondSyndicate(),
      fetchSubseaSonar(),
      fetchMhdCryo(),
      fetchSovereignCds(),
      fetchHapsSurveillance(),
      fetchFusionTokamak(),
      fetchCbdcLiquidity(),
    ]);
    setLoading(false);
  };

  useEffect(() => {
    refreshAll();
  }, []);

  // Action: Synthesize eBPF XDP filter
  const handleSynthesizeEbpf = async (leakId: string) => {
    setSynthesizingLeakId(leakId);
    try {
      const res = await fetch("/api/intelligence/panopticon/predictive-ebpf", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ leak_id: leakId }),
      });
      if (res.ok) {
        const data = await res.json();
        setSynthesisResult(data);
        setLeaks((prev) =>
          prev.map((l) =>
            l.leak_id === leakId
              ? {
                  ...l,
                  preemptive_ebpf_policy_id: data.policy_id,
                  status: "PREEMPTIVELY_SHIELDED",
                  merkle_record_hash: data.merkle_record_hash,
                }
              : l
          )
        );
      }
    } catch (err) {
      console.error("eBPF synthesis error:", err);
    } finally {
      setSynthesizingLeakId(null);
    }
  };

  // Action: Trigger Sinkhole De-Masking Intercept
  const handleTriggerSinkholeIntercept = async (campaignId: string) => {
    setInterceptingCampaignId(campaignId);
    try {
      const res = await fetch("/api/intelligence/sinkhole/trigger-intercept", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ campaign_id: campaignId }),
      });
      if (res.ok) {
        const data = await res.json();
        setInterceptResult(data);
        setCampaigns((prev) =>
          prev.map((c) =>
            c.campaign_id === campaignId
              ? {
                  ...c,
                  intercept_count: c.intercept_count + 1,
                  last_intercept: data.intercept as SinkholeIntercept,
                }
              : c
          )
        );
      }
    } catch (err) {
      console.error("Sinkhole intercept error:", err);
    } finally {
      setInterceptingCampaignId(null);
    }
  };

  // Action: Deploy New Canary Bait
  const handleDeployCanaryBait = async () => {
    setDeployingBait(true);
    try {
      const res = await fetch("/api/intelligence/sinkhole/deploy-bait", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          domain: "apex-securities.io",
          bait_type: "CANARY_AWS_STS_EXPIRING_CRED",
          underground_channel: "BreachForums / Russian Market Telegram",
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setDeployedBaitResult(data);
        await fetchSinkhole();
      }
    } catch (err) {
      console.error("Deploy canary bait error:", err);
    } finally {
      setDeployingBait(false);
    }
  };

  // Action: Sever Link Graph Edge via eBPF
  const handleSeverEdge = async (edgeId: string) => {
    setSeveringEdgeId(edgeId);
    try {
      const res = await fetch("/api/intelligence/link-graph/sever-edge", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ edge_id: edgeId }),
      });
      if (res.ok) {
        const data = await res.json();
        setSeverResult(data);
        setGraphTopology((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            severed_links: prev.severed_links + 1,
            active_links: Math.max(0, prev.active_links - 1),
            edges: prev.edges.map((e) =>
              e.id === edgeId
                ? { ...e, status: "SEVERED_EBPF_CLAMPED", merkle_record_hash: data.merkle_record_hash }
                : e
            ),
          };
        });
      }
    } catch (err) {
      console.error("Sever edge error:", err);
    } finally {
      setSeveringEdgeId(null);
    }
  };

  // Action: Restore Link Graph Edge
  const handleRestoreEdge = async (edgeId: string) => {
    setSeveringEdgeId(edgeId);
    try {
      const res = await fetch("/api/intelligence/link-graph/restore-edge", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ edge_id: edgeId }),
      });
      if (res.ok) {
        setGraphTopology((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            severed_links: Math.max(0, prev.severed_links - 1),
            active_links: prev.active_links + 1,
            edges: prev.edges.map((e) =>
              e.id === edgeId ? { ...e, status: "ACTIVE_LINK" } : e
            ),
          };
        });
      }
    } catch (err) {
      console.error("Restore edge error:", err);
    } finally {
      setSeveringEdgeId(null);
    }
  };

  // Action: Trigger BGP Failover
  const handleTriggerFailover = async (popId: string) => {
    setFailingOverPopId(popId);
    try {
      const res = await fetch("/api/infrastructure/bgp-failover/trigger", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pop_id: popId, reason: "Latency spike threshold breach drill" }),
      });
      if (res.ok) {
        const data = await res.json();
        setFailoverNotification(
          `Sub-45ms Anycast Failover Succeeded: ${popId} drained to ${data.traffic_drained_to} in ${data.convergence_time_ms}ms (Merkle: ${data.merkle_record_hash.slice(0, 16)}...)`
        );
        setBgpStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            pops: prev.pops.map((p) =>
              p.pop_id === popId
                ? { ...p, bgp_status: "ROUTE_WITHDRAWN_FAILED_OVER", is_active_primary: false }
                : p
            ),
          };
        });
      }
    } catch (err) {
      console.error("BGP failover trigger error:", err);
    } finally {
      setFailingOverPopId(null);
    }
  };

  // Action: Restore BGP Route
  const handleRestoreRoute = async (popId: string) => {
    setFailingOverPopId(popId);
    try {
      const res = await fetch("/api/infrastructure/bgp-failover/restore", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pop_id: popId }),
      });
      if (res.ok) {
        setFailoverNotification(`BGP Route Restored: ${popId} re-announcing PREF_100.`);
        setBgpStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            pops: prev.pops.map((p) =>
              p.pop_id === popId
                ? { ...p, bgp_status: "ANNOUNCING_PREF_100", is_active_primary: true }
                : p
            ),
          };
        });
      }
    } catch (err) {
      console.error("BGP route restore error:", err);
    } finally {
      setFailingOverPopId(null);
    }
  };

  // Action: Execute Series A Term Sheet
  const handleExecuteTermSheet = async () => {
    setExecutingTermSheet(true);
    try {
      const res = await fetch("/api/finance/term-sheet/execute", {
        method: "POST",
      });
      if (res.ok) {
        const data = await res.json();
        setExecutionReceipt(data);
        setTermSheetData((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            term_sheet: {
              ...prev.term_sheet,
              closing_status: "TERM_SHEET_EXECUTED",
              execution_certificate: String(data.execution_certificate),
              merkle_record_hash: String(data.merkle_record_hash),
            },
          };
        });
      }
    } catch (err) {
      console.error("Term Sheet execution error:", err);
    } finally {
      setExecutingTermSheet(false);
    }
  };

  // Action: Export STIX 2.1 Bundle
  const handleExportStix = async () => {
    setExportingStix(true);
    try {
      const res = await fetch("/api/intelligence/stix/bundle");
      if (res.ok) {
        const data: StixBundle = await res.json();
        setStixBundle(data);
      }
    } catch (err) {
      console.error("Export STIX bundle error:", err);
    } finally {
      setExportingStix(false);
    }
  };

  // Action: Broadcast STIX Package to SIEM/SOAR
  const handleBroadcastStix = async () => {
    setBroadcastingStix(true);
    try {
      const res = await fetch("/api/intelligence/stix/broadcast", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (res.ok) {
        const data: StixBroadcastResult = await res.json();
        setBroadcastResult(data);
      }
    } catch (err) {
      console.error("Broadcast STIX error:", err);
    } finally {
      setBroadcastingStix(false);
    }
  };

  // Action: Launch Multi-Region Disaster Drill
  const handleLaunchDisasterDrill = async () => {
    setLaunchingDrill(true);
    try {
      const res = await fetch("/api/infrastructure/disaster-drill/launch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          scenario: "Simultaneous Frankfurt (POP-EU-WEST) + GovCloud (POP-GOV-WEST) BGP Transit Flap & Saturation Test",
          saturated_load_gbps: 2.4,
          packet_rate_pps: 450000,
          affected_pops: ["POP-EU-WEST", "POP-GOV-WEST"],
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setDrillResult(data);
        setDrillStatus((prev) => ({
          drill_active: true,
          active_drill: data,
          sla_boundary: prev?.sla_boundary || {
            max_acceptable_convergence_ms: 45.0,
            target_packet_loss_pct: 0.0,
            guaranteed_availability_sla: "99.999%",
            hot_standby_node: "POP-GLOBAL-HOT-STANDBY",
          },
          system_status: "CHAOS_DRILL_IN_PROGRESS",
        }));
        setBgpStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            pops: prev.pops.map((p) =>
              p.pop_id === "POP-EU-WEST" || p.pop_id === "POP-GOV-WEST"
                ? { ...p, bgp_status: "ROUTE_WITHDRAWN_FAILED_OVER", is_active_primary: false }
                : p.pop_id === "POP-GLOBAL-HOT-STANDBY"
                ? { ...p, bgp_status: "ACTIVE_ANYCAST_DRAIN" }
                : p
            ),
          };
        });
      }
    } catch (err) {
      console.error("Launch disaster drill error:", err);
    } finally {
      setLaunchingDrill(false);
    }
  };

  // Action: Recover Multi-Region Disaster Drill
  const handleRecoverDisasterDrill = async () => {
    setRecoveringDrill(true);
    try {
      const res = await fetch("/api/infrastructure/disaster-drill/recover", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (res.ok) {
        setDrillStatus((prev) => ({
          drill_active: false,
          active_drill: null,
          sla_boundary: prev?.sla_boundary || {
            max_acceptable_convergence_ms: 45.0,
            target_packet_loss_pct: 0.0,
            guaranteed_availability_sla: "99.999%",
            hot_standby_node: "POP-GLOBAL-HOT-STANDBY",
          },
          system_status: "ALL_REGIONAL_POPS_NOMINAL",
        }));
        setBgpStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            pops: prev.pops.map((p) =>
              p.pop_id === "POP-EU-WEST" || p.pop_id === "POP-GOV-WEST"
                ? { ...p, bgp_status: "ANNOUNCING_PREF_100", is_active_primary: true }
                : p.pop_id === "POP-GLOBAL-HOT-STANDBY"
                ? { ...p, bgp_status: "HOT_STANDBY_SYNCED" }
                : p
            ),
          };
        });
      }
    } catch (err) {
      console.error("Recover disaster drill error:", err);
    } finally {
      setRecoveringDrill(false);
    }
  };

  // Action: Process & Clear Fedwires
  const handleProcessWires = async () => {
    setProcessingWires(true);
    try {
      const res = await fetch("/api/finance/settlement/process-wires", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (res.ok) {
        const data = await res.json();
        setWireResult(data);
        setSettlementStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            total_cleared_usd: 6000000.0,
            investor_allocations: prev.investor_allocations.map((inv) => ({
              ...inv,
              wire_status: "SETTLED",
            })),
          };
        });
      }
    } catch (err) {
      console.error("Process wires error:", err);
    } finally {
      setProcessingWires(false);
    }
  };

  // Action: Lock Cap Table Ledger
  const handleLockLedger = async () => {
    setLockingLedger(true);
    try {
      const res = await fetch("/api/finance/settlement/lock-ledger", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ signatory_cfo: "Sarah Chen, Chief Financial Officer & RevOps" }),
      });
      if (res.ok) {
        const data = await res.json();
        setLedgerResult(data);
        setSettlementStatus((prev) => {
          if (!prev) return prev;
          return {
            ...prev,
            is_ledger_locked: true,
            merkle_root_seal: String(data.merkle_root_seal),
            locked_at: Number(data.locked_at),
            receipt_path: String(data.settlement_receipt_path),
          };
        });
      }
    } catch (err) {
      console.error("Lock ledger error:", err);
    } finally {
      setLockingLedger(false);
    }
  };

  // Action: Launch Red Team Scenario
  const handleLaunchRedteamScenario = async (scenarioId: string) => {
    setLaunchingScenarioId(scenarioId);
    try {
      const res = await fetch("/api/simulation/redteam-pop/launch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scenario_id: scenarioId }),
      });
      if (res.ok) {
        const data: RedTeamDrillResult = await res.json();
        setRedteamDrillResult(data);
        setRedteamScenarios((prev) =>
          prev.map((s) =>
            s.scenario_id === scenarioId
              ? { ...s, status: "DRILL_PASSED_CONTAINED" }
              : s
          )
        );
      }
    } catch (err) {
      console.error("Failed to launch red team scenario:", err);
    } finally {
      setLaunchingScenarioId(null);
    }
  };

  // Action: Launch All Red Team Scenarios
  const handleLaunchAllRedteam = async () => {
    setLaunchingAllRedteam(true);
    try {
      const res = await fetch("/api/simulation/redteam-pop/launch-all", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
      });
      if (res.ok) {
        const data = await res.json();
        if (data.results && data.results.length > 0) {
          setRedteamDrillResult(data.results[0] as RedTeamDrillResult);
        }
        setRedteamScenarios((prev) =>
          prev.map((s) => ({ ...s, status: "DRILL_PASSED_CONTAINED" }))
        );
      }
    } catch (err) {
      console.error("Failed to launch all red team scenarios:", err);
    } finally {
      setLaunchingAllRedteam(false);
    }
  };

  // Action: Trigger SOC Incident Escalation
  const handleTriggerSocIncident = async () => {
    setTriggeringSocIncident(true);
    try {
      const res = await fetch("/api/soc/escalation/trigger", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title: "Edge POP-US-EAST Adaptive Kerberoasting Surge Contained",
          severity: "CRITICAL",
          target_asset: "POP-US-EAST (Ashburn / IAD)",
          threat_actor: "APT-FIN8",
          mitre_techniques: ["T1110.003", "T1558.003"],
          containment_latency_ms: 8.4,
          ebpf_rule_applied: "XDP_DROP_RATE_CLAMP_V8",
        }),
      });
      if (res.ok) {
        const data: SocIncident = await res.json();
        setTriggeredSocIncidentResult(data);
        setSocIncidents((prev) => [data, ...prev]);
        await fetchSoc();
      }
    } catch (err) {
      console.error("Failed to trigger SOC escalation:", err);
    } finally {
      setTriggeringSocIncident(false);
    }
  };

  // Action: View / Generate NIST IR Report
  const handleViewIrReport = async (incidentId: string) => {
    setViewingReportId(incidentId);
    setLoadingReport(true);
    try {
      const res = await fetch(`/api/soc/escalation/report/${incidentId}`);
      if (res.ok) {
        const data: SocIrReport = await res.json();
        setActiveReport(data);
      }
    } catch (err) {
      console.error("Failed to fetch IR report:", err);
    } finally {
      setLoadingReport(false);
    }
  };

  // Action: Start Synthetic Traffic Test
  const handleStartTraffic = async (profileId: string) => {
    setStartingStressTest(true);
    try {
      const res = await fetch("/api/simulation/traffic-generator/start", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          profile_id: profileId,
          target_rps: 250000,
          duration_sec: 30,
        }),
      });
      if (res.ok) {
        await fetchTraffic();
      }
    } catch (err) {
      console.error("Failed to start synthetic traffic stress test:", err);
    } finally {
      setStartingStressTest(false);
    }
  };

  // Action: Stop Synthetic Traffic Test
  const handleStopTraffic = async () => {
    setStoppingStressTest(true);
    try {
      const res = await fetch("/api/simulation/traffic-generator/stop", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (res.ok) {
        const data: TrafficRunResult = await res.json();
        setTrafficRunResult(data);
        await fetchTraffic();
      }
    } catch (err) {
      console.error("Failed to stop synthetic traffic stress test:", err);
    } finally {
      setStoppingStressTest(false);
    }
  };

  // Action: Generate Institutional LP Audit Dossier
  const handleGenerateDossier = async () => {
    setGeneratingDossier(true);
    try {
      const res = await fetch("/api/finance/investor-data-room/generate-dossier", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (res.ok) {
        const data: LpAuditDossier = await res.json();
        setAuditDossier(data);
      }
    } catch (err) {
      console.error("Failed to generate LP audit dossier:", err);
    } finally {
      setGeneratingDossier(false);
    }
  };

  // Action: Trigger BGP Transit Divert to Backup IXP
  const handleTriggerDivert = async (transitId: string) => {
    setDivertingTransitId(transitId);
    try {
      const res = await fetch("/api/infrastructure/geo-diverter/trigger-divert", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          transit_id: transitId,
          reason: "Autonomous jitter threshold violation (>15ms)",
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setDivertNotification(data.message);
        await fetchDiverter();
      }
    } catch (err) {
      console.error("Failed to trigger BGP transit divert:", err);
    } finally {
      setDivertingTransitId(null);
    }
  };

  // Action: Restore BGP Transit Route
  const handleRestoreTransit = async (transitId: string) => {
    setRestoringTransitId(transitId);
    try {
      const res = await fetch("/api/infrastructure/geo-diverter/restore", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ transit_id: transitId }),
      });
      if (res.ok) {
        const data = await res.json();
        setDivertNotification(data.message);
        await fetchDiverter();
      }
    } catch (err) {
      console.error("Failed to restore BGP transit route:", err);
    } finally {
      setRestoringTransitId(null);
    }
  };

  // Action: Generate Quarterly Investor Report
  const handleGenerateQuarterlyReport = async () => {
    setGeneratingQuarterlyReport(true);
    try {
      const res = await fetch("/api/finance/quarterly-report/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quarter: "Q4", fiscal_year: 2026 }),
      });
      if (res.ok) {
        const data: QuarterlyReportLetter = await res.json();
        setLatestReportLetter(data);
      }
    } catch (err) {
      console.error("Failed to generate quarterly report letter:", err);
    } finally {
      setGeneratingQuarterlyReport(false);
    }
  };

  // Action: Attest Hardware Enclave Node
  const handleAttestNode = async (nodeId: string) => {
    setAttestingNodeId(nodeId);
    try {
      const res = await fetch("/api/security/hardware-enclave/attest", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId }),
      });
      if (res.ok) {
        const data = await res.json();
        setAttestationReceipt(data.receipt as EnclaveReceipt);
        await fetchEnclaves();
      }
    } catch (err) {
      console.error("Failed to attest hardware enclave:", err);
    } finally {
      setAttestingNodeId(null);
    }
  };

  // Action: Issue SOC 2 Type II Auditor Attestation
  const handleIssueAttestation = async () => {
    setIssuingAttestation(true);
    try {
      const res = await fetch("/api/compliance/soc2-auditor/issue-attestation", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          auditor_name: "Sarah Jenkins, CPA",
          firm_name: "Grant Thornton & Schellman LLP",
          notes: "100% adherence observed across all AICPA Trust Services Criteria."
        }),
      });
      if (res.ok) {
        const data: Soc2AttestationCertificate = await res.json();
        setSoc2Attestation(data);
        await fetchSoc2Auditor();
      }
    } catch (err) {
      console.error("Failed to issue SOC 2 attestation:", err);
    } finally {
      setIssuingAttestation(false);
    }
  };

  // Action: Rotate Post-Quantum Lattice Key
  const handleRotatePqcKey = async (popId: string) => {
    setRotatingPopId(popId);
    try {
      const res = await fetch("/api/security/pqc-lattice/rotate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pop_id: popId }),
      });
      if (res.ok) {
        const data = await res.json();
        setPqcRotationReceipt(data.receipt as PqcRotationReceipt);
        await fetchPqc();
      }
    } catch (err) {
      console.error("Failed to rotate PQC lattice key:", err);
    } finally {
      setRotatingPopId(null);
    }
  };

  // Action: Blackhole Rogue RPKI BGP Hijack
  const handleBlackholeHijack = async (announcementId: string) => {
    setBlackholingId(announcementId);
    try {
      const res = await fetch("/api/infrastructure/rpki-roa/blackhole", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ announcement_id: announcementId }),
      });
      if (res.ok) {
        const data = await res.json();
        setRpkiMitigationReceipt(data.receipt as RpkiBlackholeReceipt);
        await fetchRpki();
      }
    } catch (err) {
      console.error("Failed to blackhole RPKI hijack:", err);
    } finally {
      setBlackholingId(null);
    }
  };

  // Action: Fuzz Edge AI WAF Payload
  const handleFuzzWaf = async (payloadType: string) => {
    setFuzzingPayloadType(payloadType);
    try {
      const res = await fetch("/api/security/edge-waf/fuzz", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ payload_type: payloadType }),
      });
      if (res.ok) {
        const data = await res.json();
        setWafFuzzReceipt(data.receipt as EdgeWafFuzzReceipt);
        await fetchWaf();
      }
    } catch (err) {
      console.error("Failed to fuzz edge WAF payload:", err);
    } finally {
      setFuzzingPayloadType(null);
    }
  };

  // Action: Sovereign HSM Cryptographic Zeroization
  const handleZeroizeHsm = async () => {
    setZeroizing(true);
    try {
      const res = await fetch("/api/security/sovereign-hsm/zeroize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ operator: "CISO-EXECUTIVE-PANIC" }),
      });
      if (res.ok) {
        const data = await res.json();
        setHsmWipeReceipt(data.receipt as SovereignHsmWipeReceipt);
        await fetchHsm();
      }
    } catch (err) {
      console.error("Failed to execute HSM zeroization:", err);
    } finally {
      setZeroizing(false);
    }
  };

  // Action: Exercise ESOP Secondary Tender
  const handleExerciseEsop = async (grantId: string) => {
    setExercisingGrantId(grantId);
    try {
      const res = await fetch("/api/finance/esop-liquidity/exercise", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ grant_id: grantId }),
      });
      if (res.ok) {
        const data = await res.json();
        setEsopExerciseReceipt(data.receipt as EsopExerciseReceipt);
        await fetchEsop();
      }
    } catch (err) {
      console.error("Failed to exercise ESOP secondary tender:", err);
    } finally {
      setExercisingGrantId(null);
    }
  };

  // Action: Isolate Compromised Pod via Kernel eBPF
  const handleIsolatePod = async (podId: string) => {
    setIsolatingPodId(podId);
    try {
      const res = await fetch("/api/security/ebpf-mesh/isolate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pod_id: podId, reason: "LATERAL_MOVEMENT_SUSPECTED" }),
      });
      if (res.ok) {
        const data = await res.json();
        setEbpfIsolationReceipt(data.receipt as EbpfIsolationReceipt);
        await fetchMesh();
      }
    } catch (err) {
      console.error("Failed to isolate pod via eBPF:", err);
    } finally {
      setIsolatingPodId(null);
    }
  };

  // Action: Evacuate Cloud Region DB Quorum
  const handleEvacuateRegion = async () => {
    setEvacuatingRegion(true);
    try {
      const res = await fetch("/api/infrastructure/db-quorum/evacuate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ region: "us-east-1", reason: "AWS_AZ_BROWNOUT_DETECTED" }),
      });
      if (res.ok) {
        const data = await res.json();
        setDbEvacuationReceipt(data.receipt as DbEvacuationReceipt);
        await fetchQuorum();
      }
    } catch (err) {
      console.error("Failed to evacuate DB quorum region:", err);
    } finally {
      setEvacuatingRegion(false);
    }
  };

  // Action: Generate SEC Form S-1 Registration Statement
  const handleGenerateProspectus = async () => {
    setGeneratingProspectus(true);
    try {
      const res = await fetch("/api/finance/series-b-s1/generate-prospectus", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ filing_entity: "SageAI, Inc." }),
      });
      if (res.ok) {
        const data = await res.json();
        setSeriesBS1Receipt(data.receipt as SeriesBS1Receipt);
        await fetchSeriesB();
      }
    } catch (err) {
      console.error("Failed to generate SEC S-1 prospectus:", err);
    } finally {
      setGeneratingProspectus(false);
    }
  };

  // Action: Sanitize DSPM PII/Secret Leak Buffer
  const handleSanitizeDspm = async (sourceChannel: string, findingId?: string) => {
    setSanitizingSource(true);
    try {
      const res = await fetch("/api/security/dspm/sanitize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          source_channel: sourceChannel,
          finding_id: findingId,
          enforce_memory_purge: true,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setDspmReceipt(data as DspmSanitizeReceipt);
        await fetchDspm();
      }
    } catch (err) {
      console.error("Failed to sanitize DSPM buffer:", err);
    } finally {
      setSanitizingSource(false);
    }
  };

  // Action: Optimize Multi-Cloud FinOps Workload
  const handleOptimizeFinops = async (workloadId: string) => {
    setOptimizingWorkloadId(workloadId);
    try {
      const res = await fetch("/api/finance/finops/optimize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          workload_id: workloadId,
          action: "RIGHTSIZE_AND_THROTTLE",
          throttle_budget_pct: 15.0,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setFinopsReceipt(data as FinopsOptimizationReceipt);
        await fetchFinops();
      }
    } catch (err) {
      console.error("Failed to execute FinOps optimization:", err);
    } finally {
      setOptimizingWorkloadId(null);
    }
  };

  // Action: Seal Strategic M&A Cleanroom Disclosure
  const handleSealMnaCleanroom = async (acquirerId: string) => {
    setSealingCleanroom(true);
    try {
      const res = await fetch("/api/finance/mna-vdr/seal-cleanroom", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          acquirer_id: acquirerId,
          access_level: "LEVEL_4_FULL_ALGO_AUDIT",
          validity_hours: 48,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setMnaReceipt(data as MnaCleanroomReceipt);
        await fetchMna();
      }
    } catch (err) {
      console.error("Failed to seal M&A cleanroom token:", err);
    } finally {
      setSealingCleanroom(false);
    }
  };

  // Action: Launch Autonomous AI Red-Team Swarm Drill
  const handleLaunchSwarmDrill = async (targetComponent?: string, attackVector?: string) => {
    setLaunchingSwarmDrill(true);
    try {
      const res = await fetch("/api/security/autonomous-redteam/launch-drill", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          target_component: targetComponent || "LLM-Inference-Engine",
          attack_vector: attackVector || "ZERO_WIDTH_TOKEN_INJECTION",
          intensity_level: "HYPERSCALE_SWARM",
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setSwarmRedteamReceipt(data as AutonomousRedteamDrillReceipt);
        await fetchAutonomousRedteam();
      }
    } catch (err) {
      console.error("Failed to launch redteam drill:", err);
    } finally {
      setLaunchingSwarmDrill(false);
    }
  };

  // Action: Optimize Multi-Cloud WAN SDN Mesh Routes
  const handleOptimizeWanPaths = async () => {
    setOptimizingWan(true);
    try {
      const res = await fetch("/api/infrastructure/multicloud-wan/optimize-paths", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          routing_policy: "ZERO_EGRESS_LOWEST_LATENCY",
          rebalance_ratio_pct: 30.0,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setWanReceipt(data as MulticloudWanOptimizationReceipt);
        await fetchMulticloudWan();
      }
    } catch (err) {
      console.error("Failed to optimize WAN paths:", err);
    } finally {
      setOptimizingWan(false);
    }
  };

  // Action: Disburse Algorithmic Liquidity Dividend
  const handleDisburseDividend = async () => {
    setDisbursingDividend(true);
    try {
      const res = await fetch("/api/finance/algorithmic-dividend/disburse", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          distribution_round: "Q4-2026-REGULAR-DIVIDEND",
          disburse_amount_usd: 250000.0,
        }),
      });
      if (res.ok) {
        const data = await res.json();
        setDividendReceipt(data as AlgorithmicDividendReceipt);
        await fetchAlgorithmicDividend();
      }
    } catch (err) {
      console.error("Failed to disburse algorithmic dividend:", err);
    } finally {
      setDisbursingDividend(false);
    }
  };

  // Action: Trigger Hardware RoT Cryptographic Attestation
  const handleAttestFirmwareNode = async (nodeId: string = "node-rot-01") => {
    setAttestingFirmwareNode(true);
    try {
      const res = await fetch("/api/security/firmware-rot/attest-node", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId }),
      });
      if (res.ok) {
        const data = await res.json();
        setFirmwareReceipt(data as FirmwareRotAttestationReceipt);
        await fetchFirmwareRot();
      }
    } catch (err) {
      console.error("Failed to attest hardware node:", err);
    } finally {
      setAttestingFirmwareNode(false);
    }
  };

  // Action: Rebalance Kubernetes Anycast Ingress Fleet
  const handleRebalanceFleet = async () => {
    setRebalancingFleet(true);
    try {
      const res = await fetch("/api/infrastructure/k8s-fleet/rebalance", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ strategy: "DYNAMIC_LATENCY_COST_BALANCED" }),
      });
      if (res.ok) {
        const data = await res.json();
        setFleetReceipt(data as K8sFleetRebalanceReceipt);
        await fetchK8sFleet();
      }
    } catch (err) {
      console.error("Failed to rebalance k8s fleet:", err);
    } finally {
      setRebalancingFleet(false);
    }
  };

  // Action: Issue Sovereign Bond Tranche
  const handleIssueBondTranche = async (trancheId: string = "tranche-sn-03") => {
    setIssuingBond(true);
    try {
      const res = await fetch("/api/finance/sovereign-bond/issue-tranche", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, amount_usd: 10000000.0 }),
      });
      if (res.ok) {
        const data = await res.json();
        setBondReceipt(data as SovereignBondIssuanceReceipt);
        await fetchSovereignBond();
      }
    } catch (err) {
      console.error("Failed to issue bond tranche:", err);
    } finally {
      setIssuingBond(false);
    }
  };

  // Action: Collect Compliance Evidence Bundle
  const handleCollectEvidence = async (frameworkId: string = "soc2-type2") => {
    setCollectingEvidence(true);
    try {
      const res = await fetch("/api/security/continuous-compliance/collect-evidence", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ framework_id: frameworkId }),
      });
      if (res.ok) {
        const data = await res.json();
        setComplianceReceipt(data as ContinuousComplianceReceipt);
        await fetchContinuousCompliance();
      }
    } catch (err) {
      console.error("Failed to collect compliance evidence:", err);
    } finally {
      setCollectingEvidence(false);
    }
  };

  // Action: Switch LEO Satellite Uplink
  const handleSwitchSatelliteUplink = async (constellationId: string = "starlink-direct-gen2") => {
    setSwitchingUplink(true);
    try {
      const res = await fetch("/api/infrastructure/satellite-uplink/switch-uplink", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ constellation_id: constellationId, reason: "MANUAL_OPERATIONAL_SWING" }),
      });
      if (res.ok) {
        const data = await res.json();
        setSatelliteReceipt(data as LeoSatelliteSwitchReceipt);
        await fetchSatelliteUplink();
      }
    } catch (err) {
      console.error("Failed to switch satellite uplink:", err);
    } finally {
      setSwitchingUplink(false);
    }
  };

  // Action: Execute Programmatic Share Buyback Tranche
  const handleExecuteBuybackTranche = async (orderId: string = "bb-ord-03") => {
    setExecutingBuyback(true);
    try {
      const res = await fetch("/api/finance/share-buyback/execute-tranche", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ order_id: orderId, amount_usd: 1500000.0 }),
      });
      if (res.ok) {
        const data = await res.json();
        setBuybackReceipt(data as ShareBuybackReceipt);
        await fetchShareBuyback();
      }
    } catch (err) {
      console.error("Failed to execute share buyback tranche:", err);
    } finally {
      setExecutingBuyback(false);
    }
  };

  // Action: Reseed Quantum RNG Entropy Pool
  const handleReseedEntropyPool = async (deviceId: string = "qrng-hw-us-east-1") => {
    setReseedingPool(true);
    try {
      const res = await fetch("/api/security/quantum-rng/reseed-pool", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ source_device_id: deviceId, bytes_to_inject: 268435456 }),
      });
      if (res.ok) {
        const data = await res.json();
        setQuantumReceipt(data as QuantumRngReceipt);
        await fetchQuantumRng();
      }
    } catch (err) {
      console.error("Failed to reseed quantum entropy pool:", err);
    } finally {
      setReseedingPool(false);
    }
  };

  // Action: Optimize Subsea & Immersion Datacenter Cooling Loop
  const handleOptimizeCooling = async (podId: string = "pod-04-alpine-hydro") => {
    setOptimizingCooling(true);
    try {
      const res = await fetch("/api/infrastructure/datacenter-thermal/optimize-cooling", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pod_id: podId, flow_boost_pct: 15 }),
      });
      if (res.ok) {
        const data = await res.json();
        setCoolingReceipt(data as DatacenterCoolingReceipt);
        await fetchDatacenterThermal();
      }
    } catch (err) {
      console.error("Failed to optimize datacenter cooling:", err);
    } finally {
      setOptimizingCooling(false);
    }
  };

  // Action: Execute ATS Secondary Dark Pool Cross Auction
  const handleExecuteCrossAuction = async (price: number = 31.25) => {
    setExecutingCross(true);
    try {
      const res = await fetch("/api/finance/secondary-exchange/cross-auction", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target_midpoint_price: price }),
      });
      if (res.ok) {
        const data = await res.json();
        setExchangeReceipt(data as SecondaryExchangeReceipt);
        await fetchSecondaryExchange();
      }
    } catch (err) {
      console.error("Failed to execute ATS cross auction:", err);
    } finally {
      setExecutingCross(false);
    }
  };

  // Action: Generate Continuous ZK GovCloud Attestation Proof
  const handleGenerateZkProof = async (targetControl: string = "ALL_325_HIGH_CONTROLS") => {
    setGeneratingProof(true);
    try {
      const res = await fetch("/api/security/zk-govcloud/generate-proof", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target_control: targetControl }),
      });
      if (res.ok) {
        const data = await res.json();
        setGovcloudReceipt(data as ZkGovCloudReceipt);
        await fetchZkGovCloud();
      }
    } catch (err) {
      console.error("Failed to generate ZK GovCloud proof:", err);
    } finally {
      setGeneratingProof(false);
    }
  };

  // Action: Align Deep-Space Optical Laser & Lock QKD Channel
  const handleAlignSpaceLaser = async (stationId: string = "gs-atacama-03") => {
    setAligningLaser(true);
    try {
      const res = await fetch("/api/infrastructure/space-quantum-link/align-laser", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ station_id: stationId, target_satellite: "Sage-LEO-Quantum-01" }),
      });
      if (res.ok) {
        const data = await res.json();
        setSpaceAlignmentReceipt(data as SpaceQuantumAlignmentReceipt);
        await fetchSpaceQuantumLink();
      }
    } catch (err) {
      console.error("Failed to align space optical laser:", err);
    } finally {
      setAligningLaser(false);
    }
  };

  // Action: Clear Synthetic IPO Dutch Auction
  const handleClearIpoAuction = async (clearingPrice: number = 34.50) => {
    setClearingIpo(true);
    try {
      const res = await fetch("/api/finance/synthetic-ipo/clear-auction", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ clearing_price: clearingPrice }),
      });
      if (res.ok) {
        const data = await res.json();
        setIpoReceipt(data as SyntheticIpoReceipt);
        await fetchSyntheticIpo();
      }
    } catch (err) {
      console.error("Failed to clear synthetic IPO auction:", err);
    } finally {
      setClearingIpo(false);
    }
  };

  // Action: Attest NVIDIA H100 Confidential AI Enclave
  const handleAttestConfidentialEnclave = async (clusterId: string = "cc-cluster-us-east-h100") => {
    setAttestingAiEnclave(true);
    try {
      const res = await fetch("/api/security/confidential-ai/attest-enclave", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cluster_id: clusterId }),
      });
      if (res.ok) {
        const data = await res.json();
        setConfidentialAiReceipt(data as ConfidentialAiReceipt);
        await fetchConfidentialAi();
      }
    } catch (err) {
      console.error("Failed to attest confidential AI enclave:", err);
    } finally {
      setAttestingAiEnclave(false);
    }
  };

  // Action: Dispatch Orbital Micro-Datacenter Inference Job
  const handleDispatchOrbitalJob = async (nodeId: string = "sat-compute-sspo-01") => {
    setDispatchingOrbitalJob(true);
    try {
      const res = await fetch("/api/infrastructure/orbital-datacenter/dispatch-job", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, workload: "Real-Time Hyperspectral Earth Observation Inference" }),
      });
      if (res.ok) {
        const data = await res.json();
        setOrbitalReceipt(data as OrbitalDatacenterReceipt);
        await fetchOrbitalDatacenter();
      }
    } catch (err) {
      console.error("Failed to dispatch orbital inference job:", err);
    } finally {
      setDispatchingOrbitalJob(false);
    }
  };

  // Action: Rebalance Sovereign FX Carry Syndicate Pool
  const handleRebalanceFxCarry = async (positionId: string = "pos-carry-usd-jpy") => {
    setRebalancingFx(true);
    try {
      const res = await fetch("/api/finance/sovereign-fx/rebalance-pool", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ position_id: positionId }),
      });
      if (res.ok) {
        const data = await res.json();
        setSovereignFxReceipt(data as SovereignFxReceipt);
        await fetchSovereignFx();
      }
    } catch (err) {
      console.error("Failed to rebalance sovereign FX carry pool:", err);
    } finally {
      setRebalancingFx(false);
    }
  };

  // Action: Challenge Neuromorphic Silicon PUF Device
  const handleChallengePufDevice = async (deviceId: string = "puf-dev-us-east-01") => {
    setChallengingPufDevice(true);
    try {
      const res = await fetch("/api/security/neuromorphic-puf/challenge-device", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ device_id: deviceId }),
      });
      if (res.ok) {
        const data = await res.json();
        setPufReceipt(data as NeuromorphicPufReceipt);
        await fetchNeuromorphicPuf();
      }
    } catch (err) {
      console.error("Failed to challenge neuromorphic PUF device:", err);
    } finally {
      setChallengingPufDevice(false);
    }
  };

  // Action: Calibrate FSO Adaptive Optics Beam Alignment
  const handleCalibrateFsoOptics = async (linkId: string = "fso-link-nyse-nj") => {
    setCalibratingFsoOptics(true);
    try {
      const res = await fetch("/api/infrastructure/fso-urban-mesh/calibrate-optics", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ link_id: linkId }),
      });
      if (res.ok) {
        const data = await res.json();
        setFsoReceipt(data as FsoUrbanMeshReceipt);
        await fetchFsoUrbanMesh();
      }
    } catch (err) {
      console.error("Failed to calibrate FSO optics:", err);
    } finally {
      setCalibratingFsoOptics(false);
    }
  };

  // Action: Settle & Retire Sovereign Carbon Credits
  const handleRetireCarbonCredits = async (trancheId: string = "carb-tranche-nordic-hydro", tons: number = 2500) => {
    setRetiringCarbonCredits(true);
    try {
      const res = await fetch("/api/finance/carbon-credit-exchange/retire-credits", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tranche_id: trancheId, tons }),
      });
      if (res.ok) {
        const data = await res.json();
        setCarbonReceipt(data as CarbonCreditReceipt);
        await fetchCarbonCreditExchange();
      }
    } catch (err) {
      console.error("Failed to retire carbon credits:", err);
    } finally {
      setRetiringCarbonCredits(false);
    }
  };

  // Action: Neutralize Hostile Drone Threat
  const handleNeutralizeDroneTarget = async (perimeterId: string = "perim-ashburn-core") => {
    setNeutralizingDrone(true);
    try {
      const res = await fetch("/api/security/drone-defense/neutralize-target", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ perimeter_id: perimeterId }),
      });
      if (res.ok) {
        const data = await res.json();
        setDroneReceipt(data as DroneDefenseReceipt);
        await fetchDroneDefense();
      }
    } catch (err) {
      console.error("Failed to neutralize drone target:", err);
    } finally {
      setNeutralizingDrone(false);
    }
  };

  // Action: Modulate Geothermal Reactor Borehole Turbine
  const handleModulateGeothermalReactor = async (boreholeId: string = "borehole-iceland-bh01", throttlePct: number = 100.0) => {
    setModulatingReactor(true);
    try {
      const res = await fetch("/api/infrastructure/geothermal-datacenter/modulate-reactor", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ borehole_id: boreholeId, throttle_pct: throttlePct }),
      });
      if (res.ok) {
        const data = await res.json();
        setGeothermalReceipt(data as GeothermalReceipt);
        await fetchGeothermalDatacenter();
      }
    } catch (err) {
      console.error("Failed to modulate geothermal reactor:", err);
    } finally {
      setModulatingReactor(false);
    }
  };

  // Action: Trigger Cat Bond Parametric Evaluation
  const handleTriggerParametricPayout = async (bondId: string = "cat-bond-subsea-cut") => {
    setTriggeringParametric(true);
    try {
      const res = await fetch("/api/finance/cat-bond-syndicate/trigger-parametric", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ bond_id: bondId }),
      });
      if (res.ok) {
        const data = await res.json();
        setCatBondReceipt(data as CatBondReceipt);
        await fetchCatBondSyndicate();
      }
    } catch (err) {
      console.error("Failed to trigger cat bond parametric evaluation:", err);
    } finally {
      setTriggeringParametric(false);
    }
  };

  // Action: Neutralize Subsea Acoustic/Tamper Threat
  const handleNeutralizeSubseaThreat = async (cableId: string = "cable-tat-14-north") => {
    setNeutralizingSubsea(true);
    try {
      const res = await fetch("/api/security/subsea-sonar/neutralize-threat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cable_id: cableId, acoustic_signature: "AUTONOMOUS_UUV_TAMPER_ALERT" }),
      });
      if (res.ok) {
        const data = await res.json();
        setSubseaReceipt(data as SubseaSonarReceipt);
        await fetchSubseaSonar();
      }
    } catch (err) {
      console.error("Failed to neutralize subsea threat:", err);
    } finally {
      setNeutralizingSubsea(false);
    }
  };

  // Action: Modulate MHD Seawater Cryo Convection Pump
  const handleModulateMhdPump = async (podId: string = "pod-mhd-abyssal-01", targetB: number = 8.8) => {
    setModulatingMhd(true);
    try {
      const res = await fetch("/api/infrastructure/mhd-cryo-datacenter/modulate-pump", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pod_id: podId, target_magnetic_field_tesla: targetB }),
      });
      if (res.ok) {
        const data = await res.json();
        setMhdReceipt(data as MhdPumpReceipt);
        await fetchMhdCryo();
      }
    } catch (err) {
      console.error("Failed to modulate MHD pump:", err);
    } finally {
      setModulatingMhd(false);
    }
  };

  // Action: Rebalance Sovereign CDS Variation Margin
  const handleRebalanceCdsMargin = async (swapId: string = "cds-g10-sovereign-basket", marginUsd: number = 15000000.0) => {
    setRebalancingCds(true);
    try {
      const res = await fetch("/api/finance/sovereign-cds-clearing/rebalance-margin", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ swap_id: swapId, variation_margin_usd: marginUsd }),
      });
      if (res.ok) {
        const data = await res.json();
        setCdsReceipt(data as SovereignCdsReceipt);
        await fetchSovereignCds();
      }
    } catch (err) {
      console.error("Failed to rebalance CDS margin:", err);
    } finally {
      setRebalancingCds(false);
    }
  };

  // Action: Task Stratospheric HAPS Orbit Reconnaissance
  const handleTaskHapsOrbit = async (platformId: string = "haps-station-alpha-va", corridor: string = "Ashburn Hyperscale East Coast Corridor") => {
    setTaskingHaps(true);
    try {
      const res = await fetch("/api/security/haps-surveillance/task-orbit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ platform_id: platformId, target_corridor: corridor }),
      });
      if (res.ok) {
        const data = await res.json();
        setHapsReceipt(data as HapsTaskReceipt);
        await fetchHapsSurveillance();
      }
    } catch (err) {
      console.error("Failed to task HAPS orbit:", err);
    } finally {
      setTaskingHaps(false);
    }
  };

  // Action: Modulate Fusion Tokamak Toroidal Plasma
  const handleModulateTokamakPlasma = async (reactorId: string = "reactor-torus-alpha-01", throttlePct: number = 105.0) => {
    setModulatingFusion(true);
    try {
      const res = await fetch("/api/infrastructure/fusion-tokamak/modulate-plasma", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reactor_id: reactorId, throttle_pct: throttlePct }),
      });
      if (res.ok) {
        const data = await res.json();
        setFusionReceipt(data as FusionTokamakReceipt);
        await fetchFusionTokamak();
      }
    } catch (err) {
      console.error("Failed to modulate fusion tokamak:", err);
    } finally {
      setModulatingFusion(false);
    }
  };

  // Action: Settle Cross-Border CBDC Atomic RTGS Transfer
  const handleSettleCbdcTransfer = async (corridorId: string = "corridor-usd-fednow-eur", amountUsd: number = 50000000.0) => {
    setSettlingCbdc(true);
    try {
      const res = await fetch("/api/finance/cbdc-liquidity/settle-transfer", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ corridor_id: corridorId, transfer_amount_usd: amountUsd }),
      });
      if (res.ok) {
        const data = await res.json();
        setCbdcReceipt(data as CbdcTransferReceipt);
        await fetchCbdcLiquidity();
      }
    } catch (err) {
      console.error("Failed to settle CBDC transfer:", err);
    } finally {
      setSettlingCbdc(false);
    }
  };

  // Action: Compensate Atmospheric Beam
  const handleCompensateLidarBeam = async (stationId: string = "lidar-station-maunakea", actuators: number = 4096) => {
    setCompensatingLidar(true);
    try {
      const res = await fetch("/api/security/atmospheric-lidar/compensate-beam", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ station_id: stationId, deformable_actuators: actuators }),
      });
      if (res.ok) {
        const data: LidarCompensationReceipt = await res.json();
        setLidarReceipt(data);
      }
    } catch (err) {
      console.error("Compensate beam failed", err);
    } finally {
      setCompensatingLidar(false);
    }
  };

  // Action: Pulse Antimatter Microfusion Turbine
  const handlePulseAntimatterTurbine = async (trapId: string = "penning-trap-alpha-cern", count: number = 1500000000.0) => {
    setPulsingAntimatter(true);
    try {
      const res = await fetch("/api/infrastructure/antimatter-trap/pulse-turbine", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ trap_id: trapId, positron_annihilation_count: count }),
      });
      if (res.ok) {
        const data: AntimatterPulseReceipt = await res.json();
        setAntimatterReceipt(data);
      }
    } catch (err) {
      console.error("Pulse antimatter turbine failed", err);
    } finally {
      setPulsingAntimatter(false);
    }
  };

  // Action: Rebalance Sovereign Wealth Portfolio
  const handleRebalanceSwfPortfolio = async (allocationId: string = "swf-alloc-critical-minerals", amountUsd: number = 3800000000.0) => {
    setRebalancingSwf(true);
    try {
      const res = await fetch("/api/finance/sovereign-wealth/rebalance-portfolio", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ allocation_id: allocationId, rebalance_amount_usd: amountUsd }),
      });
      if (res.ok) {
        const data: SwfRebalanceReceipt = await res.json();
        setSwfReceipt(data);
      }
    } catch (err) {
      console.error("Rebalance SWF portfolio failed", err);
    } finally {
      setRebalancingSwf(false);
    }
  };

  // Action: Steer SBSP Microwave Beam
  const handleSteerRectennaBeam = async (arrayId: string = "rectenna-mojave-alpha", shiftDeg: number = 14.8) => {
    setSteeringRectenna(true);
    try {
      const res = await fetch("/api/infrastructure/space-solar-rectenna/steer-beam", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ array_id: arrayId, phase_shift_deg: shiftDeg }),
      });
      if (res.ok) {
        const data: RectennaSteerReceipt = await res.json();
        setRectennaReceipt(data);
      }
    } catch (err) {
      console.error("Steer rectenna beam failed", err);
    } finally {
      setSteeringRectenna(false);
    }
  };

  // Action: Live Post-Quantum Key Re-Ratchet
  const handleReratchetPqcKeys = async (algorithmId: string = "pqc-algo-kyber-1024") => {
    setReratchetingPqc(true);
    try {
      const res = await fetch("/api/security/quantum-cryptanalytic/re-ratchet", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ algorithm_id: algorithmId }),
      });
      if (res.ok) {
        const data: PqcReratchetReceipt = await res.json();
        setPqcReceipt(data);
      }
    } catch (err) {
      console.error("PQC key re-ratchet failed", err);
    } finally {
      setReratchetingPqc(false);
    }
  };

  // Action: Settle DAC Synthetic Fuel Delivery Contract
  const handleSettleFuelContract = async (refineryId: string = "dac-refinery-reykjavik", barrelCount: number = 5000.0) => {
    setSettlingFuel(true);
    try {
      const res = await fetch("/api/finance/carbon-negative-fuel/settle-contract", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refinery_id: refineryId, barrels: barrelCount }),
      });
      if (res.ok) {
        const data: SynFuelReceipt = await res.json();
        setSynFuelReceipt(data);
      }
    } catch (err) {
      console.error("Settle fuel contract failed", err);
    } finally {
      setSettlingFuel(false);
    }
  };

  // Action: Scan Terahertz Airspace
  const handleScanTerahertzAirspace = async (apertureId: string = "thz-aperture-thule", sector: string = "Arctic High-Latitude Ingress Corridor") => {
    setScanningThz(true);
    try {
      const res = await fetch("/api/security/terahertz-stealth-radar/scan-airspace", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ aperture_id: apertureId, scan_sector: sector }),
      });
      if (res.ok) {
        const data: TerahertzScanReceipt = await res.json();
        setThzReceipt(data);
      }
    } catch (err) {
      console.error("Terahertz airspace scan failed", err);
    } finally {
      setScanningThz(false);
    }
  };

  // Action: Modulate Stellarator 3D Coils
  const handleModulateStellarator = async (coilId: string = "coil-modular-twist-alpha", shearCorrection: number = 2.4) => {
    setModulatingStellarator(true);
    try {
      const res = await fetch("/api/infrastructure/stellarator-hypergrid/modulate-stellarator", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ coil_id: coilId, shear_correction_pct: shearCorrection }),
      });
      if (res.ok) {
        const data: StellaratorReceipt = await res.json();
        setStellaratorReceipt(data);
      }
    } catch (err) {
      console.error("Stellarator modulation failed", err);
    } finally {
      setModulatingStellarator(false);
    }
  };

  // Action: Execute Carbon Repo Liquidity Operation
  const handleExecuteCarbonRepo = async (facilityId: string = "repo-gsib-overnight-a", amountUsd: number = 75000000.0) => {
    setExecutingRepo(true);
    try {
      const res = await fetch("/api/finance/programmable-carbon-repo/execute-repo", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, repo_amount_usd: amountUsd }),
      });
      if (res.ok) {
        const data: CarbonRepoReceipt = await res.json();
        setRepoReceipt(data);
      }
    } catch (err) {
      console.error("Carbon repo execution failed", err);
    } finally {
      setExecutingRepo(false);
    }
  };

  // Action: Buffer Quantum Keys in Space Memory
  const handleBufferQuantumKeys = async (nodeId: string = "sqm-node-leo-alpha", keyBits: number = 4096) => {
    setBufferingKeys(true);
    try {
      const res = await fetch("/api/security/space-quantum-memory/buffer-keys", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, key_bits: keyBits }),
      });
      if (res.ok) {
        const data: SpaceQuantumMemoryReceipt = await res.json();
        setSqmReceipt(data);
      }
    } catch (err) {
      console.error("Buffer quantum keys failed", err);
    } finally {
      setBufferingKeys(false);
    }
  };

  // Action: Modulate Supercritical Magma Turbine
  const handleModulateSupercriticalTurbine = async (wellId: string = "well-reykjanes-deep-01", flowRate: number = 65.0) => {
    setModulatingTurbine(true);
    try {
      const res = await fetch("/api/infrastructure/geothermal-supercritical/modulate-turbine", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ well_id: wellId, flow_rate_kg_s: flowRate }),
      });
      if (res.ok) {
        const data: GeothermalSupercriticalReceipt = await res.json();
        setGeoSuperReceipt(data);
      }
    } catch (err) {
      console.error("Supercritical turbine modulation failed", err);
    } finally {
      setModulatingTurbine(false);
    }
  };

  // Action: Settle Sovereign Gold DvP
  const handleSettleGoldDvp = async (vaultId: string = "vault-bank-of-england-01", amountUsd: number = 125000000.0) => {
    setSettlingGoldDvp(true);
    try {
      const res = await fetch("/api/finance/sovereign-gold-tokenization/settle-dvp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd }),
      });
      if (res.ok) {
        const data: GoldDvpReceipt = await res.json();
        setGoldReceipt(data);
      }
    } catch (err) {
      console.error("Sovereign gold DvP settlement failed", err);
    } finally {
      setSettlingGoldDvp(false);
    }
  };

  // Action: Recalibrate Soliton Fiber Ring
  const handleRecalibrateSoliton = async (cableId: string = "cable-transpac-unity-01", bias: number = 12.4) => {
    setRecalibratingSoliton(true);
    try {
      const res = await fetch("/api/security/dark-fiber-soliton/recalibrate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cable_id: cableId, pulse_bias_mw: bias }),
      });
      if (res.ok) {
        const data: DarkFiberSolitonReceipt = await res.json();
        setSolitonReceipt(data);
      }
    } catch (err) {
      console.error("Soliton recalibration failed", err);
    } finally {
      setRecalibratingSoliton(false);
    }
  };

  // Action: Demagnetize CADR Cryo Stage
  const handleDemagnetizeCryo = async (stageId: string = "cadr-stage-15mk-faa", rampRate: number = 0.25) => {
    setDemagnetizingCryo(true);
    try {
      const res = await fetch("/api/infrastructure/magnetocaloric-cryo/demagnetize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ stage_id: stageId, field_ramp_t_per_s: rampRate }),
      });
      if (res.ok) {
        const data: MagnetocaloricCryoReceipt = await res.json();
        setCryoReceipt(data);
      }
    } catch (err) {
      console.error("Cryo demagnetization failed", err);
    } finally {
      setDemagnetizingCryo(false);
    }
  };

  // Action: Execute Sovereign Lithium Reserve Swap
  const handleExecuteLithiumSwap = async (facilityId: string = "lithium-depot-nevada-01", amountUsd: number = 150000000.0) => {
    setExecutingLithiumSwap(true);
    try {
      const res = await fetch("/api/finance/sovereign-lithium-reserve/execute-swap", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, swap_amount_usd: amountUsd }),
      });
      if (res.ok) {
        const data: SovereignLithiumReceipt = await res.json();
        setLithiumReceipt(data);
      }
    } catch (err) {
      console.error("Lithium reserve swap failed", err);
    } finally {
      setExecutingLithiumSwap(false);
    }
  };

  // Action: Sweep Gravitational Airspace
  const handleSweepGravitationalAirspace = async (apertureId: string = "grav-sat-lagrange-l1", sector: string = "Cislunar High-Mass Transit Vector") => {
    setSweepingGravAirspace(true);
    try {
      const res = await fetch("/api/security/gravitational-gradient-radar/sweep-airspace", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ aperture_id: apertureId, sector }),
      });
      if (res.ok) {
        const data: GravRadarReceipt = await res.json();
        setGravRadarReceipt(data);
      }
    } catch (err) {
      console.error("Gravitational sweep failed", err);
    } finally {
      setSweepingGravAirspace(false);
    }
  };

  // Action: Dispatch PHES Transient Power
  const handleDispatchPhesPower = async (facilityId: string = "phes-cavern-norway-01", dispatchMw: number = 300.0) => {
    setDispatchingHydroPower(true);
    try {
      const res = await fetch("/api/infrastructure/micro-hydro-pumped-storage/dispatch-power", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ facility_id: facilityId, dispatch_mw: dispatchMw }),
      });
      if (res.ok) {
        const data: MicroHydroReceipt = await res.json();
        setHydroReceipt(data);
      }
    } catch (err) {
      console.error("PHES dispatch failed", err);
    } finally {
      setDispatchingHydroPower(false);
    }
  };

  // Action: Settle Lunar Helium-3 Forward
  const handleSettleHe3Forward = async (vaultId: string = "he3-vault-shackleton-01", amountUsd: number = 100000000.0, he3Kg: number = 10.0) => {
    setSettlingHe3Forward(true);
    try {
      const res = await fetch("/api/finance/sovereign-helium3-depository/settle-forward", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, he3_kg_allocated: he3Kg }),
      });
      if (res.ok) {
        const data: Helium3ClearingReceipt = await res.json();
        setHe3Receipt(data);
      }
    } catch (err) {
      console.error("Helium-3 clearing failed", err);
    } finally {
      setSettlingHe3Forward(false);
    }
  };

  // Action: Synchronize Quantum Entangled Optical Clock Mesh
  const handleSyncQuantumClock = async (nodeId: string = "clock-node-boulder-nist", targetHeightMm: number = 1.5) => {
    setSyncingClockMesh(true);
    try {
      const res = await fetch("/api/security/quantum-entangled-clock/synchronize-mesh", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ node_id: nodeId, target_geoid_height_mm: targetHeightMm }),
      });
      if (res.ok) {
        const data: QuantumClockReceipt = await res.json();
        setClockReceipt(data);
      }
    } catch (err) {
      console.error("Optical clock sync failed", err);
    } finally {
      setSyncingClockMesh(false);
    }
  };

  // Action: Inject Subsea CO2 into Basalt Formation
  const handleInjectCo2Basalt = async (wellId: string = "wellhead-reykjanes-ridge-01", injectedTons: number = 5000.0) => {
    setInjectingCo2(true);
    try {
      const res = await fetch("/api/infrastructure/subsea-co2-mineralization/inject-co2", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ well_id: wellId, injected_tons: injectedTons }),
      });
      if (res.ok) {
        const data: SubseaCo2Receipt = await res.json();
        setCo2Receipt(data);
      }
    } catch (err) {
      console.error("Subsea CO2 injection failed", err);
    } finally {
      setInjectingCo2(false);
    }
  };

  // Action: Settle Permanent Magnet Offtake
  const handleSettleNeodymiumOfftake = async (vaultId: string = "ndfeb-depot-rotterdam-01", amountUsd: number = 85000000.0, tons: number = 212.5) => {
    setSettlingNeodymiumOfftake(true);
    try {
      const res = await fetch("/api/finance/sovereign-neodymium-depository/settle-offtake", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ vault_id: vaultId, settlement_usd: amountUsd, ndfeb_metric_tons: tons }),
      });
      if (res.ok) {
        const data: NeodymiumOfftakeReceipt = await res.json();
        setNeodymiumReceipt(data);
      }
    } catch (err) {
      console.error("Neodymium offtake settlement failed", err);
    } finally {
      setSettlingNeodymiumOfftake(false);
    }
  };


  const filteredLeaks = leaks.filter((leak) => {
    if (selectedDomainFilter === "ALL") return true;
    return leak.domain === selectedDomainFilter;
  });

  const filteredCampaigns = campaigns.filter((camp) => {
    if (selectedSinkholeDomain === "ALL") return true;
    return camp.domain === selectedSinkholeDomain;
  });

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
      </div>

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

    </div>
  );
}
