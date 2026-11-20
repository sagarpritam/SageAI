import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/topological-defect and POST /quench-flux verifies Topological Defect Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/topological-defect/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('TOPOLOGICAL-DEFECT-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(5000.0);
    expect(telemetry.active_defect_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/topological-defect/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const quenchRes = await request.post('/api/infrastructure/topological-defect/quench-flux', {
      data: { channel_id: 'KIBBLE-ZUREK-QUENCH-ALPHA', quench_time_ns: 1.25 },
    });
    expect(quenchRes.status()).toBe(200);
    const quenchData = await quenchRes.json();
    expect(quenchData.quench_id).toContain('DEFECT-QUENCH-');
    expect(quenchData.status).toContain('QUENCHED');
  });

  test('GET /api/security/chiral-abj-sentinel and POST /clamp-anomaly verifies Chiral ABJ Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/chiral-abj-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('CHIRAL-ABJ-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-152.0);
    expect(posture.active_anomaly_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/chiral-abj-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/chiral-abj-sentinel/clamp-anomaly', {
      data: { sector_id: 'ABJ-SPECTRAL-FLOW-ALPHA', spectral_flow_cycles: 1000 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('ABJ-CLAMP-');
    expect(clampData.status).toContain('CLAMPED');
  });

  test('GET /api/finance/swampland-cobordism-dao and POST /stake verifies Swampland Cobordism DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/swampland-cobordism-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('SWAMPLAND-COBORDISM-DAO-01');
    expect(summary.total_staked_cobordism_capital_quadrillion_usd).toBeGreaterThanOrEqual(1250.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(48.0);
    expect(summary.active_cobordism_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/swampland-cobordism-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/swampland-cobordism-dao/stake', {
      data: { vault_id: 'COBORDISM-VANISHING-CLASS-CORE', stake_volume_quadrillion_usd: 80.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('COBORDISM-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 167: Kibble-Zurek Topological Defect Flux Qubit Interconnect Bus
    const topologicalDefectTab = page.locator('[data-testid="topological-defect-tab"]');
    await expect(topologicalDefectTab).toBeVisible();
    await topologicalDefectTab.click();

    await expect(page.locator('text=Kibble-Zurek Topological Defect Flux Qubit Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kibble-Zurek Defect Channels & Fluxoid Modes')).toBeVisible({ timeout: 10000 });

    const quenchDefectBtn = page.locator('[data-testid="quench-defect-flux-btn"]');
    await expect(quenchDefectBtn).toBeVisible({ timeout: 10000 });
    await quenchDefectBtn.click();
    await expect(page.locator('[data-testid="topological-defect-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Topological Defect Quenched:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 168: Quantum Hall Chiral Anomaly Adler-Bell-Jackiw (ABJ) Sentinel
    const chiralAbjTab = page.locator('[data-testid="chiral-abj-tab"]');
    await expect(chiralAbjTab).toBeVisible();
    await chiralAbjTab.click();

    await expect(page.locator('text=Quantum Hall Chiral Anomaly Adler-Bell-Jackiw (ABJ) Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Chiral Anomaly Sectors & ABJ Spectral Bounds')).toBeVisible({ timeout: 10000 });

    const clampAbjBtn = page.locator('[data-testid="clamp-abj-anomaly-btn"]');
    await expect(clampAbjBtn).toBeVisible({ timeout: 10000 });
    await clampAbjBtn.click();
    await expect(page.locator('[data-testid="chiral-abj-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Chiral Anomaly Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 169: Swampland Cobordism Conjecture Quantum Gravity Arbitrage DAO
    const swamplandCobordismTab = page.locator('[data-testid="swampland-cobordism-tab"]');
    await expect(swamplandCobordismTab).toBeVisible();
    await swamplandCobordismTab.click();

    await expect(page.locator('text=Swampland Cobordism Conjecture Quantum Gravity Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Swampland Cobordism Defects & Vacuum Decay Vaults')).toBeVisible({ timeout: 10000 });

    const stakeCobordismBtn = page.locator('[data-testid="stake-swampland-cobordism-btn"]');
    await expect(stakeCobordismBtn).toBeVisible({ timeout: 10000 });
    await stakeCobordismBtn.click();
    await expect(page.locator('[data-testid="swampland-cobordism-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cobordism Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LVII into global-scale-syndicate.spec.ts!")
