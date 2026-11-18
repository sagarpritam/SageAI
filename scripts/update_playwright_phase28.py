spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/hfgw-cryptographic-perimeter and POST /generate-spacetime-beacon verifies HFGW Cryptographic Perimeter', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/hfgw-cryptographic-perimeter/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.aggregate_beacon_entropy_gbps).toBeGreaterThanOrEqual(50.0);
    expect(posture.electromagnetic_shielding_penetration_pct).toBe(100.0);

    const intRes = await request.get('/api/security/hfgw-cryptographic-perimeter/interferometers');
    expect(intRes.status()).toBe(200);
    const interferometers = await intRes.json();
    expect(interferometers.length).toBeGreaterThanOrEqual(4);

    const bcnRes = await request.post('/api/security/hfgw-cryptographic-perimeter/generate-spacetime-beacon', {
      data: { node_id: 'hfgw-node-geneva-cern-01', entropy_bits: 4096 },
    });
    expect(bcnRes.status()).toBe(200);
    const bcnData = await bcnRes.json();
    expect(bcnData.success).toBe(true);
    expect(bcnData.status).toBe('SPACETIME_BEACON_EMITTED');
  });

  test('GET /api/infrastructure/hypersonic-waverider and POST /dispatch-flight verifies Hypersonic WaveRider Hypergrid', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/hypersonic-waverider/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.cruising_speed_mach).toBeGreaterThanOrEqual(14.0);
    expect(telemetry.successful_orbital_reentry_rate_pct).toBe(100.0);

    const corRes = await request.get('/api/infrastructure/hypersonic-waverider/corridors');
    expect(corRes.status()).toBe(200);
    const corridors = await corRes.json();
    expect(corridors.length).toBeGreaterThanOrEqual(4);

    const dspRes = await request.post('/api/infrastructure/hypersonic-waverider/dispatch-flight', {
      data: { corridor_id: 'waverider-corridor-tokyo-frankfurt-01', payload_tons: 15.0 },
    });
    expect(dspRes.status()).toBe(200);
    const dspData = await dspRes.json();
    expect(dspData.success).toBe(true);
    expect(dspData.status).toBe('HYPERSONIC_PAYLOAD_DISPATCHED');
  });

  test('GET /api/finance/sovereign-lunar-ice and POST /settle-hydration-forward verifies Sovereign Lunar Ice Syndicate', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-lunar-ice/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_extracted_polar_ice_metric_tons).toBeGreaterThanOrEqual(50000.0);
    expect(summary.syndicate_valuation_usd).toBeGreaterThanOrEqual(4000000000.0);

    const resRes = await request.get('/api/finance/sovereign-lunar-ice/reserves');
    expect(resRes.status()).toBe(200);
    const reserves = await resRes.json();
    expect(reserves.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-lunar-ice/settle-hydration-forward', {
      data: { reserve_id: 'lunar-ice-res-shackleton-01', settlement_usd: 45000000.0, water_ice_tons: 750.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('LUNAR_HYDRATION_FORWARD_SETTLED');
  });
"""

api_anchor = """    const stlRes = await request.post('/api/finance/sovereign-platinum-iridium-depository/settle-catalyst', {
      data: { vault_id: 'pgm-vault-zurich-01', settlement_usd: 25000000.0, iridium_oz: 250.0, platinum_oz: 1000.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('HYDROGEN_CATALYST_FORWARD_SETTLED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXVIII API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 82: High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter
    const hfgwTab = page.locator('[data-testid="hfgw-cryptographic-perimeter-tab"]');
    await expect(hfgwTab).toBeVisible();
    await hfgwTab.click();

    await expect(page.locator('text=High-Frequency Gravitational Wave (HFGW) Cryptographic Perimeter & Relativistic Spacetime Beacon')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Underground Resonant Microwave Cavity Interferometers')).toBeVisible({ timeout: 10000 });

    const emitBeaconBtn = page.locator('[data-testid="generate-spacetime-beacon-btn"]');
    await expect(emitBeaconBtn).toBeVisible({ timeout: 10000 });
    await emitBeaconBtn.click();
    await expect(page.locator('[data-testid="hfgw-beacon-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Spacetime Beacon Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 83: Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid
    const waveriderTab = page.locator('[data-testid="hypersonic-waverider-tab"]');
    await expect(waveriderTab).toBeVisible();
    await waveriderTab.click();

    await expect(page.locator('text=Trans-Atmospheric Sub-Orbital Hypersonic WaveRider Logistics Hyper-Grid')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-Orbital WaveRider Point-to-Point Hyper-Corridors')).toBeVisible({ timeout: 10000 });

    const dispatchWaveriderBtn = page.locator('[data-testid="dispatch-waverider-flight-btn"]');
    await expect(dispatchWaveriderBtn).toBeVisible({ timeout: 10000 });
    await dispatchWaveriderBtn.click();
    await expect(page.locator('[data-testid="waverider-flight-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Hypersonic Flight Dispatch Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 84: Sovereign Lunar Volatile & Polar Ice Forward Hydration Syndicate
    const lunarIceTab = page.locator('[data-testid="sovereign-lunar-ice-syndicate-tab"]');
    await expect(lunarIceTab).toBeVisible();
    await lunarIceTab.click();

    await expect(page.locator('text=Sovereign Lunar Volatile & Polar Ice Forward Hydration Syndicate & Propellant Depository')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Shackleton & South Pole Cryogenic Ice Silos')).toBeVisible({ timeout: 10000 });

    const settleHydrationBtn = page.locator('[data-testid="settle-lunar-hydration-btn"]');
    await expect(settleHydrationBtn).toBeVisible({ timeout: 10000 });
    await settleHydrationBtn.click();
    await expect(page.locator('[data-testid="lunar-ice-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lunar Hydration Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const settleCatalystBtn = page.locator('[data-testid="settle-catalyst-hedging-btn"]');
    await expect(settleCatalystBtn).toBeVisible({ timeout: 10000 });
    await settleCatalystBtn.click();
    await expect(page.locator('[data-testid="catalyst-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Catalyst Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXVIII interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXVIII successfully!")
