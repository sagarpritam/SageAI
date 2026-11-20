import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/bec-superfluid and POST /modulate-flow verifies BEC Superfluid Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/bec-superfluid/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('BEC-SUPERFLUID-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(4600.0);
    expect(telemetry.active_superfluid_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/bec-superfluid/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/bec-superfluid/modulate-flow', {
      data: { channel_id: 'BEC-CONDENSATE-ALPHA', target_velocity_mm_s: 3.25 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('BEC-MOD-');
    expect(modData.status).toContain('MODULATED');
  });

  test('GET /api/security/fqhe-anyonic-sentinel and POST /audit-anyonic-braid verifies FQHE Anyonic Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/fqhe-anyonic-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('FQHE-ANYONIC-SENTINEL-01');
    expect(posture.filling_factor_series).toBe('LAUGHLIN_JAIN_COMPOSITE_FERMION_NU_1_3_AND_5_2');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-148.0);
    expect(posture.active_braid_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/fqhe-anyonic-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const auditRes = await request.post('/api/security/fqhe-anyonic-sentinel/audit-anyonic-braid', {
      data: { sector_id: 'LAUGHLIN-QUASIPARTICLE-CORE', braid_operations: 16 },
    });
    expect(auditRes.status()).toBe(200);
    const auditData = await auditRes.json();
    expect(auditData.audit_id).toContain('FQHE-AUDIT-');
    expect(auditData.status).toContain('AUDITED');
  });

  test('GET /api/finance/holo-screening-dao and POST /stake verifies Holo-Screening DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/holo-screening-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('HOLO-SCREENING-DAO-01');
    expect(summary.total_staked_entropic_capital_quadrillion_usd).toBeGreaterThanOrEqual(1150.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(44.5);
    expect(summary.active_screen_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/holo-screening-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/holo-screening-dao/stake', {
      data: { vault_id: 'VERLINDE-ENTROPIC-FORCE-CORE', stake_volume_quadrillion_usd: 70.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('HOLO-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 161: Bose-Einstein Condensate Phonon Superfluid Quantum Bus
    const becTab = page.locator('[data-testid="bec-superfluid-tab"]');
    await expect(becTab).toBeVisible();
    await becTab.click();

    await expect(page.locator('text=Bose-Einstein Condensate Phonon Superfluid Quantum Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=BEC Superfluid Channels & Sound Dispersion Dynamics')).toBeVisible({ timeout: 10000 });

    const modulateBecBtn = page.locator('[data-testid="modulate-superfluid-flow-btn"]');
    await expect(modulateBecBtn).toBeVisible({ timeout: 10000 });
    await modulateBecBtn.click();
    await expect(page.locator('[data-testid="bec-superfluid-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Superfluid Flow Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 162: Fractional Quantum Hall Effect (FQHE) Anyonic Quasiparticle Braid Sentinel
    const fqheTab = page.locator('[data-testid="fqhe-anyonic-tab"]');
    await expect(fqheTab).toBeVisible();
    await fqheTab.click();

    await expect(page.locator('text=Fractional Quantum Hall Effect (FQHE) Anyonic Quasiparticle Braid Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=FQHE Anyonic Sectors & Laughlin Wavefunctions')).toBeVisible({ timeout: 10000 });

    const auditFqheBtn = page.locator('[data-testid="audit-anyonic-braid-btn"]');
    await expect(auditFqheBtn).toBeVisible({ timeout: 10000 });
    await auditFqheBtn.click();
    await expect(page.locator('[data-testid="fqhe-anyonic-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Anyonic Braid Audited:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 163: Holo-Screening Bulk Entanglement Entropic Gravity Arbitrage DAO
    const holoTab = page.locator('[data-testid="holo-screening-tab"]');
    await expect(holoTab).toBeVisible();
    await holoTab.click();

    await expect(page.locator('text=Holo-Screening Bulk Entanglement Entropic Gravity Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Holo-Screening Emergent Gravity Vaults & Information Screens')).toBeVisible({ timeout: 10000 });

    const stakeHoloBtn = page.locator('[data-testid="stake-holo-screening-btn"]');
    await expect(stakeHoloBtn).toBeVisible({ timeout: 10000 });
    await stakeHoloBtn.click();
    await expect(page.locator('[data-testid="holo-screening-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Entropic Gravity Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LV into global-scale-syndicate.spec.ts!")
