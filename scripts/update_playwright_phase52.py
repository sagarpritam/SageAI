import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/modular-kms and POST /evolve-automorphism verifies Modular KMS Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/modular-kms/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('MODULAR-KMS-BACKBONE-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(4000.0);
    expect(telemetry.active_modular_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/modular-kms/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const evolveRes = await request.post('/api/infrastructure/modular-kms/evolve-automorphism', {
      data: { channel_id: 'TOMITA-MODULAR-ALPHA', time_parameter_t: 1.5 },
    });
    expect(evolveRes.status()).toBe(200);
    const evolveData = await evolveRes.json();
    expect(evolveData.evolution_id).toContain('KMS-EVOLVE-');
    expect(evolveData.status).toContain('EVOLVED');
  });

  test('GET /api/security/casimir-polder-sentinel and POST /audit-dispersion-force verifies Casimir-Polder Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/casimir-polder-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('CASIMIR-POLDER-SENTINEL-01');
    expect(posture.potential_regime).toBe('NON_RETARDED_C3_AND_LIFSHITZ_RETARDED');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-138.0);
    expect(posture.active_audit_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/casimir-polder-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const auditRes = await request.post('/api/security/casimir-polder-sentinel/audit-dispersion-force', {
      data: { sector_id: 'CASIMIR-POLDER-POTENTIAL-CORE', separation_distance_nm: 2.5 },
    });
    expect(auditRes.status()).toBe(200);
    const auditData = await auditRes.json();
    expect(auditData.audit_id).toContain('CP-AUDIT-');
    expect(auditData.status).toContain('SEALED');
  });

  test('GET /api/finance/chiral-anomaly-dao and POST /stake verifies Chiral Anomaly DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/chiral-anomaly-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('CHIRAL-ANOMALY-DAO-01');
    expect(summary.total_staked_axial_capital_quadrillion_usd).toBeGreaterThanOrEqual(1000.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(37.0);
    expect(summary.active_axial_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/chiral-anomaly-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/chiral-anomaly-dao/stake', {
      data: { vault_id: 'ABJ-TRIANGLE-ANOMALY-CORE', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('AXIAL-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 152: Tomita-Takesaki Modular Automorphism KMS Condition Thermal QFT Optical Backbone
    const kmsTab = page.locator('[data-testid="modular-kms-tab"]');
    await expect(kmsTab).toBeVisible();
    await kmsTab.click();

    await expect(page.locator('text=Tomita-Takesaki Modular Automorphism KMS Condition Thermal QFT Optical Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Tomita-Takesaki Modular Channels & KMS Flow Dynamics')).toBeVisible({ timeout: 10000 });

    const evolveKmsBtn = page.locator('[data-testid="evolve-kms-flow-btn"]');
    await expect(evolveKmsBtn).toBeVisible({ timeout: 10000 });
    await evolveKmsBtn.click();
    await expect(page.locator('[data-testid="modular-kms-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Modular Automorphism Evolved:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 153: Non-Retarded Casimir-Polder Van der Waals Dispersion Force Cryptographic Sentinel
    const cpTab = page.locator('[data-testid="casimir-polder-tab"]');
    await expect(cpTab).toBeVisible();
    await cpTab.click();

    await expect(page.locator('text=Non-Retarded Casimir-Polder Van der Waals Dispersion Force Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Casimir-Polder Dispersion Force Sectors & Dielectric Bounds')).toBeVisible({ timeout: 10000 });

    const auditCpBtn = page.locator('[data-testid="audit-dispersion-force-btn"]');
    await expect(auditCpBtn).toBeVisible({ timeout: 10000 });
    await auditCpBtn.click();
    await expect(page.locator('[data-testid="casimir-polder-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Dispersion Field Audited:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 154: Adler-Bell-Jackiw (ABJ) Chiral Gauge Anomaly Axial Current Yield DAO
    const chiralTab = page.locator('[data-testid="chiral-anomaly-tab"]');
    await expect(chiralTab).toBeVisible();
    await chiralTab.click();

    await expect(page.locator('text=Adler-Bell-Jackiw (ABJ) Chiral Gauge Anomaly Axial Current Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Adler-Bell-Jackiw Axial Current Harvest Vaults & Topological Tranches')).toBeVisible({ timeout: 10000 });

    const stakeChiralBtn = page.locator('[data-testid="stake-chiral-anomaly-btn"]');
    await expect(stakeChiralBtn).toBeVisible({ timeout: 10000 });
    await stakeChiralBtn.click();
    await expect(page.locator('[data-testid="chiral-anomaly-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Axial Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
# Find last occurrence of close_marker
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LII into global-scale-syndicate.spec.ts!")
