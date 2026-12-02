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
    aps_eta_firewall_routes,
    asm_routes,
    asset_routes,
    asymptotic_safety_routes,
    atiyah_segal_tqft_routes,
    atomic_clock_routes,
    atomic_redteam_routes,
    auth_routes,
    autofix_routes,
    axion_haloscope_routes,
    azumaya_brauer_routes,
    beilinson_bernstein_localization_routes,
    beilinson_drinfeld_routes,
    berry_curvature_routes,
    bgg_category_o_routes,
    billing_routes,
    binary_deobfuscator_routes,
    bloch_schwinger_routes,
    bloodhound_routes,
    borcherds_kac_moody_moonshine_routes,
    bv_brst_routes,
    calabi_yau_routes,
    calabi_yau_mirror_routes,
    canary_fabric_routes,
    cannon_thurston_hyperbolic_routes,
    cardy_boundary_cft_routes,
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
    cloud_forensics_routes,
    cluster_associahedron_routes,
    cluster_federation_routes,
    cognitive_ew_routes,
    complexity_holography_routes,
    condensed_liquid_routes,
    conformal_bootstrap_routes,
    connes_kreimer_hopf_routes,
    connes_spectral_geometry_routes,
    consensus_routes,
    copilot_routes,
    core_mantle_seebeck_supergrid_routes,
    cosmic_censorship_routes,
    counter_quantum_routes,
    crossplane_mesh_routes,
    cryogenic_flux_qubit_routes,
    cspm_routes,
    cti_routes,
    d3fend_routes,
    dark_energy_routes,
    darkweb_radar_routes,
    dbrane_tadpole_routes,
    deception_routes,
    deck_metrics_routes,
    deep_analysis_routes,
    deligne_lusztig_character_routes,
    deep_crustal_mhd_routes,
    deep_space_laser_routes,
    derived_symplectic_routes,
    desitter_repulsion_routes,
    diamagnetic_supergrid_routes,
    donaldson_gauge_moduli_routes,
    donaldson_thomas_routes,
    drone_swarm_shield_routes,
    ds_static_patch_routes,
    dspm_routes,
    easm_routes,
    ebpf_routes,
    email_report_routes,
    enclave_attestation_routes,
    enclave_routes,
    entanglement_wedge_routes,
    enterprise_routes,
    er_bridge_routes,
    ergosphere_spin_routes,
    everett_branch_routes,
    explain_routes,
    factorization_homology_routes,
    faltings_almost_etale_routes,
    fargues_fontaine_curve_routes,
    gaitsgory_categorical_langlands_routes,
    wiles_taylor_modularity_lifting_routes,
    atiyah_singer_index_heat_kernel_routes,
    planetary_geomagnetic_reversal_flux_capacitor_routes,
    hirzebruch_riemann_roch_routes,
    weil_conjectures_purity_routes,
    kontsevich_cyclic_homotopy_routes,
    planetary_birkeland_auroral_electrojet_routes,
    grothendieck_standard_conjectures_routes,
    hodge_deligne_mixed_motives_routes,
    serre_tate_canonical_lift_routes,
    planetary_telluric_schumann_cavity_routes,
    tate_shafarevich_selmer_routes,
    bloch_kato_tamagawa_routes,
    fontaine_mazur_geometricity_routes,
    planetary_piezoelectric_subduction_routes,
    ihara_galois_braid_routes,
    shimura_taniyama_modular_routes,
    stark_regulator_values_routes,
    planetary_oceanic_thermohaline_routes,
    mazur_eisenstein_torsion_routes,
    ribet_level_lowering_routes,
    iwasawa_main_conjecture_routes,
    planetary_stratospheric_jetstream_routes,
    kato_euler_system_routes,
    gross_zagier_heegner_routes,
    faltings_mordell_finiteness_routes,
    planetary_mesospheric_plasma_routes,
    szpiro_abc_height_routes,
    andre_oort_shimura_routes,
    langlands_arthur_trace_routes,
    planetary_thermospheric_dynamo_routes,
    jacquet_langlands_quaternion_routes,
    beilinson_deligne_regulator_routes,
    milnor_norm_residue_routes,
    planetary_exospheric_geocorona_routes,
    kollar_birkar_mmp_routes,
    perelman_w_entropy_routes,
    kontsevich_wall_crossing_routes,
    planetary_van_allen_belt_routes,
    nakajima_quiver_yangian_routes,
    pandharipande_thomas_bps_routes,
    joyce_song_hall_routes,
    planetary_ring_current_routes,
    maulik_okounkov_qc_routes,
    bridgeland_stability_routes,
    getzler_kapranov_operad_routes,
    planetary_magnetotail_routes,
    costello_bv_renorm_routes,
    ptvv_shifted_symplectic_routes,
    gaitsgory_rozenblyum_dag_routes,
    planetary_magnetopause_routes,
    kapustin_witten_sduality_routes,
    ben_zvi_nadler_betti_routes,
    khovanov_barnatan_tangle_routes,
    planetary_polar_cusp_routes,
    webster_klr_cat_routes,
    elias_williamson_soergel_routes,
    chuang_rouquier_sl2_routes,
    planetary_akr_maser_routes,
    lusztig_canonical_basis_routes,
    kashiwara_crystal_graph_routes,
    fomin_zelevinsky_cluster_routes,
    planetary_electrojet_routes,
    kac_moody_affine_routes,
    frenkel_voa_chiral_routes,
    borcherds_moonshine_routes,
    planetary_plasmapause_routes,
    chiral_de_rham_routes,
    bd_chiral_operad_routes,
    costello_bv_renorm_routes,
    planetary_polar_wind_routes,
    kapustin_orlov_routes,
    teleman_cohft_routes,
    givental_r_matrix_routes,
    planetary_iar_routes,
    dubrovin_frobenius_routes,
    okounkov_pandharipande_routes,
    maulik_nekovar_routes,
    planetary_telluric_routes,
    kontsevich_manin_routes,
    behrend_fantechi_routes,
    graber_pandharipande_routes,
    planetary_cmb_coupling_routes,
    fulton_pandharipande_routes,
    harris_morrison_routes,
    vakil_murphy_routes,
    planetary_inner_core_rot_routes,
    kollar_mori_routes,
    bchm_mmp_routes,
    kawamata_klt_routes,
    planetary_litho_piezo_routes,
    mori_bend_break_routes,
    campana_rc_routes,
    debarre_fano_routes,
    planetary_abyssal_salinity_routes,
    iskovskikh_manin_routes,
    pukhlikov_rigidity_routes,
    cheltsov_alpha_routes,
    planetary_supercritical_brine_routes,
    fujita_odaka_routes,
    blum_liu_xu_routes,
    donaldson_futaki_routes,
    planetary_jetstream_kite_routes,
    chen_donaldson_sun_routes,
    tian_mabuchi_routes,
    bbj_variational_routes,
    planetary_noctilucent_ice_routes,
    szekelyhidi_calabi_routes,
    paul_tian_cm_routes,
    li_xu_volume_routes,
    planetary_thermospheric_tidal_routes,
    hein_sun_routes,
    liu_xu_cubic_routes,
    abbasi_fano_routes,
    planetary_lyman_alpha_routes,
    zhuang_destabilization_routes,
    xu_zhuang_fg_routes,
    halpern_leistner_routes,
    planetary_plasmasheet_routes,
    birkar_bab_routes,
    hmx_acc_routes,
    bchm_mmp_routes,
    planetary_magnetosheath_routes,
    shokurov_rc_routes,
    siu_plurigenera_routes,
    kawamata_bpf_routes,
    planetary_bowshock_routes,
    mori_bend_routes,
    reid_pagoda_routes,
    corti_rigidity_routes,
    planetary_foreshock_routes,
    sarkisov_link_routes,
    iskovskikh_manin_routes,
    clemens_griffiths_routes,
    planetary_icme_routes,
    artin_mumford_routes,
    voisin_ch0_routes,
    ct_pirutka_routes,
    planetary_heliopause_routes,
    schreieder_torsion_routes,
    kt_specialization_routes,
    nicaise_shinder_routes,
    planetary_bowwave_routes,
    kuznetsov_hpd_routes,
    addington_thomas_routes,
    hassett_nl_routes,
    planetary_heliotail_routes,
    bayer_macri_routes,
    ppz_k3_routes,
    debarre_gm_routes,
    planetary_dust_lorentz_routes,
    ogrady_hk_routes,
    bbf_form_routes,
    markman_torelli_routes,
    planetary_cosmic_ray_routes,
    verbitsky_torelli_routes,
    huybrechts_mukai_routes,
    yau_calabi_routes,
    planetary_oort_lens_routes,
    false_vacuum_routes,
    fibonacci_anyon_braiding_routes,
    fibonacci_anyon_routes,
    firmware_attestation_routes,
    floer_novikov_routes,
    forensics_routes,
    fukaya_floer_routes,
    g2_octonionic_routes,
    gdpr_routes,
    geomagnetic_shield_routes,
    geometric_langlands_routes,
    geometric_satake_affine_routes,
    geometric_satake_routes,
    geodynamo_helical_turbulent_supergrid_routes,
    gravitational_phonon_routes,
    gravitational_seismic_routes,
    gromov_eliashberg_symplectic_routes,
    gromov_witten_cohomology_routes,
    grothendieck_teichmuller_galois_routes,
    grr_baum_fulton_macpherson_routes,
    happy_holographic_routes,
    haps_stratosphere_routes,
    heegaard_floer_routes,
    higher_form_twogroup_routes,
    hitchin_moduli_routes,
    homotopy_univalence_routes,
    horava_lifshitz_routes,
    hydride_megabar_supergrid_routes,
    hypersonic_defense_routes,
    hyperspectral_interceptor_routes,
    iac_drift_routes,
    icb_dendritic_solidification_supergrid_routes,
    incident_routes,
    industrial_scada_routes,
    infinity_cobordism_routes,
    inflaton_reheating_routes,
    integration_routes,
    intelligence_hub_routes,
    intergrid_failover_routes,
    intrusion_routes,
    itdr_routes,
    jt_wormhole_routes,
    kagome_supergrid_routes,
    kashiwara_schapira_microlocal_routes,
    kazhdan_lusztig_hecke_routes,
    khovanov_foam_routes,
    kms_hsm_routes,
    kontsevich_deformation_routes,
    kontsevich_noncommutative_motives_routes,
    ktheory_dbrane_routes,
    kugelblitz_hawking_routes,
    kyber_mesh_vpn_routes,
    labyrinth_honeynet_routes,
    langlands_automorphic_routes,
    lurie_higher_topos_spectral_routes,
    m_theory_g2_routes,
    macdonald_daha_polynomial_routes,
    magneto_acoustic_soliton_supergrid_routes,
    magneto_inertial_fusion_routes,
    magnetosphere_dynamo_routes,
    majorana_supergrid_power_routes,
    majorana_supergrid_routes,
    malware_routes,
    mantle_geoneutrino_routes,
    mantle_transition_zone_wadsleyite_supergrid_routes,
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
    novikov_shubin_routes,
    operadic_bar_cobar_routes,
    orbital_debris_routes,
    orbital_hpm_routes,
    orbital_laser_routes,
    org_routes,
    p_adic_holography_routes,
    password_routes,
    payment_routes,
    perelman_ricci_flow_routes,
    photonic_quantum_routes,
    planetary_f_layer_slurry_supergrid_routes,
    planetary_outer_core_tangent_cylinder_jet_routes,
    planetary_innermost_inner_core_anisotropy_routes,
    planetary_coupled_dynasphere_resonance_routes,
    plasma_shield_routes,
    posture_routes,
    pqc_routes,
    qkd_space_mesh_routes,
    quantum_cohomology_routes,
    quantum_extremal_island_routes,
    quillen_determinant_routes,
    quantum_gravitational_routes,
    quantum_thermoelectric_routes,
    quantum_yangian_routes,
    randall_sundrum_routes,
    ransomware_routes,
    redteam_cluster_routes,
    redteam_routes,
    regulatory_commander_routes,
    report_routes,
    resurgence_transseries_routes,
    rule_synthesizer_routes,
    rydberg_polariton_supergrid_routes,
    ryu_takayanagi_routes,
    sbom_vex_routes,
    scan_routes,
    schedule_routes,
    scholze_perfectoid_spaces_routes,
    schwinger_vacuum_routes,
    sdn_shield_routes,
    seiberg_witten_monopole_routes,
    simulation_routes,
    simpson_nonabelian_hodge_routes,
    singularity_containment_routes,
    skyrmion_instanton_routes,
    solar_sail_laser_routes,
    space_ground_qkd_routes,
    spectral_scheme_routes,
    spin7_cayley_routes,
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
    taubes_vortex_sw_routes,
    telecom_5g_routes,
    telemetry_routes,
    teleparallel_gravity_routes,
    threat_hunting_routes,
    threat_hunting_swarm_routes,
    threat_modeling_routes,
    time_crystal_routes,
    tmf_cohomology_routes,
    topos_grothendieck_routes,
    twisted_k_theory_routes,
    twisted_supergrid_routes,
    twistor_holonomy_routes,
    uhlenbeck_gauge_compactness_routes,
    ulvz_magneto_thermal_waveguide_supergrid_routes,
    unruh_rindler_routes,
    voevodsky_bloch_kato_routes,
    voevodsky_motivic_routes,
    waldhausen_algebraic_k_routes,
    web3_security_routes,
    webhook_routes,
    weyl_supergrid_routes,
    workload_identity_routes,
    ws_routes,
    yau_tian_donaldson_k_stability_routes,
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
app.include_router(explain_routes.router)
app.include_router(org_routes.router)
app.include_router(apikey_routes.router)
app.include_router(webhook_routes.router)
app.include_router(billing_routes.router)
app.include_router(schedule_routes.router)
app.include_router(mfa_routes.router)
app.include_router(password_routes.router)
app.include_router(ws_routes.router)
app.include_router(ai_chat_routes.router)
app.include_router(ai_command_routes.router)
app.include_router(integration_routes.router)
app.include_router(autofix_routes.router)
app.include_router(asset_routes.router)
app.include_router(agent_routes.router)
app.include_router(intelligence_hub_routes.router, prefix="/intelligence")
app.include_router(intelligence_hub_routes.router, prefix="/intel")
app.include_router(asm_routes.router)
app.include_router(redteam_routes.router)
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
app.include_router(seiberg_witten_monopole_routes.router)
app.include_router(heegaard_floer_routes.router)
app.include_router(geometric_satake_affine_routes.router)
app.include_router(diamagnetic_supergrid_routes.router)
app.include_router(fibonacci_anyon_braiding_routes.router)
app.include_router(bgg_category_o_routes.router)
app.include_router(cryogenic_flux_qubit_routes.router)
app.include_router(majorana_supergrid_power_routes.router)
app.include_router(deck_metrics_routes.router)
app.include_router(g2_octonionic_routes.router)
app.include_router(azumaya_brauer_routes.router)
app.include_router(cardy_boundary_cft_routes.router)
app.include_router(hydride_megabar_supergrid_routes.router)
app.include_router(spin7_cayley_routes.router)
app.include_router(voevodsky_motivic_routes.router)
app.include_router(twisted_k_theory_routes.router)
app.include_router(rydberg_polariton_supergrid_routes.router)
app.include_router(langlands_automorphic_routes.router)
app.include_router(calabi_yau_mirror_routes.router)
app.include_router(connes_spectral_geometry_routes.router)
app.include_router(gravitational_phonon_routes.router)
app.include_router(kontsevich_deformation_routes.router)
app.include_router(novikov_shubin_routes.router)
app.include_router(aps_eta_firewall_routes.router)
app.include_router(magneto_acoustic_soliton_supergrid_routes.router)
app.include_router(perelman_ricci_flow_routes.router)
app.include_router(gromov_witten_cohomology_routes.router)
app.include_router(quillen_determinant_routes.router)
app.include_router(core_mantle_seebeck_supergrid_routes.router)
app.include_router(uhlenbeck_gauge_compactness_routes.router)
app.include_router(taubes_vortex_sw_routes.router)
app.include_router(grothendieck_teichmuller_galois_routes.router)
app.include_router(geodynamo_helical_turbulent_supergrid_routes.router)
app.include_router(yau_tian_donaldson_k_stability_routes.router)
app.include_router(deligne_lusztig_character_routes.router)
app.include_router(atiyah_segal_tqft_routes.router)
app.include_router(mantle_transition_zone_wadsleyite_supergrid_routes.router)
app.include_router(simpson_nonabelian_hodge_routes.router)
app.include_router(cannon_thurston_hyperbolic_routes.router)
app.include_router(waldhausen_algebraic_k_routes.router)
app.include_router(ulvz_magneto_thermal_waveguide_supergrid_routes.router)
app.include_router(lurie_higher_topos_spectral_routes.router)
app.include_router(grr_baum_fulton_macpherson_routes.router)
app.include_router(kazhdan_lusztig_hecke_routes.router)
app.include_router(icb_dendritic_solidification_supergrid_routes.router)
app.include_router(kashiwara_schapira_microlocal_routes.router)
app.include_router(macdonald_daha_polynomial_routes.router)
app.include_router(gromov_eliashberg_symplectic_routes.router)
app.include_router(planetary_f_layer_slurry_supergrid_routes.router)
app.include_router(faltings_almost_etale_routes.router)
app.include_router(beilinson_bernstein_localization_routes.router)
app.include_router(connes_kreimer_hopf_routes.router)
app.include_router(planetary_outer_core_tangent_cylinder_jet_routes.router)
app.include_router(scholze_perfectoid_spaces_routes.router)
app.include_router(borcherds_kac_moody_moonshine_routes.router)
app.include_router(kontsevich_noncommutative_motives_routes.router)
app.include_router(planetary_innermost_inner_core_anisotropy_routes.router)
app.include_router(fargues_fontaine_curve_routes.router)
app.include_router(voevodsky_bloch_kato_routes.router)
app.include_router(donaldson_gauge_moduli_routes.router)
app.include_router(planetary_coupled_dynasphere_resonance_routes.router)
app.include_router(gaitsgory_categorical_langlands_routes.router)
app.include_router(wiles_taylor_modularity_lifting_routes.router)
app.include_router(atiyah_singer_index_heat_kernel_routes.router)
app.include_router(planetary_geomagnetic_reversal_flux_capacitor_routes.router)
app.include_router(hirzebruch_riemann_roch_routes.router)
app.include_router(weil_conjectures_purity_routes.router)
app.include_router(kontsevich_cyclic_homotopy_routes.router)
app.include_router(planetary_birkeland_auroral_electrojet_routes.router)
app.include_router(grothendieck_standard_conjectures_routes.router)
app.include_router(hodge_deligne_mixed_motives_routes.router)
app.include_router(serre_tate_canonical_lift_routes.router)
app.include_router(planetary_telluric_schumann_cavity_routes.router)
app.include_router(tate_shafarevich_selmer_routes.router)
app.include_router(bloch_kato_tamagawa_routes.router)
app.include_router(fontaine_mazur_geometricity_routes.router)
app.include_router(planetary_piezoelectric_subduction_routes.router)
app.include_router(ihara_galois_braid_routes.router)
app.include_router(shimura_taniyama_modular_routes.router)
app.include_router(stark_regulator_values_routes.router)
app.include_router(planetary_oceanic_thermohaline_routes.router)
app.include_router(mazur_eisenstein_torsion_routes.router)
app.include_router(ribet_level_lowering_routes.router)
app.include_router(iwasawa_main_conjecture_routes.router)
app.include_router(planetary_stratospheric_jetstream_routes.router)
app.include_router(kato_euler_system_routes.router)
app.include_router(gross_zagier_heegner_routes.router)
app.include_router(faltings_mordell_finiteness_routes.router)
app.include_router(planetary_mesospheric_plasma_routes.router)
app.include_router(szpiro_abc_height_routes.router)
app.include_router(andre_oort_shimura_routes.router)
app.include_router(langlands_arthur_trace_routes.router)
app.include_router(planetary_thermospheric_dynamo_routes.router)
app.include_router(jacquet_langlands_quaternion_routes.router)
app.include_router(beilinson_deligne_regulator_routes.router)
app.include_router(milnor_norm_residue_routes.router)
app.include_router(planetary_exospheric_geocorona_routes.router)
app.include_router(kollar_birkar_mmp_routes.router)
app.include_router(perelman_w_entropy_routes.router)
app.include_router(kontsevich_wall_crossing_routes.router)
app.include_router(planetary_van_allen_belt_routes.router)
app.include_router(nakajima_quiver_yangian_routes.router)
app.include_router(pandharipande_thomas_bps_routes.router)
app.include_router(joyce_song_hall_routes.router)
app.include_router(planetary_ring_current_routes.router)
app.include_router(maulik_okounkov_qc_routes.router)
app.include_router(bridgeland_stability_routes.router)
app.include_router(getzler_kapranov_operad_routes.router)
app.include_router(planetary_magnetotail_routes.router)
app.include_router(costello_bv_renorm_routes.router)
app.include_router(ptvv_shifted_symplectic_routes.router)
app.include_router(gaitsgory_rozenblyum_dag_routes.router)
app.include_router(planetary_magnetopause_routes.router)
app.include_router(kapustin_witten_sduality_routes.router)
app.include_router(ben_zvi_nadler_betti_routes.router)
app.include_router(khovanov_barnatan_tangle_routes.router)
app.include_router(planetary_polar_cusp_routes.router)
app.include_router(webster_klr_cat_routes.router)
app.include_router(elias_williamson_soergel_routes.router)
app.include_router(chuang_rouquier_sl2_routes.router)
app.include_router(planetary_akr_maser_routes.router)
app.include_router(lusztig_canonical_basis_routes.router)
app.include_router(kashiwara_crystal_graph_routes.router)
app.include_router(fomin_zelevinsky_cluster_routes.router)
app.include_router(planetary_electrojet_routes.router)
app.include_router(kac_moody_affine_routes.router)
app.include_router(frenkel_voa_chiral_routes.router)
app.include_router(borcherds_moonshine_routes.router)
app.include_router(planetary_plasmapause_routes.router)
app.include_router(chiral_de_rham_routes.router)
app.include_router(bd_chiral_operad_routes.router)
app.include_router(costello_bv_renorm_routes.router)
app.include_router(planetary_polar_wind_routes.router)
app.include_router(kapustin_orlov_routes.router)
app.include_router(teleman_cohft_routes.router)
app.include_router(givental_r_matrix_routes.router)
app.include_router(planetary_iar_routes.router)
app.include_router(dubrovin_frobenius_routes.router)
app.include_router(okounkov_pandharipande_routes.router)
app.include_router(maulik_nekovar_routes.router)
app.include_router(planetary_telluric_routes.router)
app.include_router(kontsevich_manin_routes.router)
app.include_router(behrend_fantechi_routes.router)
app.include_router(graber_pandharipande_routes.router)
app.include_router(planetary_cmb_coupling_routes.router)
app.include_router(fulton_pandharipande_routes.router)
app.include_router(harris_morrison_routes.router)
app.include_router(vakil_murphy_routes.router)
app.include_router(planetary_inner_core_rot_routes.router)
app.include_router(kollar_mori_routes.router)
app.include_router(bchm_mmp_routes.router)
app.include_router(kawamata_klt_routes.router)
app.include_router(planetary_litho_piezo_routes.router)
app.include_router(mori_bend_break_routes.router)
app.include_router(campana_rc_routes.router)
app.include_router(debarre_fano_routes.router)
app.include_router(planetary_abyssal_salinity_routes.router)
app.include_router(iskovskikh_manin_routes.router)
app.include_router(pukhlikov_rigidity_routes.router)
app.include_router(cheltsov_alpha_routes.router)
app.include_router(planetary_supercritical_brine_routes.router)
app.include_router(fujita_odaka_routes.router)
app.include_router(blum_liu_xu_routes.router)
app.include_router(donaldson_futaki_routes.router)
app.include_router(planetary_jetstream_kite_routes.router)
app.include_router(chen_donaldson_sun_routes.router)
app.include_router(tian_mabuchi_routes.router)
app.include_router(bbj_variational_routes.router)
app.include_router(planetary_noctilucent_ice_routes.router)
app.include_router(szekelyhidi_calabi_routes.router)
app.include_router(paul_tian_cm_routes.router)
app.include_router(li_xu_volume_routes.router)
app.include_router(planetary_thermospheric_tidal_routes.router)
app.include_router(hein_sun_routes.router)
app.include_router(liu_xu_cubic_routes.router)
app.include_router(abbasi_fano_routes.router)
app.include_router(planetary_lyman_alpha_routes.router)
app.include_router(zhuang_destabilization_routes.router)
app.include_router(xu_zhuang_fg_routes.router)
app.include_router(halpern_leistner_routes.router)
app.include_router(planetary_plasmasheet_routes.router)
app.include_router(birkar_bab_routes.router)
app.include_router(hmx_acc_routes.router)
app.include_router(bchm_mmp_routes.router)
app.include_router(planetary_magnetosheath_routes.router)
app.include_router(shokurov_rc_routes.router)
app.include_router(siu_plurigenera_routes.router)
app.include_router(kawamata_bpf_routes.router)
app.include_router(planetary_bowshock_routes.router)
app.include_router(mori_bend_routes.router)
app.include_router(reid_pagoda_routes.router)
app.include_router(corti_rigidity_routes.router)
app.include_router(planetary_foreshock_routes.router)
app.include_router(sarkisov_link_routes.router)
app.include_router(iskovskikh_manin_routes.router)
app.include_router(clemens_griffiths_routes.router)
app.include_router(planetary_icme_routes.router)
app.include_router(artin_mumford_routes.router)
app.include_router(voisin_ch0_routes.router)
app.include_router(ct_pirutka_routes.router)
app.include_router(planetary_heliopause_routes.router)
app.include_router(schreieder_torsion_routes.router)
app.include_router(kt_specialization_routes.router)
app.include_router(nicaise_shinder_routes.router)
app.include_router(planetary_bowwave_routes.router)
app.include_router(kuznetsov_hpd_routes.router)
app.include_router(addington_thomas_routes.router)
app.include_router(hassett_nl_routes.router)
app.include_router(planetary_heliotail_routes.router)
app.include_router(bayer_macri_routes.router)
app.include_router(ppz_k3_routes.router)
app.include_router(debarre_gm_routes.router)
app.include_router(planetary_dust_lorentz_routes.router)
app.include_router(ogrady_hk_routes.router)
app.include_router(bbf_form_routes.router)
app.include_router(markman_torelli_routes.router)
app.include_router(planetary_cosmic_ray_routes.router)
app.include_router(verbitsky_torelli_routes.router)
app.include_router(huybrechts_mukai_routes.router)
app.include_router(yau_calabi_routes.router)
app.include_router(planetary_oort_lens_routes.router)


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
        "version": "14.0.0",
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
