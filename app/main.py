import asyncio
from contextlib import asynccontextmanager
from typing import Any, cast

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from app.core.config import settings
from app.core.database import init_db

# ---------------------
# Observability
# ---------------------
from app.core.observability import logger, setup_sentry
from app.core.telemetry import TracingMiddleware
from app.middleware.audit import AuditLogMiddleware
from app.middleware.security import SecurityHeadersMiddleware
from app.routers import (
    adversary_routes,
    adversary_link_graph_routes,
    agent_routes,
    ai_chat_routes,
    ai_command_routes,
    ai_depoison_routes,
    ai_immune_routes,
    ai_soc_routes,
    ai_spm_routes,
    airgap_exploit_routes,
    airgap_llm_guard_routes,
    alcubierre_lentz_warp_routes,
    algebraic_qft_routes,
    altermagnetic_supergrid_routes,
    amplituhedron_scattering_routes,
    antimatter_containment_routes,
    antimatter_fusion_routes,
    anyon_braiding_routes,
    api_shield_routes,
    apikey_routes,
    apt_attribution_routes,
    asm_routes,
    asset_routes,
    asymptotic_safety_routes,
    atomic_clock_routes,
    atomic_redteam_routes,
    auth_routes,
    autofix_routes,
    axion_haloscope_routes,
    beilinson_drinfeld_routes,
    berry_curvature_routes,
    billing_routes,
    bgg_category_o_routes,
    board_dossier_routes,
    bgp_failover_routes,
    fibonacci_anyon_braiding_routes,
    binary_deobfuscator_routes,
    bloch_schwinger_routes,
    bloodhound_routes,
    bv_brst_routes,
    calabi_yau_routes,
    canary_fabric_routes,
    carrollian_holography_routes,
    cart_routes,
    cas_redteam_swarm_routes,
    casimir_sagnac_routes,
    casimir_vacuum_routes,
    cauchy_chronology_routes,
    causal_set_lattice_routes,
    celestial_holography_routes,
    centesimal_quantum_gravity_routes,
    cft_defect_bcft_routes,
    chern_simons_tqft_routes,
    chromatic_morava_routes,
    ci_routes,
    cislunar_relay_routes,
    cryogenic_flux_qubit_routes,
    cloud_forensics_routes,
    cluster_associahedron_routes,
    cluster_federation_routes,
    cognitive_ew_routes,
    complexity_holography_routes,
    condensed_liquid_routes,
    conformal_bootstrap_routes,
    consensus_routes,
    copilot_routes,
    cosmic_censorship_routes,
    counter_quantum_routes,
    crossplane_mesh_routes,
    cspm_routes,
    cti_routes,
    d3fend_routes,
    d3fend_alignment_routes,
    dark_energy_routes,
    darkweb_radar_routes,
    darkweb_sinkhole_routes,
    dbrane_tadpole_routes,
    deception_routes,
    deep_analysis_routes,
    deep_crustal_mhd_routes,
    deep_space_laser_routes,
    derived_symplectic_routes,
    desitter_repulsion_routes,
    donaldson_thomas_routes,
    drone_swarm_shield_routes,
    ds_static_patch_routes,
    dspm_routes,
    easm_routes,
    ebpf_routes,
    ebpf_policy_routes,
    email_report_routes,
    enclave_attestation_routes,
    enclave_routes,
    entanglement_wedge_routes,
    enterprise_routes,
    enterprise_war_drill_routes,
    er_bridge_routes,
    ergosphere_spin_routes,
    everett_branch_routes,
    explain_routes,
    factorization_homology_routes,
    false_vacuum_routes,
    fibonacci_anyon_routes,
    firmware_attestation_routes,
    floer_novikov_routes,
    forensics_routes,
    fukaya_floer_routes,
    gdpr_routes,
    geomagnetic_shield_routes,
    global_panopticon_routes,
    geometric_langlands_routes,
    geometric_satake_routes,
    gravitational_seismic_routes,
    happy_holographic_routes,
    haps_stratosphere_routes,
    higher_form_twogroup_routes,
    hitchin_moduli_routes,
    homotopy_univalence_routes,
    horava_lifshitz_routes,
    hypersonic_defense_routes,
    hyperspectral_interceptor_routes,
    iac_drift_routes,
    incident_routes,
    industrial_scada_routes,
    infinity_cobordism_routes,
    inflaton_reheating_routes,
    infrastructure_routes,
    integration_routes,
    intelligence_hub_routes,
    intergrid_failover_routes,
    intrusion_routes,
    itdr_routes,
    jt_wormhole_routes,
    kagome_supergrid_routes,
    khovanov_foam_routes,
    khovanov_rozansky_routes,
    kms_hsm_routes,
    ktheory_dbrane_routes,
    kugelblitz_hawking_routes,
    kyber_mesh_vpn_routes,
    labyrinth_honeynet_routes,
    m_theory_g2_routes,
    magneto_inertial_fusion_routes,
    magnetosphere_dynamo_routes,
    majorana_supergrid_routes,
    majorana_supergrid_power_routes,
    malware_routes,
    mantle_geoneutrino_routes,
    marine_sonar_routes,
    matrix_bfss_routes,
    mera_tensor_routes,
    mfa_routes,
    mhd_plasma_stealth_routes,
    micro_hotpatch_routes,
    mirror_symmetry_routes,
    modular_bootstrap_routes,
    monopole_battery_routes,
    motivic_galois_routes,
    muon_tomography_routes,
    neural_bci_routes,
    neuromorphic_snn_routes,
    neutrino_array_routes,
    non_invertible_symtft_routes,
    noncommutative_spacetime_routes,
    notification_routes,
    novikov_geodesic_routes,
    operadic_bar_cobar_routes,
    orbital_debris_routes,
    orbital_hpm_routes,
    orbital_laser_routes,
    org_routes,
    p_adic_holography_routes,
    password_routes,
    payment_routes,
    pilot_deployment_routes,
    perverse_sheaf_routes,
    photonic_quantum_routes,
    polariton_supergrid_routes,
    plasma_shield_routes,
    posture_routes,
    pqc_routes,
    qkd_space_mesh_routes,
    quantum_cohomology_routes,
    quantum_extremal_island_routes,
    quantum_gravitational_routes,
    quantum_thermoelectric_routes,
    quantum_yangian_routes,
    randall_sundrum_routes,
    ransomware_routes,
    redteam_cluster_routes,
    redteam_routes,
    redteam_pop_campaign_routes,
    regulatory_commander_routes,
    report_routes,
    revops_outreach_routes,
    resurgence_transseries_routes,
    rule_synthesizer_routes,
    ryu_takayanagi_routes,
    sbom_vex_routes,
    scan_routes,
    schedule_routes,
    schwinger_vacuum_routes,
    sdn_shield_routes,
    sensor_mesh_routes,
    series_a_routes,
    simulation_routes,
    singularity_containment_routes,
    soc_playbook_routes,
    soc2_evidence_routes,
    skyrmion_instanton_routes,
    solar_sail_laser_routes,
    space_ground_qkd_routes,
    spectral_scheme_routes,
    spin_caloritronic_routes,
    spin_foam_routes,
    sso_routes,
    string_field_theory_routes,
    subfactor_jones_routes,
    subsea_cable_routes,
    supply_chain_routes,
    swampland_wgc_routes,
    syk_chaos_routes,
    tachyon_horizon_routes,
    telecom_5g_routes,
    term_sheet_routes,
    disaster_simulation_routes,
    series_a_settlement_routes,
    stix_taxii_routes,
    soc_incident_escalation_routes,
    synthetic_traffic_routes,
    investor_data_room_routes,
    bgp_geo_diverter_routes,
    quarterly_investor_report_routes,
    hardware_enclave_routes,
    soc2_auditor_room_routes,
    post_quantum_lattice_routes,
    rpki_roa_guard_routes,
    edge_ai_waf_routes,
    sovereign_hsm_routes,
    esop_liquidity_routes,
    ebpf_microsegmentation_routes,
    global_db_shard_routes,
    series_b_s1_routes,
    dspm_leak_routes,
    finops_governor_routes,
    mna_vdr_routes,
    autonomous_redteam_routes,
    multicloud_wan_routes,
    algorithmic_dividend_routes,
    firmware_rot_routes,
    k8s_fleet_routes,
    sovereign_bond_routes,
    continuous_compliance_routes,
    leo_satellite_uplink_routes,
    share_buyback_routes,
    quantum_rng_routes,
    datacenter_thermal_routes,
    secondary_exchange_routes,
    zk_govcloud_routes,
    space_quantum_link_routes,
    synthetic_ipo_routes,
    confidential_ai_routes,
    orbital_datacenter_routes,
    sovereign_fx_carry_routes,
    neuromorphic_puf_routes,
    fso_urban_mesh_routes,
    carbon_credit_exchange_routes,
    drone_defense_routes,
    geothermal_datacenter_routes,
    cat_bond_syndicate_routes,
    subsea_sonar_routes,
    mhd_cryo_datacenter_routes,
    sovereign_cds_clearing_routes,
    haps_surveillance_routes,
    fusion_tokamak_routes,
    cbdc_liquidity_routes,
    atmospheric_lidar_routes,
    antimatter_trap_routes,
    sovereign_wealth_routes,
    space_solar_rectenna_routes,
    quantum_cryptanalytic_routes,
    carbon_negative_fuel_routes,
    terahertz_stealth_radar_routes,
    stellarator_hypergrid_routes,
    programmable_carbon_repo_routes,
    space_quantum_memory_routes,
    geothermal_supercritical_routes,
    sovereign_gold_tokenization_routes,
    dark_fiber_soliton_routes,
    magnetocaloric_cryo_routes,
    sovereign_lithium_reserve_routes,
    gravitational_gradient_radar_routes,
    micro_hydro_pumped_storage_routes,
    sovereign_helium3_depository_routes,
    quantum_entangled_clock_routes,
    subsea_co2_mineralization_routes,
    sovereign_neodymium_depository_routes,
    neutrino_flux_tomography_routes,
    orbital_space_elevator_routes,
    sovereign_cobalt_nickel_depository_routes,
    photonic_topological_qkd_routes,
    stratospheric_aerosol_albedo_routes,
    sovereign_platinum_iridium_depository_routes,
    hfgw_cryptographic_routes,
    hypersonic_waverider_routes,
    sovereign_lunar_ice_routes,
    antimatter_graser_routes,
    laser_thermal_propulsion_routes,
    sovereign_asteroid_clearing_routes,
    casimir_vacuum_entropy_routes,
    planetary_magnetosphere_routes,
    sovereign_fusion_fuel_routes,
    muon_tomography_routes,
    oneill_cylinder_routes,
    interplanetary_bond_routes,
    tachyon_telemetry_routes,
    dyson_swarm_routes,
    interstellar_currency_routes,
    warp_metric_perimeter_routes,
    planetary_core_thermoelectric_routes,
    kardashev_futures_exchange_routes,
    centennial_panopticon_routes,
    shkadov_stellar_thruster_routes,
    intergalactic_reserve_routes,
    wormhole_transit_routes,
    matrioshka_brain_routes,
    galactic_qkd_routes,
    interstellar_entropy_dao_routes,
    galactic_core_hypergrid_routes,
    tachyonic_causal_perimeter_routes,
    trans_galactic_wealth_fund_routes,
    stellar_crucible_routes,
    vacuum_decay_sentinel_routes,
    syndicated_debt_exchange_routes,
    cosmic_string_lens_routes,
    ctc_firewall_routes,
    dark_matter_halo_dao_routes,
    quantum_foam_fabric_routes,
    tachyon_anti_entropy_shield_routes,
    universal_expansion_clearinghouse_routes,
    topological_quantum_memory_routes,
    vacuum_birefringence_cloak_routes,
    cosmic_neutrino_dex_routes,
    holographic_rg_flow_routes,
    quantum_anomalous_hall_routes,
    pbh_evaporation_clearinghouse_routes,
    axion_string_backbone_routes,
    unparticle_sentinel_routes,
    nuclear_pasta_dao_routes,
    gravitational_wave_interferometer_routes,
    non_abelian_braid_sentinel_routes,
    baryon_asymmetry_dao_routes,
    quantum_hall_skyrmion_routes,
    chiral_anomaly_wzw_routes,
    cosmic_reionization_21cm_routes,
    quantum_spin_liquid_routes,
    noncommutative_geometry_routes,
    cosmic_inflation_tensor_routes,
    topological_crystalline_insulator_routes,
    supergravity_green_schwarz_routes,
    bec_dark_energy_routes,
    hoti_bismuth_routes,
    scft_bootstrap_routes,
    cosmic_neutrino_relic_routes,
    majorana_nanowire_routes,
    supersymmetric_localization_routes,
    pbh_cluster_merger_routes,
    fibonacci_braid_routes,
    kerr_cft_sentinel_routes,
    hawking_area_dao_routes,
    ryu_takayanagi_routes,
    wald_entropy_routes,
    cosmic_censorship_routes,
    modular_kms_routes,
    casimir_polder_routes,
    chiral_anomaly_routes,
    grover_oracle_routes,
    aharonov_bohm_routes,
    penrose_process_routes,
    berry_holonomic_routes,
    wheeler_eraser_routes,
    hawking_evaporation_routes,
    bec_superfluid_routes,
    fqhe_anyonic_routes,
    holo_screening_routes,
    anyon_topological_routes,
    majorana_parity_routes,
    ryu_takayanagi_dao_routes,
    topological_defect_routes,
    chiral_abj_routes,
    swampland_cobordism_routes,
    spinor_bec_routes,
    witten_dyon_routes,
    modave_attractor_routes,
    lsm_spinon_routes,
    jackiw_rebbi_routes,
    sen_entropy_routes,
    laughlin_quasiparticle_routes,
    goldstone_wilczek_routes,
    mock_modular_routes,
    derived_morita_routes,
    aps_boundary_routes,
    drinfeld_center_routes,
    moore_read_routes,
    tknn_chern_routes,
    osv_topological_routes,
    kitaev_honeycomb_routes,
    axion_wilczek_routes,
    vafa_witten_routes,
    haag_kastler_routes,
    seiberg_witten_routes,
    nekrasov_instanton_routes,
    fukaya_category_routes,
    khovanov_homology_routes,
    donaldson_thomas_routes,
    morava_k_theory_routes,
    aps_eta_routes,
    grothendieck_serre_routes,
    voevodsky_slice_routes,
    connes_spectral_routes,
    geometric_langlands_routes,
    lurie_topos_routes,
    kontsevich_formality_routes,
    wrt_tqft_routes,
    tenant_isolation_routes,
    tenant_portal_routes,
    telemetry_routes,
    teleparallel_gravity_routes,
    threat_hunting_routes,
    threat_hunting_swarm_routes,
    threat_modeling_routes,
    time_crystal_routes,
    tmf_cohomology_routes,
    tannakian_motivic_routes,
    topos_grothendieck_routes,
    twisted_supergrid_routes,
    twistor_holonomy_routes,
    unruh_rindler_routes,
    web3_security_routes,
    webhook_routes,
    weyl_supergrid_routes,
    workload_identity_routes,
    ws_routes,
    zkp_routes,
    ztna_routes,
)
from app.services.warroom_service import warroom_manager

