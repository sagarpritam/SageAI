import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const mntRes = await request.post('/api/finance/interstellar-currency/mint-currency', {
      data: { vault_id: 'isrc-vault-sol-01', amount_isrc: 5000000.0 },
    });
    expect(mntRes.status()).toBe(200);
    const mntData = await mntRes.json();
    expect(mntData.success).toBe(true);
    expect(mntData.status).toBe('ISRC_CURRENCY_MINTED');
  });"""

NEW_API_TESTS = """    const mntRes = await request.post('/api/finance/interstellar-currency/mint-currency', {
      data: { vault_id: 'isrc-vault-sol-01', amount_isrc: 5000000.0 },
    });
    expect(mntRes.status()).toBe(200);
    const mntData = await mntRes.json();
    expect(mntData.success).toBe(true);
    expect(mntData.status).toBe('ISRC_CURRENCY_MINTED');
  });

  test('GET /api/security/warp-metric-perimeter and POST /scan-distortion verifies Warp Perimeter Guard', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/warp-metric-perimeter/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.perimeter_radius_km).toBeGreaterThanOrEqual(500000.0);
    expect(posture.cloaked_singularity_detection_ratio).toBeGreaterThanOrEqual(0.99);

    const senRes = await request.get('/api/security/warp-metric-perimeter/sensors');
    expect(senRes.status()).toBe(200);
    const sensors = await senRes.json();
    expect(sensors.length).toBeGreaterThanOrEqual(4);

    const scnRes = await request.post('/api/security/warp-metric-perimeter/scan-distortion', {
      data: { sensor_id: 'sensor-lagrange-l1-01', target_radius_km: 750000.0 },
    });
    expect(scnRes.status()).toBe(200);
    const scnData = await scnRes.json();
    expect(scnData.success).toBe(true);
    expect(scnData.status).toBe('WARP_METRIC_DISTORTION_SCANNED');
  });

  test('GET /api/infrastructure/planetary-core-thermoelectric and POST /harvest-core verifies Planetary Core Geothermal Ring', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/planetary-core-thermoelectric/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.extracted_thermal_power_terawatts).toBeGreaterThanOrEqual(40.0);
    expect(telemetry.operating_depth_km).toBeGreaterThanOrEqual(30.0);

    const rngRes = await request.get('/api/infrastructure/planetary-core-thermoelectric/rings');
    expect(rngRes.status()).toBe(200);
    const rings = await rngRes.json();
    expect(rings.length).toBeGreaterThanOrEqual(4);

    const hrvRes = await request.post('/api/infrastructure/planetary-core-thermoelectric/harvest-core', {
      data: { ring_id: 'ring-moho-pacific-01', extraction_duration_hours: 24.0 },
    });
    expect(hrvRes.status()).toBe(200);
    const hrvData = await hrvRes.json();
    expect(hrvData.success).toBe(true);
    expect(hrvData.status).toBe('CORE_GEOTHERMAL_ENERGY_HARVESTED');
  });

  test('GET /api/finance/kardashev-futures-exchange and POST /clear-trade verifies Kardashev Futures Exchange', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/kardashev-futures-exchange/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_open_interest_usd).toBeGreaterThanOrEqual(50000000000.0);
    expect(summary.notional_energy_underwritten_petawatt_hours).toBeGreaterThanOrEqual(1000.0);

    const cntRes = await request.get('/api/finance/kardashev-futures-exchange/contracts');
    expect(cntRes.status()).toBe(200);
    const contracts = await cntRes.json();
    expect(contracts.length).toBeGreaterThanOrEqual(4);

    const clrRes = await request.post('/api/finance/kardashev-futures-exchange/clear-trade', {
      data: { contract_id: 'kex-contract-dyson-01', contracts_count: 1500 },
    });
    expect(clrRes.status()).toBe(200);
    const clrData = await clrRes.json();
    expect(clrData.success).toBe(true);
    expect(clrData.status).toBe('KARDASHEV_TRADE_CLEARED');
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXIII API contract tests.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const mintISRCBtn = page.locator('[data-testid="mint-isrc-currency-btn"]');
    await expect(mintISRCBtn).toBeVisible({ timeout: 10000 });
    await mintISRCBtn.click();
    await expect(page.locator('[data-testid="isrc-mint-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=ISRC Energy Minting Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const mintISRCBtn = page.locator('[data-testid="mint-isrc-currency-btn"]');
    await expect(mintISRCBtn).toBeVisible({ timeout: 10000 });
    await mintISRCBtn.click();
    await expect(page.locator('[data-testid="isrc-mint-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=ISRC Energy Minting Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 97: Warp-Bubble Spacetime Metric Distortion Perimeter Guard
    const warpTab = page.locator('[data-testid="warp-metric-perimeter-tab"]');
    await expect(warpTab).toBeVisible();
    await warpTab.click();

    await expect(page.locator('text=Warp-Bubble Spacetime Metric Distortion Perimeter Guard').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Graviton Tensor Curvature Interferometer Array')).toBeVisible({ timeout: 10000 });

    const scanWarpBtn = page.locator('[data-testid="scan-warp-distortion-btn"]');
    await expect(scanWarpBtn).toBeVisible({ timeout: 10000 });
    await scanWarpBtn.click();
    await expect(page.locator('[data-testid="warp-distortion-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Warp Distortion Detection Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 98: Planetary Core Geothermal Thermoelectric Direct-Conversion Ring
    const planetaryCoreTab = page.locator('[data-testid="planetary-core-thermoelectric-tab"]');
    await expect(planetaryCoreTab).toBeVisible();
    await planetaryCoreTab.click();

    await expect(page.locator('text=Planetary Core Geothermal Thermoelectric Direct-Conversion Ring').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Superconducting Moho Boundary Thermoelectric Rings')).toBeVisible({ timeout: 10000 });

    const harvestCoreBtn = page.locator('[data-testid="harvest-planetary-core-btn"]');
    await expect(harvestCoreBtn).toBeVisible({ timeout: 10000 });
    await harvestCoreBtn.click();
    await expect(page.locator('[data-testid="planetary-core-harvest-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Planetary Core Energy Harvest Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 99: Kardashev Energy Forward Futures & Basel V Inter-Stellar Exchange (K-EX)
    const kexTab = page.locator('[data-testid="kardashev-futures-exchange-tab"]');
    await expect(kexTab).toBeVisible();
    await kexTab.click();

    await expect(page.locator('text=Kardashev Energy Forward Futures & Basel V Inter-Stellar Exchange (K-EX)').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Basel V Inter-Stellar Kardashev Energy Futures Order Book')).toBeVisible({ timeout: 10000 });

    const clearKexTradeBtn = page.locator('[data-testid="clear-kardashev-trade-btn"]');
    await expect(clearKexTradeBtn).toBeVisible({ timeout: 10000 });
    await clearKexTradeBtn.click();
    await expect(page.locator('[data-testid="kardashev-trade-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kardashev Energy Trade Clearing Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXIII UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXIII successfully!")
