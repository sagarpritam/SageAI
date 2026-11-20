import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/lsm-spinon-bus and POST /modulate-spinon verifies LSM Spinon Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/lsm-spinon-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('LSM-SPINON-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(5400.0);
    expect(telemetry.active_spinon_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/lsm-spinon-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/lsm-spinon-bus/modulate-spinon', {
      data: { channel_id: 'LSM-SPINON-EXCITATION-ALPHA', spinon_momentum_k_rad: 1.5708 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('LSM-MOD-');
  });

  test('GET /api/security/jackiw-rebbi-sentinel and POST /clamp-soliton verifies Jackiw-Rebbi Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/jackiw-rebbi-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('JACKIW-REBBI-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-156.0);
    expect(posture.active_soliton_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/jackiw-rebbi-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/jackiw-rebbi-sentinel/clamp-soliton', {
      data: { sector_id: 'JACKIW-REBBI-ZERO-MODE-ALPHA', soliton_displacement_nm: 0.05 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('JACKIW-CLAMP-');
  });

  test('GET /api/finance/sen-entropy-dao and POST /stake verifies Sen Entropy DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sen-entropy-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('SEN-ENTROPY-DAO-01');
    expect(summary.total_staked_entropy_capital_quadrillion_usd).toBeGreaterThanOrEqual(1350.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(52.0);
    expect(summary.active_entropy_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/sen-entropy-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/sen-entropy-dao/stake', {
      data: { vault_id: 'SEN-ENTROPY-FUNCTION-CORE', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('SEN-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

if contract_target not in content:
    print(f"Error: contract target not found in {spec_path}")
    exit(1)

content = content.replace(contract_target, new_contracts + contract_target)

# 2. UI interaction injection target
ui_target = """    await expect(page.locator('text=Attractor Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('text=Attractor Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 173: Lieb-Schultz-Mattis Fractionalized Spinon Interconnect Bus
    const lsmSpinonTab = page.locator('[data-testid="lsm-spinon-tab"]');
    await expect(lsmSpinonTab).toBeVisible();
    await lsmSpinonTab.click();

    await expect(page.locator('text=Lieb-Schultz-Mattis Fractionalized Spinon Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=LSM Spinon Channels & Fractionalized Excitation Modes')).toBeVisible({ timeout: 10000 });

    const modulateLsmBtn = page.locator('[data-testid="modulate-lsm-spinon-btn"]');
    await expect(modulateLsmBtn).toBeVisible({ timeout: 10000 });
    await modulateLsmBtn.click();
    await expect(page.locator('[data-testid="lsm-spinon-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Spinon Mode Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 174: Jackiw-Rebbi Soliton Fermion Fractionalization Sentinel
    const jackiwRebbiTab = page.locator('[data-testid="jackiw-rebbi-tab"]');
    await expect(jackiwRebbiTab).toBeVisible();
    await jackiwRebbiTab.click();

    await expect(page.locator('text=Jackiw-Rebbi Soliton Fermion Fractionalization Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Jackiw-Rebbi Soliton Sectors & Fractional Zero Modes')).toBeVisible({ timeout: 10000 });

    const clampJackiwBtn = page.locator('[data-testid="clamp-jackiw-soliton-btn"]');
    await expect(clampJackiwBtn).toBeVisible({ timeout: 10000 });
    await clampJackiwBtn.click();
    await expect(page.locator('[data-testid="jackiw-rebbi-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Jackiw-Rebbi Soliton Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 175: Ashoke Sen Quantum Entropy Function Extremal Microstate Arbitrage DAO
    const senEntropyTab = page.locator('[data-testid="sen-entropy-tab"]');
    await expect(senEntropyTab).toBeVisible();
    await senEntropyTab.click();

    await expect(page.locator('text=Ashoke Sen Quantum Entropy Function Extremal Microstate Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Quantum Horizon Entropy Vaults & Microstate Counting Pools')).toBeVisible({ timeout: 10000 });

    const stakeSenBtn = page.locator('[data-testid="stake-sen-entropy-btn"]');
    await expect(stakeSenBtn).toBeVisible({ timeout: 10000 });
    await stakeSenBtn.click();
    await expect(page.locator('[data-testid="sen-entropy-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Entropy Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print(f"Error: UI target not found in {spec_path}")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully updated {spec_path} with Phase LIX Playwright tests!")
