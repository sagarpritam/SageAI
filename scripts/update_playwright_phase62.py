import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/kitaev-honeycomb-bus and POST /modulate-kitaev verifies Kitaev Honeycomb Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/kitaev-honeycomb-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('KITAEV-HONEYCOMB-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(6000.0);
    expect(telemetry.active_kitaev_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/kitaev-honeycomb-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/kitaev-honeycomb-bus/modulate-kitaev', {
      data: { channel_id: 'KITAEV-DIRAC-CONE-ALPHA', flux_bias_rad: 0.5236 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('KITAEV-MOD-');
  });

  test('GET /api/security/axion-wilczek-sentinel and POST /clamp-axion verifies Wilczek Axion Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/axion-wilczek-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('AXION-WILCZEK-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-162.0);
    expect(posture.active_axion_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/axion-wilczek-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/axion-wilczek-sentinel/clamp-axion', {
      data: { sector_id: 'WILCZEK-AXION-CORE-ALPHA', theta_angle_rad: 3.1416 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('AXION-CLAMP-');
  });

  test('GET /api/finance/vafa-witten-dao and POST /stake verifies Vafa-Witten S-Duality DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/vafa-witten-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('VAFA-WITTEN-DAO-01');
    expect(summary.total_staked_vafa_witten_capital_quadrillion_usd).toBeGreaterThanOrEqual(1500.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(58.0);
    expect(summary.active_vafa_witten_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/vafa-witten-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/vafa-witten-dao/stake', {
      data: { vault_id: 'VAFA-WITTEN-CORE-ALPHA', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('VAFA-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="osv-topological-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=OSV Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="osv-topological-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=OSV Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 182: Kitaev Honeycomb Toric Spin-Liquid Optical Interconnect Bus
    const kitaevHoneycombTab = page.locator('[data-testid="kitaev-honeycomb-tab"]');
    await expect(kitaevHoneycombTab).toBeVisible();
    await kitaevHoneycombTab.click();

    await expect(page.locator('text=Kitaev Honeycomb Toric Spin-Liquid Optical Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kitaev Honeycomb Spin-Liquid Waveguide Channels')).toBeVisible({ timeout: 10000 });

    const modulateKitaevBtn = page.locator('[data-testid="modulate-kitaev-btn"]');
    await expect(modulateKitaevBtn).toBeVisible({ timeout: 10000 });
    await modulateKitaevBtn.click();
    await expect(page.locator('[data-testid="kitaev-honeycomb-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kitaev Honeycomb Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 183: Wilczek Dynamical Axion Electrodynamics Sentinel
    const axionWilczekTab = page.locator('[data-testid="axion-wilczek-tab"]');
    await expect(axionWilczekTab).toBeVisible();
    await axionWilczekTab.click();

    await expect(page.locator('text=Wilczek Dynamical Axion Electrodynamics Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Axion Electrodynamics Magnetoelectric Sectors')).toBeVisible({ timeout: 10000 });

    const clampAxionBtn = page.locator('[data-testid="clamp-axion-btn"]');
    await expect(clampAxionBtn).toBeVisible({ timeout: 10000 });
    await clampAxionBtn.click();
    await expect(page.locator('[data-testid="axion-wilczek-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wilczek Axion Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 184: Vafa-Witten S-Duality Topological Partition Function Arbitrage DAO
    const vafaWittenTab = page.locator('[data-testid="vafa-witten-tab"]');
    await expect(vafaWittenTab).toBeVisible();
    await vafaWittenTab.click();

    await expect(page.locator('text=Vafa-Witten S-Duality Topological Partition Function Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vafa-Witten Modular S-Duality Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeVafaWittenBtn = page.locator('[data-testid="stake-vafa-witten-btn"]');
    await expect(stakeVafaWittenBtn).toBeVisible({ timeout: 10000 });
    await stakeVafaWittenBtn.click();
    await expect(page.locator('[data-testid="vafa-witten-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vafa-Witten Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXII!")
