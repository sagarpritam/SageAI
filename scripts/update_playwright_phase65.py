import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/morava-k-theory-bus and POST /modulate-morava verifies Morava K-Theory Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/morava-k-theory-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('MORAVA-K-THEORY-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(6600.0);
    expect(telemetry.active_morava_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/morava-k-theory-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/morava-k-theory-bus/modulate-morava', {
      data: { channel_id: 'MORAVA-K3-CHROMATIC-ALPHA', formal_group_bias_rad: 1.4142 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('MORAVA-MOD-');
  });

  test('GET /api/security/aps-eta-sentinel and POST /clamp-aps verifies APS Eta Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/aps-eta-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('APS-ETA-SENTINEL-01');
    expect(posture.boundary_anomaly_rejection_db).toBeLessThanOrEqual(-168.0);
    expect(posture.active_aps_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/aps-eta-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/aps-eta-sentinel/clamp-aps', {
      data: { sector_id: 'APS-SPECTRAL-CORE-ALPHA', spectral_bias_rad: 0.7071 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('APS-CLAMP-');
  });

  test('GET /api/finance/grothendieck-serre-dao and POST /stake verifies Grothendieck-Serre DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/grothendieck-serre-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('GROTHENDIECK-SERRE-DAO-01');
    expect(summary.total_staked_torsor_capital_quadrillion_usd).toBeGreaterThanOrEqual(1650.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(64.0);
    expect(summary.active_torsor_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/grothendieck-serre-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/grothendieck-serre-dao/stake', {
      data: { vault_id: 'GROTHENDIECK-SERRE-CORE-ALPHA', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('TORSOR-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="donaldson-thomas-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Donaldson-Thomas Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="donaldson-thomas-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Donaldson-Thomas Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 191: Moore-Tate Morava K-Theory Chromatic Interconnect Bus
    const moravaKTheoryTab = page.locator('[data-testid="morava-k-theory-tab"]');
    await expect(moravaKTheoryTab).toBeVisible();
    await moravaKTheoryTab.click();

    await expect(page.locator('text=Moore-Tate Morava K-Theory Chromatic Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Morava K(3) Chromatic Filtration Waveguide Channels')).toBeVisible({ timeout: 10000 });

    const modulateMoravaBtn = page.locator('[data-testid="modulate-morava-btn"]');
    await expect(modulateMoravaBtn).toBeVisible({ timeout: 10000 });
    await modulateMoravaBtn.click();
    await expect(page.locator('[data-testid="morava-k-theory-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Morava K-Theory Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 192: Atiyah-Patodi-Singer Eta-Invariant Spectral Flow Sentinel
    const apsEtaTab = page.locator('[data-testid="aps-eta-tab"]');
    await expect(apsEtaTab).toBeVisible();
    await apsEtaTab.click();

    await expect(page.locator('text=Atiyah-Patodi-Singer Eta-Invariant Spectral Flow Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Atiyah-Patodi-Singer Spectral Asymmetry Sectors')).toBeVisible({ timeout: 10000 });

    const clampApsBtn = page.locator('[data-testid="clamp-aps-btn"]');
    await expect(clampApsBtn).toBeVisible({ timeout: 10000 });
    await clampApsBtn.click();
    await expect(page.locator('[data-testid="aps-eta-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=APS Eta Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 193: Grothendieck-Serre Principal Bundle Torsor Arbitrage DAO
    const grothendieckSerreTab = page.locator('[data-testid="grothendieck-serre-tab"]');
    await expect(grothendieckSerreTab).toBeVisible();
    await grothendieckSerreTab.click();

    await expect(page.locator('text=Grothendieck-Serre Principal Bundle Torsor Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grothendieck-Serre Nisnevich Torsor Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeTorsorBtn = page.locator('[data-testid="stake-torsor-btn"]');
    await expect(stakeTorsorBtn).toBeVisible({ timeout: 10000 });
    await stakeTorsorBtn.click();
    await expect(page.locator('[data-testid="grothendieck-serre-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grothendieck-Serre Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXV!")
