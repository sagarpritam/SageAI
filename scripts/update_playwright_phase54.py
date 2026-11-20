import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/berry-holonomic and POST /synthesize-gate verifies Berry Holonomic Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/berry-holonomic/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('BERRY-HOLONOMIC-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(4400.0);
    expect(telemetry.active_holonomic_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/berry-holonomic/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const synthRes = await request.post('/api/infrastructure/berry-holonomic/synthesize-gate', {
      data: { channel_id: 'BERRY-PHASE-ALPHA', solid_angle_sr: 1.25 },
    });
    expect(synthRes.status()).toBe(200);
    const synthData = await synthRes.json();
    expect(synthData.synthesis_id).toContain('BERRY-SYNTH-');
    expect(synthData.status).toContain('SYNTHESIZED');
  });

  test('GET /api/security/wheeler-eraser-sentinel and POST /erase-which-way verifies Wheeler Eraser Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/wheeler-eraser-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('WHEELER-ERASER-SENTINEL-01');
    expect(posture.eraser_architecture).toBe('ENTANGLED_IDLER_RETROCAUSAL_BEAM_SPLITTER');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-145.0);
    expect(posture.active_eraser_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/wheeler-eraser-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const eraseRes = await request.post('/api/security/wheeler-eraser-sentinel/erase-which-way', {
      data: { sector_id: 'WHEELER-DELAYED-CHOICE-CORE', optical_delay_ns: 0.5 },
    });
    expect(eraseRes.status()).toBe(200);
    const eraseData = await eraseRes.json();
    expect(eraseData.erasure_id).toContain('WHEELER-ERASE-');
    expect(eraseData.status).toContain('ERASED');
  });

  test('GET /api/finance/hawking-evaporation-dao and POST /stake verifies Hawking Evaporation DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/hawking-evaporation-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('HAWKING-EVAPORATION-DAO-01');
    expect(summary.total_staked_evaporation_capital_quadrillion_usd).toBeGreaterThanOrEqual(1100.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(42.0);
    expect(summary.active_evaporation_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/hawking-evaporation-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/hawking-evaporation-dao/stake', {
      data: { vault_id: 'HAWKING-TEMPERATURE-CORE', stake_volume_quadrillion_usd: 65.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('HAWKING-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 158: Berry-Pancharatnam Geometric Phase Holonomic Quantum Gate Bus
    const berryTab = page.locator('[data-testid="berry-holonomic-tab"]');
    await expect(berryTab).toBeVisible();
    await berryTab.click();

    await expect(page.locator('text=Berry-Pancharatnam Geometric Phase Holonomic Quantum Gate Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Berry Holonomic Channels & Geometric Manifolds')).toBeVisible({ timeout: 10000 });

    const synthBerryBtn = page.locator('[data-testid="synthesize-holonomic-gate-btn"]');
    await expect(synthBerryBtn).toBeVisible({ timeout: 10000 });
    await synthBerryBtn.click();
    await expect(page.locator('[data-testid="berry-holonomic-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Holonomic Gate Synthesized:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 159: Wheeler Delayed-Choice Quantum Eraser Causal Decoupling Sentinel
    const wheelerTab = page.locator('[data-testid="wheeler-eraser-tab"]');
    await expect(wheelerTab).toBeVisible();
    await wheelerTab.click();

    await expect(page.locator('text=Wheeler Delayed-Choice Quantum Eraser Causal Decoupling Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wheeler Quantum Eraser Sectors & Causal Bounds')).toBeVisible({ timeout: 10000 });

    const eraseBtn = page.locator('[data-testid="erase-which-way-btn"]');
    await expect(eraseBtn).toBeVisible({ timeout: 10000 });
    await eraseBtn.click();
    await expect(page.locator('[data-testid="wheeler-eraser-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Which-Way Information Erased:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 160: Hawking Radiation Unruh Temperature Black Hole Evaporation Arbitrage DAO
    const hawkingEvapTab = page.locator('[data-testid="hawking-evaporation-tab"]');
    await expect(hawkingEvapTab).toBeVisible();
    await hawkingEvapTab.click();

    await expect(page.locator('text=Hawking Radiation Unruh Temperature Black Hole Evaporation Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Black Hole Evaporation Tranches & Hawking Luminosity Pools')).toBeVisible({ timeout: 10000 });

    const stakeHawkingEvapBtn = page.locator('[data-testid="stake-hawking-evaporation-btn"]');
    await expect(stakeHawkingEvapBtn).toBeVisible({ timeout: 10000 });
    await stakeHawkingEvapBtn.click();
    await expect(page.locator('[data-testid="hawking-evaporation-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Evaporation Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LIV into global-scale-syndicate.spec.ts!")
