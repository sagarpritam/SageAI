spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/quantum-entangled-clock and POST /synchronize-mesh verifies Quantum Entangled Clock Network', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/quantum-entangled-clock/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.femtosecond_timing_jitter_fs).toBeLessThanOrEqual(20.0);
    expect(posture.satellite_free_space_optical_links).toBeGreaterThanOrEqual(8);

    const nodeRes = await request.get('/api/security/quantum-entangled-clock/nodes');
    expect(nodeRes.status()).toBe(200);
    const nodes = await nodeRes.json();
    expect(nodes.length).toBeGreaterThanOrEqual(4);

    const syncRes = await request.post('/api/security/quantum-entangled-clock/synchronize-mesh', {
      data: { node_id: 'clock-node-boulder-nist', target_geoid_height_mm: 1.5 },
    });
    expect(syncRes.status()).toBe(200);
    const syncData = await syncRes.json();
    expect(syncData.success).toBe(true);
    expect(syncData.status).toBe('OPTICAL_COMB_SYNCHRONIZED');
  });

  test('GET /api/infrastructure/subsea-co2-mineralization and POST /inject-co2 verifies Subsea CO2 Mineralization Loop', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/subsea-co2-mineralization/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.total_annual_capacity_mt).toBeGreaterThanOrEqual(30.0);
    expect(telemetry.seismic_integrity_index).toBeGreaterThanOrEqual(0.999);

    const wellRes = await request.get('/api/infrastructure/subsea-co2-mineralization/injection-wells');
    expect(wellRes.status()).toBe(200);
    const wells = await wellRes.json();
    expect(wells.length).toBeGreaterThanOrEqual(4);

    const injRes = await request.post('/api/infrastructure/subsea-co2-mineralization/inject-co2', {
      data: { well_id: 'wellhead-reykjanes-ridge-01', injected_tons: 5000.0 },
    });
    expect(injRes.status()).toBe(200);
    const injData = await injRes.json();
    expect(injData.success).toBe(true);
    expect(injData.status).toBe('BASALTIC_MINERALIZATION_SEALED');
  });

  test('GET /api/finance/sovereign-neodymium-depository and POST /settle-offtake verifies Sovereign Neodymium Depository', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-neodymium-depository/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_stock_ndfeb_metric_tons).toBeGreaterThanOrEqual(8000.0);
    expect(summary.depository_valuation_usd).toBeGreaterThanOrEqual(3000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-neodymium-depository/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-neodymium-depository/settle-offtake', {
      data: { vault_id: 'ndfeb-depot-rotterdam-01', settlement_usd: 85000000.0, ndfeb_metric_tons: 212.5 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('PERMANENT_MAGNET_OFFTAKE_SETTLED');
  });
"""

api_anchor = """    const stlRes = await request.post('/api/finance/sovereign-helium3-depository/settle-forward', {
      data: { vault_id: 'he3-vault-shackleton-01', settlement_usd: 100000000.0, he3_kg_allocated: 10.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('HELIUM3_FUSION_FORWARD_SETTLED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXV API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 73: Global Quantum-Entangled Atomic Clock Optical Comb Mesh & Relativistic Geodesy Reference
    const quantumClockTab = page.locator('[data-testid="quantum-entangled-clock-tab"]');
    await expect(quantumClockTab).toBeVisible();
    await quantumClockTab.click();

    await expect(page.locator('text=Global Quantum-Entangled Atomic Clock Optical Comb Mesh & Relativistic Geodesy Reference')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Primary Strontium Optical Lattice Clock Anchor Nodes')).toBeVisible({ timeout: 10000 });

    const syncOpticalClockBtn = page.locator('[data-testid="sync-optical-clock-btn"]');
    await expect(syncOpticalClockBtn).toBeVisible({ timeout: 10000 });
    await syncOpticalClockBtn.click();
    await expect(page.locator('[data-testid="optical-clock-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Optical Comb Synchronization Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 74: Basaltic Subsea Carbon Mineralization & Geothermal Basalt Injection HyperLoop
    const subseaCo2Tab = page.locator('[data-testid="subsea-co2-mineralization-tab"]');
    await expect(subseaCo2Tab).toBeVisible();
    await subseaCo2Tab.click();

    await expect(page.locator('text=Basaltic Subsea Carbon Mineralization & Geothermal Basalt Injection HyperLoop')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Subsea Basaltic Injection Wellheads')).toBeVisible({ timeout: 10000 });

    const injectCo2Btn = page.locator('[data-testid="inject-co2-btn"]');
    await expect(injectCo2Btn).toBeVisible({ timeout: 10000 });
    await injectCo2Btn.click();
    await expect(page.locator('[data-testid="co2-injection-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Offshore Basaltic Injection Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 75: Sovereign Rare-Earth Neodymium-Dysprosium Permanent Magnet Strategic Depository
    const neodymiumDepositoryTab = page.locator('[data-testid="sovereign-neodymium-depository-tab"]');
    await expect(neodymiumDepositoryTab).toBeVisible();
    await neodymiumDepositoryTab.click();

    await expect(page.locator('text=Sovereign Rare-Earth Neodymium-Dysprosium Permanent Magnet Physical Strategic Depository & Offtake Clearinghouse')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Physical Permanent Magnet Depository Vaults')).toBeVisible({ timeout: 10000 });

    const settleNeodymiumBtn = page.locator('[data-testid="settle-neodymium-btn"]');
    await expect(settleNeodymiumBtn).toBeVisible({ timeout: 10000 });
    await settleNeodymiumBtn.click();
    await expect(page.locator('[data-testid="neodymium-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Permanent Magnet Offtake Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const settleHe3ForwardBtn = page.locator('[data-testid="settle-he3-btn"]');
    await expect(settleHe3ForwardBtn).toBeVisible({ timeout: 10000 });
    await settleHe3ForwardBtn.click();
    await expect(page.locator('[data-testid="he3-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lunar Helium-3 Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXV interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXV successfully!")