setup_sentry()

# ---------------------
# Rate Limiter
# ---------------------
from app.core.rate_limit import limiter


# ---------------------
# Lifespan (startup/shutdown)
# ---------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting SageAI Security Scanner...")

    # Production config validation
    errors = settings.validate_production()
    for err in errors:
        logger.critical(f"⛔ {err}")
    if any("CRITICAL" in e for e in errors):
        raise RuntimeError(
            "Production config validation failed. Fix critical errors above."
        )

    await init_db()
    logger.info("✅ Database schema verified (v2.0)")

    # Start War Room Manager
    asyncio.create_task(warroom_manager.start())
    logger.info("📡 War Room Manager started (background)")

    yield
    logger.info("👋 Shutting down SageAI v2.0")


# ---------------------
# App
# ---------------------
app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Attack Surface Management & Security Platform",
    version="2.0.0",
    lifespan=lifespan,
    docs_url=None if settings.is_production else "/docs",
    redoc_url=None if settings.is_production else "/redoc",
    openapi_url=None if settings.is_production else "/openapi.json",
)

# Rate limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, cast(Any, _rate_limit_exceeded_handler))
app.add_middleware(SlowAPIMiddleware)

# CORS — uses configurable origins, not wildcard
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security headers (HSTS, CSP, X-Frame-Options)
app.add_middleware(SecurityHeadersMiddleware)

