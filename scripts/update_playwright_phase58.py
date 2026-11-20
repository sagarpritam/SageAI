import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/spinor-bec-magnon and POST /modulate-magnon verifies Spinor BEC Magnon Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/spinor-bec-magnon/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('SPINOR-BEC-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(5200.0);
    expect(telemetry.active_magnon_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/spinor-bec-magnon/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/spinor-bec-magnon/modulate-magnon', {
      data: { channel_id: 'SPINOR-FERRO-ALPHA', magnetization_angle_rad: 0.785 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('SPINOR-MOD-');
  });

  test('GET /api/security/witten-dyon-sentinel and POST /clamp-dyon verifies Witten Dyon Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/witten-dyon-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('WITTEN-DYON-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-154.0);
    expect(posture.active_dyon_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/witten-dyon-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/witten-dyon-sentinel/clamp-dyon', {
      data: { sector_id: 'WITTEN-DYON-POLARIZATION-ALPHA', theta_angle_rad: 3.14159 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('DYON-CLAMP-');
  });

  test('GET /api/finance/modave-attractor-dao and POST /stake verifies Modave Attractor DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/modave-attractor-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('MODAVE-ATTRACTOR-DAO-01');
    expect(summary.total_staked_attractor_capital_quadrillion_usd).toBeGreaterThanOrEqual(1300.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(50.0);
    expect(summary.active_attractor_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/modave-attractor-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/modave-attractor-dao/stake', {
      data: { vault_id: 'FKS-CENTRAL-CHARGE-CORE', stake_volume_quadrillion_usd: 90.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('MODAVE-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

if contract_target not in content:
    print(f"Error: contract target not found in {spec_path}")
    exit(1)

content = content.replace(contract_target, new_contracts + contract_target)

# 2. UI interaction injection target
ui_target = """    await expect(page.locator('text=Cobordism Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('text=Cobordism Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 170: Spinor Bose-Einstein Condensate Magnon Goldstone Interconnect Bus
    const spinorBecTab = page.locator('[data-testid="spinor-bec-tab"]');
    await expect(spinorBecTab).toBeVisible();
    await spinorBecTab.click();

    await expect(page.locator('text=Spinor Bose-Einstein Condensate Magnon Goldstone Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Spinor BEC Magnon Channels & Goldstone Modes')).toBeVisible({ timeout: 10000 });

    const modulateSpinorBtn = page.locator('[data-testid="modulate-spinor-magnon-btn"]');
    await expect(modulateSpinorBtn).toBeVisible({ timeout: 10000 });
    await modulateSpinorBtn.click();
    await expect(page.locator('[data-testid="spinor-bec-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Magnon Mode Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 171: Axion String Witten Effect Topological Charge Sentinel
    const wittenDyonTab = page.locator('[data-testid="witten-dyon-tab"]');
    await expect(wittenDyonTab).toBeVisible();
    await wittenDyonTab.click();

    await expect(page.locator('text=Axion String Witten Effect Topological Charge Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Axion String Dyon Sectors & Polarization Bounds')).toBeVisible({ timeout: 10000 });

    const clampDyonBtn = page.locator('[data-testid="clamp-witten-dyon-btn"]');
    await expect(clampDyonBtn).toBeVisible({ timeout: 10000 });
    await clampDyonBtn.click();
    await expect(page.locator('[data-testid="witten-dyon-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Witten Dyon Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 172: Ferrara-Kallosh-Strominger Modave Black Hole Attractor Mechanism Arbitrage DAO
    const modaveAttractorTab = page.locator('[data-testid="modave-attractor-tab"]');
    await expect(modaveAttractorTab).toBeVisible();
    await modaveAttractorTab.click();

    await expect(page.locator('text=Ferrara-Kallosh-Strominger Modave Black Hole Attractor Mechanism Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Calabi-Yau Moduli Attractor Vaults & Central Charge Pools')).toBeVisible({ timeout: 10000 });

    const stakeModaveBtn = page.locator('[data-testid="stake-modave-attractor-btn"]');
    await expect(stakeModaveBtn).toBeVisible({ timeout: 10000 });
    await stakeModaveBtn.click();
    await expect(page.locator('[data-testid="modave-attractor-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Attractor Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print(f"Error: UI target not found in {spec_path}")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully updated {spec_path} with Phase LVIII Playwright tests!")
