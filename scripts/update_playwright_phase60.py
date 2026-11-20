import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/laughlin-quasiparticle-bus and POST /modulate-laughlin verifies Laughlin Quasiparticle Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/laughlin-quasiparticle-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('LAUGHLIN-ANYON-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(5600.0);
    expect(telemetry.active_laughlin_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/laughlin-quasiparticle-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/laughlin-quasiparticle-bus/modulate-laughlin', {
      data: { channel_id: 'LAUGHLIN-NU-ONE-THIRD-ALPHA', braiding_phase_rad: 1.0472 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('LAUGHLIN-MOD-');
  });

  test('GET /api/security/goldstone-wilczek-sentinel and POST /clamp-baryon verifies Goldstone-Wilczek Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/goldstone-wilczek-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('GOLDSTONE-WILCZEK-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-158.0);
    expect(posture.active_baryon_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/goldstone-wilczek-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/goldstone-wilczek-sentinel/clamp-baryon', {
      data: { sector_id: 'GOLDSTONE-WILCZEK-CORE-ALPHA', chiral_angle_rad: 1.5708 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('GW-CLAMP-');
  });

  test('GET /api/finance/mock-modular-dao and POST /stake verifies Mock Modular Form DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/mock-modular-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('MOCK-MODULAR-DAO-01');
    expect(summary.total_staked_mock_modular_capital_quadrillion_usd).toBeGreaterThanOrEqual(1400.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(54.0);
    expect(summary.active_mock_modular_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/mock-modular-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/mock-modular-dao/stake', {
      data: { vault_id: 'DGM-MOCK-MODULAR-CORE', stake_volume_quadrillion_usd: 55.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('MOCK-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

if contract_target not in content:
    print(f"Error: contract target not found in {spec_path}")
    exit(1)

content = content.replace(contract_target, new_contracts + contract_target)

# 2. UI interaction injection target
ui_target = """    await expect(page.locator('text=Entropy Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('text=Entropy Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 176: Laughlin Quasiparticle Anyonic Fractionally Charged Interconnect Bus
    const laughlinAnyonicTab = page.locator('[data-testid="laughlin-anyonic-bus-tab"]');
    await expect(laughlinAnyonicTab).toBeVisible();
    await laughlinAnyonicTab.click();

    await expect(page.locator('text=Laughlin Quasiparticle Anyonic Fractionally Charged Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Laughlin Quasiparticle Channels & Fractional Statistics')).toBeVisible({ timeout: 10000 });

    const modulateLaughlinBtn = page.locator('[data-testid="modulate-laughlin-anyon-btn"]');
    await expect(modulateLaughlinBtn).toBeVisible({ timeout: 10000 });
    await modulateLaughlinBtn.click();
    await expect(page.locator('[data-testid="laughlin-anyonic-bus-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Laughlin Anyon Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 177: Goldstone-Wilczek Fractional Baryon Number Sentinel
    const goldstoneWilczekTab = page.locator('[data-testid="goldstone-wilczek-tab"]');
    await expect(goldstoneWilczekTab).toBeVisible();
    await goldstoneWilczekTab.click();

    await expect(page.locator('text=Goldstone-Wilczek Fractional Baryon Number Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Goldstone-Wilczek Baryon Sectors & Chiral Bag Bounds')).toBeVisible({ timeout: 10000 });

    const clampGwBtn = page.locator('[data-testid="clamp-goldstone-wilczek-btn"]');
    await expect(clampGwBtn).toBeVisible({ timeout: 10000 });
    await clampGwBtn.click();
    await expect(page.locator('[data-testid="goldstone-wilczek-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Goldstone-Wilczek Baryon Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 178: Dabholkar-Gopakumar-Murthy Non-Holomorphic Mock Modular Form Arbitrage DAO
    const mockModularTab = page.locator('[data-testid="mock-modular-dao-tab"]');
    await expect(mockModularTab).toBeVisible();
    await mockModularTab.click();

    await expect(page.locator('text=Dabholkar-Gopakumar-Murthy Non-Holomorphic Mock Modular Form Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mock Modular Shadow Vaults & Rademacher Series DEX')).toBeVisible({ timeout: 10000 });

    const stakeMockModularBtn = page.locator('[data-testid="stake-mock-modular-btn"]');
    await expect(stakeMockModularBtn).toBeVisible({ timeout: 10000 });
    await stakeMockModularBtn.click();
    await expect(page.locator('[data-testid="mock-modular-dao-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mock Modular Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print(f"Error: UI target not found in {spec_path}")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully updated {spec_path} with Phase LX Playwright tests!")
