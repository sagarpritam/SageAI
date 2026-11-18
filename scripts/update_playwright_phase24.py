spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/gravitational-gradient-radar and POST /sweep-airspace verifies Gravitational Gradient Radar', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/gravitational-gradient-radar/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.interferometer_arm_length_km).toBeGreaterThanOrEqual(80000.0);
    expect(posture.active_interferometer_constellations).toBeGreaterThanOrEqual(3);

    const apRes = await request.get('/api/security/gravitational-gradient-radar/apertures');
    expect(apRes.status()).toBe(200);
    const apertures = await apRes.json();
    expect(apertures.length).toBeGreaterThanOrEqual(4);

    const swpRes = await request.post('/api/security/gravitational-gradient-radar/sweep-airspace', {
      data: { aperture_id: 'grav-sat-lagrange-l1', sector: 'Cislunar High-Mass Transit Vector' },
    });
    expect(swpRes.status()).toBe(200);
    const swpData = await swpRes.json();
    expect(swpData.success).toBe(true);
    expect(swpData.status).toBe('GRAVITATIONAL_ANOMALY_RESOLVED');
  });

  test('GET /api/infrastructure/micro-hydro-pumped-storage and POST /dispatch-power verifies Micro Hydro Pumped Storage', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/micro-hydro-pumped-storage/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.total_installed_capacity_mw).toBeGreaterThanOrEqual(1000.0);
    expect(telemetry.hydraulic_head_meters).toBeGreaterThanOrEqual(1000.0);

    const facRes = await request.get('/api/infrastructure/micro-hydro-pumped-storage/facilities');
    expect(facRes.status()).toBe(200);
    const facilities = await facRes.json();
    expect(facilities.length).toBeGreaterThanOrEqual(4);

    const dspRes = await request.post('/api/infrastructure/micro-hydro-pumped-storage/dispatch-power', {
      data: { facility_id: 'phes-cavern-norway-01', dispatch_mw: 300.0 },
    });
    expect(dspRes.status()).toBe(200);
    const dspData = await dspRes.json();
    expect(dspData.success).toBe(true);
    expect(dspData.status).toBe('PHES_TRANSIENT_POWER_DISPATCHED');
  });

  test('GET /api/finance/sovereign-helium3-depository and POST /settle-forward verifies Sovereign Helium-3 Depository', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-helium3-depository/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_allocated_he3_kg).toBeGreaterThanOrEqual(2000.0);
    expect(summary.depository_valuation_usd).toBeGreaterThanOrEqual(10000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-helium3-depository/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-helium3-depository/settle-forward', {
      data: { vault_id: 'he3-vault-shackleton-01', settlement_usd: 100000000.0, he3_kg_allocated: 10.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('HELIUM3_FUSION_FORWARD_SETTLED');
  });
"""

api_anchor = """    const swpRes = await request.post('/api/finance/sovereign-lithium-reserve/execute-swap', {
      data: { facility_id: 'lithium-depot-nevada-01', swap_amount_usd: 150000000.0 },
    });
    expect(swpRes.status()).toBe(200);
    const swpData = await swpRes.json();
    expect(swpData.success).toBe(true);
    expect(swpData.status).toBe('LITHIUM_RESERVE_SWAP_EXECUTED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXIV API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 70: Deep-Space Laser Interferometric Gravitational Gradient Active Radar & Inertial Navigation Aperture
    const gravRadarTab = page.locator('[data-testid="gravitational-gradient-radar-tab"]');
    await expect(gravRadarTab).toBeVisible();
    await gravRadarTab.click();

    await expect(page.locator('text=Deep-Space Laser Interferometric Gravitational Gradient Active Radar & Inertial Navigation Aperture')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Deep-Space Laser Interferometric Apertures')).toBeVisible({ timeout: 10000 });

    const sweepGravAirspaceBtn = page.locator('[data-testid="sweep-grav-btn"]');
    await expect(sweepGravAirspaceBtn).toBeVisible({ timeout: 10000 });
    await sweepGravAirspaceBtn.click();
    await expect(page.locator('[data-testid="grav-sweep-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Gravitational Gradient Sweep Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 71: Distributed Closed-Loop Micro-Pumped Hydro Energy Storage (PHES) HyperGrid
    const phesHydroTab = page.locator('[data-testid="micro-hydro-pumped-storage-tab"]');
    await expect(phesHydroTab).toBeVisible();
    await phesHydroTab.click();

    await expect(page.locator('text=Distributed Closed-Loop Micro-Pumped Hydro Energy Storage (PHES) HyperGrid')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Subterranean Closed-Loop PHES Pressure Caverns')).toBeVisible({ timeout: 10000 });

    const dispatchPhesPowerBtn = page.locator('[data-testid="dispatch-phes-btn"]');
    await expect(dispatchPhesPowerBtn).toBeVisible({ timeout: 10000 });
    await dispatchPhesPowerBtn.click();
    await expect(page.locator('[data-testid="phes-dispatch-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Subterranean PHES Power Dispatch Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 72: Sovereign Lunar Helium-3 Extraterrestrial Energy Commodity Depository & Futures Clearinghouse
    const he3DepositoryTab = page.locator('[data-testid="sovereign-helium3-depository-tab"]');
    await expect(he3DepositoryTab).toBeVisible();
    await he3DepositoryTab.click();

    await expect(page.locator('text=Sovereign Lunar Helium-3 Extraterrestrial Energy Commodity Depository & Futures Clearinghouse')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Physical Lunar Helium-3 Depository Vaults')).toBeVisible({ timeout: 10000 });

    const settleHe3ForwardBtn = page.locator('[data-testid="settle-he3-btn"]');
    await expect(settleHe3ForwardBtn).toBeVisible({ timeout: 10000 });
    await settleHe3ForwardBtn.click();
    await expect(page.locator('[data-testid="he3-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lunar Helium-3 Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const executeLithiumSwapBtn = page.locator('[data-testid="execute-lithium-swap-btn"]');
    await expect(executeLithiumSwapBtn).toBeVisible({ timeout: 10000 });
    await executeLithiumSwapBtn.click();
    await expect(page.locator('[data-testid="lithium-swap-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lithium Reserve Capacity Swap Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXIV interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts successfully!")
