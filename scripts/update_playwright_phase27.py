spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/photonic-topological-qkd and POST /route-key verifies Photonic Topological QKD Mesh', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/photonic-topological-qkd/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.aggregate_secret_key_rate_gbps).toBeGreaterThanOrEqual(30.0);
    expect(posture.active_topological_waveguide_nodes).toBeGreaterThanOrEqual(32);

    const wvgRes = await request.get('/api/security/photonic-topological-qkd/waveguides');
    expect(wvgRes.status()).toBe(200);
    const waveguides = await wvgRes.json();
    expect(waveguides.length).toBeGreaterThanOrEqual(4);

    const rtdRes = await request.post('/api/security/photonic-topological-qkd/route-key', {
      data: { waveguide_id: 'topo-wvg-nyc-wallst-01', key_volume_gb: 250.0 },
    });
    expect(rtdRes.status()).toBe(200);
    const rtdData = await rtdRes.json();
    expect(rtdData.success).toBe(true);
    expect(rtdData.status).toBe('TOPOLOGICAL_QUANTUM_KEY_ROUTED');
  });

  test('GET /api/infrastructure/stratospheric-aerosol-albedo and POST /disperse-aerosol verifies Stratospheric Aerosol Injection Hypergrid', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/stratospheric-aerosol-albedo/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.global_cooling_forcing_mw_per_m2).toBeGreaterThanOrEqual(1000.0);
    expect(telemetry.active_stratospheric_uas_drones).toBeGreaterThanOrEqual(20);

    const fltRes = await request.get('/api/infrastructure/stratospheric-aerosol-albedo/fleets');
    expect(fltRes.status()).toBe(200);
    const fleets = await fltRes.json();
    expect(fleets.length).toBeGreaterThanOrEqual(4);

    const dspRes = await request.post('/api/infrastructure/stratospheric-aerosol-albedo/disperse-aerosol', {
      data: { fleet_id: 'aerosol-fleet-equatorial-01', tons: 120.0 },
    });
    expect(dspRes.status()).toBe(200);
    const dspData = await dspRes.json();
    expect(dspData.success).toBe(true);
    expect(dspData.status).toBe('ALBEDO_MODIFICATION_DISPERSED');
  });

  test('GET /api/finance/sovereign-platinum-iridium-depository and POST /settle-catalyst verifies Sovereign Platinum-Iridium Depository', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-platinum-iridium-depository/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_iridium_troy_oz).toBeGreaterThanOrEqual(10000.0);
    expect(summary.depository_valuation_usd).toBeGreaterThanOrEqual(2000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-platinum-iridium-depository/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-platinum-iridium-depository/settle-catalyst', {
      data: { vault_id: 'pgm-vault-zurich-01', settlement_usd: 25000000.0, iridium_oz: 250.0, platinum_oz: 1000.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('HYDROGEN_CATALYST_FORWARD_SETTLED');
  });
"""

api_anchor = """    const stlRes = await request.post('/api/finance/sovereign-cobalt-nickel-depository/settle-hedging', {
      data: { vault_id: 'nodule-vault-manzanillo-01', settlement_usd: 65000000.0, cobalt_tons: 75.0, nickel_tons: 325.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('BATTERY_MINERALS_HEDGING_SETTLED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXVII API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 79: Photonic Topological Insulator Backscattering-Immune QKD Mesh
    const topoTab = page.locator('[data-testid="photonic-topological-qkd-tab"]');
    await expect(topoTab).toBeVisible();
    await topoTab.click();

    await expect(page.locator('text=Photonic Topological Insulator Backscattering-Immune Quantum Key Distribution Mesh')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Metropolitan Topological Waveguide Optical Links')).toBeVisible({ timeout: 10000 });

    const routeTopoBtn = page.locator('[data-testid="route-topological-key-btn"]');
    await expect(routeTopoBtn).toBeVisible({ timeout: 10000 });
    await routeTopoBtn.click();
    await expect(page.locator('[data-testid="topological-qkd-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Topological Key Routing Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 80: Stratospheric Aerosol Injection Albedo Modification & Climate Risk Hypergrid
    const albedoTab = page.locator('[data-testid="stratospheric-albedo-tab"]');
    await expect(albedoTab).toBeVisible();
    await albedoTab.click();

    await expect(page.locator('text=Autonomous Stratospheric Aerosol Injection Albedo Modification & Climate Risk Platform')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Stratospheric Autonomous Drone Fleets')).toBeVisible({ timeout: 10000 });

    const disperseAerosolBtn = page.locator('[data-testid="disperse-calcite-aerosol-btn"]');
    await expect(disperseAerosolBtn).toBeVisible({ timeout: 10000 });
    await disperseAerosolBtn.click();
    await expect(page.locator('[data-testid="aerosol-disperse-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Calcite Aerosol Dispersal Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 81: Sovereign Platinum-Group Green Hydrogen Catalyst Depository & Electrolyzer Hedging
    const pgmTab = page.locator('[data-testid="sovereign-platinum-iridium-depository-tab"]');
    await expect(pgmTab).toBeVisible();
    await pgmTab.click();

    await expect(page.locator('text=Sovereign Platinum-Group Green Hydrogen Catalyst Depository & Electrolyzer Hedging Facility')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sovereign High-Security PGM Precious Metals Vaults')).toBeVisible({ timeout: 10000 });

    const settleCatalystBtn = page.locator('[data-testid="settle-catalyst-hedging-btn"]');
    await expect(settleCatalystBtn).toBeVisible({ timeout: 10000 });
    await settleCatalystBtn.click();
    await expect(page.locator('[data-testid="catalyst-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Catalyst Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const settleCobaltNickelBtn = page.locator('[data-testid="settle-cobalt-nickel-btn"]');
    await expect(settleCobaltNickelBtn).toBeVisible({ timeout: 10000 });
    await settleCobaltNickelBtn.click();
    await expect(page.locator('[data-testid="cobalt-nickel-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Polymetallic Nodule Hedging Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXVII interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXVII successfully!")