# Distributed tracing & W3C traceparent propagation
app.add_middleware(TracingMiddleware)

# GDPR-compliant audit logging
app.add_middleware(AuditLogMiddleware)


# Prometheus metrics (exposes /metrics endpoint)
try:
    from prometheus_fastapi_instrumentator import Instrumentator

    Instrumentator(
        should_group_status_codes=True,
        should_ignore_untemplated=True,
        excluded_handlers=["/metrics", "/"],
    ).instrument(app).expose(app, endpoint="/metrics", tags=["Monitoring"])
    logger.info("📊 Prometheus metrics enabled at /metrics")
except ImportError:
    logger.warning(
        "⚠️  prometheus-fastapi-instrumentator not installed — metrics disabled"
    )


# ---------------------
# Request Logging Middleware
# ---------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"➡️  {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"⬅️  {request.method} {request.url.path} → {response.status_code}")
    return response


# ---------------------
# Routers
# ---------------------
app.include_router(auth_routes.router)
app.include_router(scan_routes.router)
app.include_router(report_routes.router)
app.include_router(revops_outreach_routes.router)
app.include_router(explain_routes.router)
app.include_router(org_routes.router)
app.include_router(apikey_routes.router)
app.include_router(webhook_routes.router)
app.include_router(billing_routes.router)
app.include_router(board_dossier_routes.router)
app.include_router(schedule_routes.router)
app.include_router(mfa_routes.router)
app.include_router(password_routes.router)
app.include_router(ws_routes.router)
app.include_router(ai_chat_routes.router)
app.include_router(ai_command_routes.router)
app.include_router(integration_routes.router)
app.include_router(infrastructure_routes.router)
app.include_router(enterprise_war_drill_routes.router)
app.include_router(soc_playbook_routes.router)
app.include_router(ebpf_policy_routes.router)
app.include_router(soc2_evidence_routes.router)
app.include_router(tenant_isolation_routes.router)
app.include_router(d3fend_alignment_routes.router)
app.include_router(pilot_deployment_routes.router)
app.include_router(sensor_mesh_routes.router)
app.include_router(tenant_portal_routes.router)
app.include_router(series_a_routes.router)
app.include_router(global_panopticon_routes.router)
app.include_router(darkweb_sinkhole_routes.router)
app.include_router(adversary_link_graph_routes.router)
app.include_router(bgp_failover_routes.router)
app.include_router(term_sheet_routes.router)
app.include_router(disaster_simulation_routes.router)
app.include_router(series_a_settlement_routes.router)
app.include_router(stix_taxii_routes.router)
app.include_router(autofix_routes.router)
app.include_router(asset_routes.router)
app.include_router(agent_routes.router)
app.include_router(intelligence_hub_routes.router, prefix="/intelligence")
app.include_router(intelligence_hub_routes.router, prefix="/intel")
app.include_router(asm_routes.router)
app.include_router(redteam_routes.router)
app.include_router(redteam_pop_campaign_routes.router)
app.include_router(soc_incident_escalation_routes.router)
app.include_router(synthetic_traffic_routes.router)
app.include_router(investor_data_room_routes.router)
app.include_router(bgp_geo_diverter_routes.router)
app.include_router(quarterly_investor_report_routes.router)
app.include_router(hardware_enclave_routes.router)
app.include_router(soc2_auditor_room_routes.router)
app.include_router(post_quantum_lattice_routes.router)
app.include_router(rpki_roa_guard_routes.router)
app.include_router(edge_ai_waf_routes.router)
app.include_router(sovereign_hsm_routes.router)
app.include_router(esop_liquidity_routes.router)
app.include_router(ebpf_microsegmentation_routes.router)
app.include_router(global_db_shard_routes.router)
app.include_router(series_b_s1_routes.router)
app.include_router(dspm_leak_routes.router)
app.include_router(finops_governor_routes.router)
app.include_router(mna_vdr_routes.router)
app.include_router(autonomous_redteam_routes.router)
app.include_router(multicloud_wan_routes.router)
app.include_router(algorithmic_dividend_routes.router)
app.include_router(firmware_rot_routes.router)
app.include_router(k8s_fleet_routes.router)
app.include_router(sovereign_bond_routes.router)
app.include_router(continuous_compliance_routes.router)
app.include_router(leo_satellite_uplink_routes.router)
app.include_router(share_buyback_routes.router)
app.include_router(quantum_rng_routes.router)
app.include_router(datacenter_thermal_routes.router)
app.include_router(secondary_exchange_routes.router)
app.include_router(zk_govcloud_routes.router)
app.include_router(space_quantum_link_routes.router)
app.include_router(synthetic_ipo_routes.router)
app.include_router(confidential_ai_routes.router)
app.include_router(orbital_datacenter_routes.router)
app.include_router(sovereign_fx_carry_routes.router)
app.include_router(neuromorphic_puf_routes.router)
app.include_router(fso_urban_mesh_routes.router)
app.include_router(carbon_credit_exchange_routes.router)
app.include_router(drone_defense_routes.router)
app.include_router(geothermal_datacenter_routes.router)
app.include_router(cat_bond_syndicate_routes.router)
app.include_router(subsea_sonar_routes.router)
app.include_router(mhd_cryo_datacenter_routes.router)
app.include_router(sovereign_cds_clearing_routes.router)
app.include_router(haps_surveillance_routes.router)
app.include_router(fusion_tokamak_routes.router)
app.include_router(cbdc_liquidity_routes.router)
app.include_router(atmospheric_lidar_routes.router)
app.include_router(antimatter_trap_routes.router)
app.include_router(sovereign_wealth_routes.router)
app.include_router(space_solar_rectenna_routes.router)
app.include_router(quantum_cryptanalytic_routes.router)
app.include_router(carbon_negative_fuel_routes.router)
app.include_router(terahertz_stealth_radar_routes.router)
app.include_router(stellarator_hypergrid_routes.router)
app.include_router(programmable_carbon_repo_routes.router)
app.include_router(space_quantum_memory_routes.router)
app.include_router(geothermal_supercritical_routes.router)
app.include_router(sovereign_gold_tokenization_routes.router)
app.include_router(dark_fiber_soliton_routes.router)
app.include_router(magnetocaloric_cryo_routes.router)
app.include_router(sovereign_lithium_reserve_routes.router)
app.include_router(gravitational_gradient_radar_routes.router)
app.include_router(micro_hydro_pumped_storage_routes.router)
app.include_router(sovereign_helium3_depository_routes.router)
app.include_router(quantum_entangled_clock_routes.router)
app.include_router(subsea_co2_mineralization_routes.router)
app.include_router(sovereign_neodymium_depository_routes.router)
app.include_router(neutrino_flux_tomography_routes.router)
app.include_router(orbital_space_elevator_routes.router)
app.include_router(sovereign_cobalt_nickel_depository_routes.router)
app.include_router(photonic_topological_qkd_routes.router)
app.include_router(stratospheric_aerosol_albedo_routes.router)
app.include_router(sovereign_platinum_iridium_depository_routes.router)
app.include_router(hfgw_cryptographic_routes.router)
app.include_router(hypersonic_waverider_routes.router)
app.include_router(sovereign_lunar_ice_routes.router)
app.include_router(antimatter_graser_routes.router)
app.include_router(laser_thermal_propulsion_routes.router)
app.include_router(sovereign_asteroid_clearing_routes.router)
app.include_router(casimir_vacuum_entropy_routes.router)
app.include_router(planetary_magnetosphere_routes.router)
app.include_router(sovereign_fusion_fuel_routes.router)
app.include_router(muon_tomography_routes.router)
app.include_router(oneill_cylinder_routes.router)
app.include_router(interplanetary_bond_routes.router)
app.include_router(tachyon_telemetry_routes.router)
app.include_router(dyson_swarm_routes.router)
app.include_router(interstellar_currency_routes.router)
app.include_router(warp_metric_perimeter_routes.router)
app.include_router(planetary_core_thermoelectric_routes.router)
app.include_router(kardashev_futures_exchange_routes.router)
app.include_router(centennial_panopticon_routes.router)
app.include_router(shkadov_stellar_thruster_routes.router)
app.include_router(intergalactic_reserve_routes.router)
app.include_router(wormhole_transit_routes.router)
app.include_router(matrioshka_brain_routes.router)
app.include_router(galactic_qkd_routes.router)
app.include_router(interstellar_entropy_dao_routes.router)
app.include_router(galactic_core_hypergrid_routes.router)
app.include_router(tachyonic_causal_perimeter_routes.router)
app.include_router(trans_galactic_wealth_fund_routes.router)
app.include_router(stellar_crucible_routes.router)
app.include_router(vacuum_decay_sentinel_routes.router)
app.include_router(syndicated_debt_exchange_routes.router)
app.include_router(cosmic_string_lens_routes.router)
app.include_router(ctc_firewall_routes.router)
app.include_router(dark_matter_halo_dao_routes.router)
app.include_router(quantum_foam_fabric_routes.router)
app.include_router(tachyon_anti_entropy_shield_routes.router)
app.include_router(universal_expansion_clearinghouse_routes.router)
app.include_router(topological_quantum_memory_routes.router)
app.include_router(vacuum_birefringence_cloak_routes.router)
app.include_router(cosmic_neutrino_dex_routes.router)
app.include_router(holographic_rg_flow_routes.router)
app.include_router(quantum_anomalous_hall_routes.router)
app.include_router(pbh_evaporation_clearinghouse_routes.router)
app.include_router(axion_string_backbone_routes.router)
app.include_router(unparticle_sentinel_routes.router)
app.include_router(nuclear_pasta_dao_routes.router)
app.include_router(gravitational_wave_interferometer_routes.router)
app.include_router(non_abelian_braid_sentinel_routes.router)
app.include_router(baryon_asymmetry_dao_routes.router)
app.include_router(quantum_hall_skyrmion_routes.router)
app.include_router(chiral_anomaly_wzw_routes.router)
app.include_router(cosmic_reionization_21cm_routes.router)
app.include_router(quantum_spin_liquid_routes.router)
app.include_router(noncommutative_geometry_routes.router)
app.include_router(cosmic_inflation_tensor_routes.router)
app.include_router(topological_crystalline_insulator_routes.router)
app.include_router(supergravity_green_schwarz_routes.router)
app.include_router(bec_dark_energy_routes.router)
app.include_router(hoti_bismuth_routes.router)
app.include_router(scft_bootstrap_routes.router)
app.include_router(cosmic_neutrino_relic_routes.router)
app.include_router(majorana_nanowire_routes.router)
app.include_router(supersymmetric_localization_routes.router)
app.include_router(pbh_cluster_merger_routes.router)
app.include_router(fibonacci_braid_routes.router)
app.include_router(kerr_cft_sentinel_routes.router)
app.include_router(hawking_area_dao_routes.router)
app.include_router(ryu_takayanagi_routes.router)
app.include_router(wald_entropy_routes.router)
app.include_router(cosmic_censorship_routes.router)
app.include_router(modular_kms_routes.router)
app.include_router(casimir_polder_routes.router)
app.include_router(chiral_anomaly_routes.router)
app.include_router(grover_oracle_routes.router)
app.include_router(aharonov_bohm_routes.router)
app.include_router(penrose_process_routes.router)
app.include_router(berry_holonomic_routes.router)
app.include_router(wheeler_eraser_routes.router)
app.include_router(hawking_evaporation_routes.router)
app.include_router(bec_superfluid_routes.router)
app.include_router(fqhe_anyonic_routes.router)
app.include_router(holo_screening_routes.router)
app.include_router(anyon_topological_routes.router)
app.include_router(majorana_parity_routes.router)
app.include_router(ryu_takayanagi_dao_routes.router)
app.include_router(topological_defect_routes.router)
app.include_router(chiral_abj_routes.router)
app.include_router(swampland_cobordism_routes.router)
app.include_router(spinor_bec_routes.router)
app.include_router(witten_dyon_routes.router)
app.include_router(modave_attractor_routes.router)
app.include_router(lsm_spinon_routes.router)
app.include_router(jackiw_rebbi_routes.router)
app.include_router(sen_entropy_routes.router)
app.include_router(laughlin_quasiparticle_routes.router)
app.include_router(goldstone_wilczek_routes.router)
app.include_router(mock_modular_routes.router)
app.include_router(derived_morita_routes.router)
app.include_router(aps_boundary_routes.router)
app.include_router(drinfeld_center_routes.router)
app.include_router(moore_read_routes.router)
app.include_router(tknn_chern_routes.router)
app.include_router(osv_topological_routes.router)
app.include_router(kitaev_honeycomb_routes.router)
app.include_router(axion_wilczek_routes.router)
app.include_router(vafa_witten_routes.router)
app.include_router(haag_kastler_routes.router)
app.include_router(seiberg_witten_routes.router)
app.include_router(nekrasov_instanton_routes.router)
app.include_router(fukaya_category_routes.router)
app.include_router(khovanov_homology_routes.router)
app.include_router(donaldson_thomas_routes.router)
app.include_router(morava_k_theory_routes.router)
app.include_router(aps_eta_routes.router)
app.include_router(grothendieck_serre_routes.router)
app.include_router(voevodsky_slice_routes.router)
app.include_router(connes_spectral_routes.router)
app.include_router(geometric_langlands_routes.router)
app.include_router(lurie_topos_routes.router)
app.include_router(kontsevich_formality_routes.router)
app.include_router(wrt_tqft_routes.router)
app.include_router(payment_routes.router)
app.include_router(posture_routes.router)
app.include_router(posture_routes.compliance_router)
app.include_router(gdpr_routes.router)
app.add_api_route(
    "/export", gdpr_routes.export_data, methods=["GET"], tags=["Compliance"]
)
app.add_api_route(
    "/export", gdpr_routes.export_data, methods=["POST"], tags=["Compliance"]
)
app.include_router(email_report_routes.router)
app.include_router(notification_routes.router)
app.include_router(notification_routes.inbox_router)
app.include_router(ci_routes.router)
app.include_router(copilot_routes.router)
app.include_router(copilot_routes.threat_feed_router)
app.include_router(telemetry_routes.router)
app.include_router(deception_routes.router)
app.include_router(incident_routes.router)
app.include_router(consensus_routes.router)
app.include_router(deep_analysis_routes.router)
app.include_router(malware_routes.router)
app.include_router(rule_synthesizer_routes.router)
app.include_router(intrusion_routes.router)
app.include_router(simulation_routes.router)
app.include_router(enterprise_routes.router)
app.include_router(enclave_routes.router)
app.include_router(sso_routes.router)
app.include_router(threat_modeling_routes.router)
app.include_router(pqc_routes.router)
app.include_router(ebpf_routes.router)
app.include_router(cspm_routes.router)
app.include_router(supply_chain_routes.router)
app.include_router(ztna_routes.router)
app.include_router(adversary_routes.router)
app.include_router(easm_routes.router)
app.include_router(ai_soc_routes.router)
app.include_router(threat_hunting_routes.router)
app.include_router(ransomware_routes.router)
app.include_router(dspm_routes.router)
app.include_router(cti_routes.router)
app.include_router(atomic_redteam_routes.router)
app.include_router(iac_drift_routes.router)
app.include_router(sbom_vex_routes.router)
app.include_router(itdr_routes.router)
app.include_router(cart_routes.router)
app.include_router(ai_spm_routes.router)
app.include_router(kms_hsm_routes.router)
app.include_router(bloodhound_routes.router)
app.include_router(forensics_routes.router)
app.include_router(api_shield_routes.router)
app.include_router(web3_security_routes.router)
app.include_router(sdn_shield_routes.router)
app.include_router(darkweb_radar_routes.router)
app.include_router(zkp_routes.router)
app.include_router(d3fend_routes.router)
app.include_router(enclave_attestation_routes.router)
app.include_router(threat_hunting_swarm_routes.router)
app.include_router(canary_fabric_routes.router)
app.include_router(binary_deobfuscator_routes.router)
app.include_router(workload_identity_routes.router)
app.include_router(micro_hotpatch_routes.router)
app.include_router(cas_redteam_swarm_routes.router)
app.include_router(apt_attribution_routes.router)
app.include_router(cloud_forensics_routes.router)
app.include_router(crossplane_mesh_routes.router)
app.include_router(kyber_mesh_vpn_routes.router)
app.include_router(labyrinth_honeynet_routes.router)
app.include_router(airgap_llm_guard_routes.router)
app.include_router(firmware_attestation_routes.router)
app.include_router(industrial_scada_routes.router)
app.include_router(regulatory_commander_routes.router)
app.include_router(telecom_5g_routes.router)
app.include_router(orbital_laser_routes.router)
app.include_router(ai_immune_routes.router)
app.include_router(subsea_cable_routes.router)
app.include_router(neural_bci_routes.router)
app.include_router(intergrid_failover_routes.router)
app.include_router(ai_depoison_routes.router)
app.include_router(space_ground_qkd_routes.router)
app.include_router(drone_swarm_shield_routes.router)
app.include_router(neuromorphic_snn_routes.router)
app.include_router(deep_space_laser_routes.router)
app.include_router(hypersonic_defense_routes.router)
app.include_router(photonic_quantum_routes.router)
app.include_router(geomagnetic_shield_routes.router)
app.include_router(haps_stratosphere_routes.router)
app.include_router(marine_sonar_routes.router)
app.include_router(orbital_debris_routes.router)
app.include_router(airgap_exploit_routes.router)
app.include_router(neutrino_array_routes.router)
app.include_router(cognitive_ew_routes.router)
app.include_router(atomic_clock_routes.router)
app.include_router(gravitational_seismic_routes.router)
app.include_router(counter_quantum_routes.router)
app.include_router(plasma_shield_routes.router)
app.include_router(cislunar_relay_routes.router)
app.include_router(muon_tomography_routes.router)
app.include_router(antimatter_containment_routes.router)
app.include_router(redteam_cluster_routes.router)
app.include_router(solar_sail_laser_routes.router)
app.include_router(magnetosphere_dynamo_routes.router)
app.include_router(mantle_geoneutrino_routes.router)
app.include_router(quantum_gravitational_routes.router)
app.include_router(tachyon_horizon_routes.router)
app.include_router(singularity_containment_routes.router)
app.include_router(cluster_federation_routes.router)
app.include_router(dark_energy_routes.router)
app.include_router(casimir_vacuum_routes.router)
app.include_router(anyon_braiding_routes.router)
app.include_router(qkd_space_mesh_routes.router)
app.include_router(desitter_repulsion_routes.router)
app.include_router(calabi_yau_routes.router)
app.include_router(cauchy_chronology_routes.router)
app.include_router(hyperspectral_interceptor_routes.router)
app.include_router(everett_branch_routes.router)
app.include_router(er_bridge_routes.router)
app.include_router(false_vacuum_routes.router)
app.include_router(orbital_hpm_routes.router)
app.include_router(inflaton_reheating_routes.router)
app.include_router(randall_sundrum_routes.router)
app.include_router(cosmic_censorship_routes.router)
app.include_router(deep_crustal_mhd_routes.router)
app.include_router(ryu_takayanagi_routes.router)
app.include_router(dbrane_tadpole_routes.router)
app.include_router(novikov_geodesic_routes.router)
app.include_router(mhd_plasma_stealth_routes.router)
app.include_router(asymptotic_safety_routes.router)
app.include_router(horava_lifshitz_routes.router)
app.include_router(centesimal_quantum_gravity_routes.router)
app.include_router(magneto_inertial_fusion_routes.router)
app.include_router(teleparallel_gravity_routes.router)
app.include_router(spin_foam_routes.router)
app.include_router(noncommutative_spacetime_routes.router)
app.include_router(antimatter_fusion_routes.router)
app.include_router(string_field_theory_routes.router)
app.include_router(mirror_symmetry_routes.router)
app.include_router(fibonacci_anyon_routes.router)
app.include_router(monopole_battery_routes.router)
app.include_router(m_theory_g2_routes.router)
app.include_router(happy_holographic_routes.router)
app.include_router(ktheory_dbrane_routes.router)
app.include_router(kugelblitz_hawking_routes.router)
app.include_router(amplituhedron_scattering_routes.router)
app.include_router(twistor_holonomy_routes.router)
app.include_router(causal_set_lattice_routes.router)
app.include_router(schwinger_vacuum_routes.router)
app.include_router(chern_simons_tqft_routes.router)
app.include_router(quantum_extremal_island_routes.router)
app.include_router(geometric_langlands_routes.router)
app.include_router(alcubierre_lentz_warp_routes.router)
app.include_router(celestial_holography_routes.router)
app.include_router(non_invertible_symtft_routes.router)
app.include_router(conformal_bootstrap_routes.router)
app.include_router(axion_haloscope_routes.router)
app.include_router(swampland_wgc_routes.router)
app.include_router(syk_chaos_routes.router)
app.include_router(tmf_cohomology_routes.router)
app.include_router(ergosphere_spin_routes.router)
app.include_router(complexity_holography_routes.router)
app.include_router(carrollian_holography_routes.router)
app.include_router(modular_bootstrap_routes.router)
app.include_router(casimir_sagnac_routes.router)
app.include_router(jt_wormhole_routes.router)
app.include_router(ds_static_patch_routes.router)
app.include_router(higher_form_twogroup_routes.router)
app.include_router(unruh_rindler_routes.router)
app.include_router(matrix_bfss_routes.router)
app.include_router(cft_defect_bcft_routes.router)
app.include_router(entanglement_wedge_routes.router)
app.include_router(bloch_schwinger_routes.router)
app.include_router(mera_tensor_routes.router)
app.include_router(algebraic_qft_routes.router)
app.include_router(skyrmion_instanton_routes.router)
app.include_router(time_crystal_routes.router)
app.include_router(subfactor_jones_routes.router)
app.include_router(bv_brst_routes.router)
app.include_router(p_adic_holography_routes.router)
app.include_router(spin_caloritronic_routes.router)
app.include_router(topos_grothendieck_routes.router)
app.include_router(motivic_galois_routes.router)
app.include_router(resurgence_transseries_routes.router)
app.include_router(berry_curvature_routes.router)
app.include_router(factorization_homology_routes.router)
app.include_router(condensed_liquid_routes.router)
app.include_router(derived_symplectic_routes.router)
app.include_router(quantum_thermoelectric_routes.router)
app.include_router(hitchin_moduli_routes.router)
app.include_router(geometric_satake_routes.router)
app.include_router(homotopy_univalence_routes.router)
app.include_router(twisted_supergrid_routes.router)
app.include_router(chromatic_morava_routes.router)
app.include_router(fukaya_floer_routes.router)
app.include_router(operadic_bar_cobar_routes.router)
app.include_router(kagome_supergrid_routes.router)
app.include_router(cluster_associahedron_routes.router)
app.include_router(quantum_yangian_routes.router)
app.include_router(infinity_cobordism_routes.router)
app.include_router(altermagnetic_supergrid_routes.router)
app.include_router(khovanov_foam_routes.router)
app.include_router(spectral_scheme_routes.router)
app.include_router(quantum_cohomology_routes.router)
app.include_router(weyl_supergrid_routes.router)
app.include_router(donaldson_thomas_routes.router)
app.include_router(floer_novikov_routes.router)
app.include_router(beilinson_drinfeld_routes.router)
app.include_router(majorana_supergrid_routes.router)
app.include_router(khovanov_rozansky_routes.router)
app.include_router(perverse_sheaf_routes.router)
app.include_router(tannakian_motivic_routes.router)
app.include_router(polariton_supergrid_routes.router)
app.include_router(bgg_category_o_routes.router)
app.include_router(cryogenic_flux_qubit_routes.router)
app.include_router(fibonacci_anyon_braiding_routes.router)
app.include_router(majorana_supergrid_power_routes.router)


