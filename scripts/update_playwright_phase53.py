import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/grover-oracle and POST /accelerate-indexing verifies Grover Oracle Accelerator', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/grover-oracle/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.accelerator_id).toBe('GROVER-ORACLE-ACCELERATOR-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(4200.0);
    expect(telemetry.active_oracle_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/grover-oracle/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const accRes = await request.post('/api/infrastructure/grover-oracle/accelerate-indexing', {
      data: { channel_id: 'GROVER-ORACLE-ALPHA', target_queries: 1000000 },
    });
    expect(accRes.status()).toBe(200);
    const accData = await accRes.json();
    expect(accData.acceleration_id).toContain('GROVER-ACCEL-');
    expect(accData.status).toContain('ACCELERATED');
  });

  test('GET /api/security/aharonov-bohm-sentinel and POST /audit-gauge-phase verifies Aharonov-Bohm Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/aharonov-bohm-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('AHARONOV-BOHM-SENTINEL-01');
    expect(posture.gauge_phase_formulation).toBe('NON_LOCAL_WILSON_LOOP_VECTOR_POTENTIAL');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-142.0);
    expect(posture.active_phase_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/aharonov-bohm-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const auditRes = await request.post('/api/security/aharonov-bohm-sentinel/audit-gauge-phase', {
      data: { sector_id: 'AHARONOV-BOHM-SOLENOID-CORE', enclosed_flux_webers: 2.07e-15 },
    });
    expect(auditRes.status()).toBe(200);
    const auditData = await auditRes.json();
    expect(auditData.audit_id).toContain('AB-AUDIT-');
    expect(auditData.status).toContain('SEALED');
  });

  test('GET /api/finance/penrose-process-dao and POST /stake verifies Penrose Process DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/penrose-process-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('PENROSE-PROCESS-DAO-01');
    expect(summary.total_staked_ergosphere_capital_quadrillion_usd).toBeGreaterThanOrEqual(1050.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(39.5);
    expect(summary.active_ergosphere_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/penrose-process-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/penrose-process-dao/stake', {
      data: { vault_id: 'PENROSE-ERGOSPHERE-CORE', stake_volume_quadrillion_usd: 60.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('PENROSE-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 155: Grover Quantum Search Phase Oracle Database Indexing Accelerator
    const groverTab = page.locator('[data-testid="grover-oracle-tab"]');
    await expect(groverTab).toBeVisible();
    await groverTab.click();

    await expect(page.locator('text=Grover Quantum Search Phase Oracle Database Indexing Accelerator').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grover Oracle Channels & Diffusion Dynamics')).toBeVisible({ timeout: 10000 });

    const accGroverBtn = page.locator('[data-testid="accelerate-grover-indexing-btn"]');
    await expect(accGroverBtn).toBeVisible({ timeout: 10000 });
    await accGroverBtn.click();
    await expect(page.locator('[data-testid="grover-oracle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grover Indexing Accelerated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 156: Aharonov-Bohm Non-Local Gauge Phase Cryptographic Intercept Barrier Sentinel
    const abTab = page.locator('[data-testid="aharonov-bohm-tab"]');
    await expect(abTab).toBeVisible();
    await abTab.click();

    await expect(page.locator('text=Aharonov-Bohm Non-Local Gauge Phase Cryptographic Intercept Barrier Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Aharonov-Bohm Gauge Phase Sectors & Wilson Holonomies')).toBeVisible({ timeout: 10000 });

    const auditAbBtn = page.locator('[data-testid="audit-gauge-phase-btn"]');
    await expect(auditAbBtn).toBeVisible({ timeout: 10000 });
    await auditAbBtn.click();
    await expect(page.locator('[data-testid="aharonov-bohm-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Gauge Phase Audited:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 157: Kerr Horizon Ergosphere Superradiant Penrose Process Energy Arbitrage DAO
    const penroseTab = page.locator('[data-testid="penrose-process-tab"]');
    await expect(penroseTab).toBeVisible();
    await penroseTab.click();

    await expect(page.locator('text=Kerr Horizon Ergosphere Superradiant Penrose Process Energy Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Superradiant Ergosphere Arbitrage Vaults & Penrose Tranches')).toBeVisible({ timeout: 10000 });

    const stakePenroseBtn = page.locator('[data-testid="stake-penrose-process-btn"]');
    await expect(stakePenroseBtn).toBeVisible({ timeout: 10000 });
    await stakePenroseBtn.click();
    await expect(page.locator('[data-testid="penrose-process-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Ergosphere Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LIII into global-scale-syndicate.spec.ts!")