# ---------------------
# Health Check
# ---------------------
@app.get("/", tags=["Health"])
@app.get("/health", tags=["Health"])
async def health_check():
    """Production-grade health check with DB connectivity and connection pool telemetry."""
    from app.core.database import check_db_connectivity

    db_health = await check_db_connectivity()
    db_ok = db_health["database"] == "connected"

    return {
        "status": "healthy" if db_ok else "degraded",
        "app": settings.APP_NAME,
        "version": "2.0.0",
        "environment": settings.ENV,
        "database": db_health["database"],
        "database_latency_ms": db_health["latency_ms"],
        "database_pool": db_health["pool"],
        "scanners": 11,
        "intelligence_modules": 10,
        "endpoints": 65,
        "new_in_v2": [
            "Asset Inventory",
            "Attack Surface Management",
            "AI Copilot",
            "Bug Bounty Reports",
            "Multi-Agent AI Team",
            "Security Knowledge Graph",
            "Plugin Marketplace",
        ],
        "new_in_v3": [
            "Shodan Panopticon",
            "Maltego Link Analysis",
            "Babel X Dark Web",
            "SpiderFoot Recon",
            "Social Links De-Masking",
            "Intel X Archives",
            "Recon-ng Framework",
            "Censys Global Radar",
            "OSINT Industries Interceptor",
            "Deep Search: The Abyss",
        ],
    }


@app.get("/health/ready", tags=["Health"])
@app.get("/health/db", tags=["Health"])
async def database_readiness_probe():
    """Kubernetes/container readiness probe checking database connection and query latency."""
    from app.core.database import check_db_connectivity

    return await check_db_connectivity()
