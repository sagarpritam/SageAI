spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/neutrino-flux-tomography and POST /sweep-tomography verifies Neutrino Flux Tomography', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/neutrino-flux-tomography/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.total_target_mass_kilotons).toBeGreaterThanOrEqual(100.0);
    expect(posture.active_deep_cavern_observatories).toBeGreaterThanOrEqual(4);

    const obsRes = await request.get('/api/security/neutrino-flux-tomography/observatories');
    expect(obsRes.status()).toBe(200);
    const observatories = await obsRes.json();
    expect(observatories.length).toBeGreaterThanOrEqual(4);

    const swpRes = await request.post('/api/security/neutrino-flux-tomography/sweep-tomography', {
      data: { obs_id: 'neutrino-obs-gran-sasso-01', target_layer: "Core-Mantle Boundary D'' Layer" },
    });
    expect(swpRes.status()).toBe(200);
    const swpData = await swpRes.json();
    expect(swpData.success).toBe(true);
    expect(swpData.status).toBe('MANTLE_DENSITY_INVERSION_COMPLETED');
  });

  test('GET /api/infrastructure/orbital-space-elevator and POST /hoist-payload verifies Orbital Space Elevator Tether', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/orbital-space-elevator/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.tether_length_km).toBeGreaterThanOrEqual(35000.0);
    expect(telemetry.tensile_strength_gigapascals).toBeGreaterThanOrEqual(100.0);

    const clmRes = await request.get('/api/infrastructure/orbital-space-elevator/climbers');
    expect(clmRes.status()).toBe(200);
    const climbers = await clmRes.json();
    expect(climbers.length).toBeGreaterThanOrEqual(4);

    const hstRes = await request.post('/api/infrastructure/orbital-space-elevator/hoist-payload', {
      data: { climber_id: 'climber-maglev-hyperion-01', payload_tons: 85.0 },
    });
    expect(hstRes.status()).toBe(200);
    const hstData = await hstRes.json();
    expect(hstData.success).toBe(true);
    expect(hstData.status).toBe('ORBITAL_PAYLOAD_HOISTED');
  });

  test('GET /api/finance/sovereign-cobalt-nickel-depository and POST /settle-hedging verifies Sovereign Cobalt-Nickel Depository', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-cobalt-nickel-depository/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_stock_cobalt_nickel_tons).toBeGreaterThanOrEqual(30000.0);
    expect(summary.depository_valuation_usd).toBeGreaterThanOrEqual(2000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-cobalt-nickel-depository/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-cobalt-nickel-depository/settle-hedging', {
      data: { vault_id: 'nodule-vault-manzanillo-01', settlement_usd: 65000000.0, cobalt_tons: 75.0, nickel_tons: 325.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('BATTERY_MINERALS_HEDGING_SETTLED');
  });
"""

api_anchor = """    const stlRes = await request.post('/api/finance/sovereign-neodymium-depository/settle-offtake', {
      data: { vault_id: 'ndfeb-depot-rotterdam-01', settlement_usd: 85000000.0, ndfeb_metric_tons: 212.5 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('PERMANENT_MAGNET_OFFTAKE_SETTLED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXVI API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 76: Neutrino Flux Deep-Earth Tomography & Subterranean Sensor Mesh
    const neutrinoTab = page.locator('[data-testid="neutrino-flux-tomography-tab"]');
    await expect(neutrinoTab).toBeVisible();
    await neutrinoTab.click();

    await expect(page.locator('text=Neutrino Flux Deep-Earth Tomography & Subterranean Geoneutrino Sensor Mesh')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Deep Subterranean Kiloton Neutrino Observatories')).toBeVisible({ timeout: 10000 });

    const sweepNeutrinoBtn = page.locator('[data-testid="sweep-neutrino-tomography-btn"]');
    await expect(sweepNeutrinoBtn).toBeVisible({ timeout: 10000 });
    await sweepNeutrinoBtn.click();
    await expect(page.locator('[data-testid="neutrino-tomography-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mantle Density Inversion Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 77: Equatorial Carbon Nanotube Orbital Elevator Tether
    const elevatorTab = page.locator('[data-testid="space-elevator-tether-tab"]');
    await expect(elevatorTab).toBeVisible();
    await elevatorTab.click();

    await expect(page.locator('text=Equatorial Carbon Nanotube Orbital Elevator Tether & High-Tensile Space Logistics HyperLoop')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Active MagLev Space Elevator Climbers')).toBeVisible({ timeout: 10000 });

    const hoistElevatorBtn = page.locator('[data-testid="hoist-elevator-climber-btn"]');
    await expect(hoistElevatorBtn).toBeVisible({ timeout: 10000 });
    await hoistElevatorBtn.click();
    await expect(page.locator('[data-testid="elevator-hoist-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Orbital Space Elevator Hoist Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 78: Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository
    const cobaltNickelTab = page.locator('[data-testid="sovereign-cobalt-nickel-depository-tab"]');
    await expect(cobaltNickelTab).toBeVisible();
    await cobaltNickelTab.click();

    await expect(page.locator('text=Deep-Sea Polymetallic Nodule Strategic Cobalt-Nickel Depository & Forward Smelting Clearinghouse')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Deep-Sea Polymetallic Nodule Custody Vaults')).toBeVisible({ timeout: 10000 });

    const settleCobaltNickelBtn = page.locator('[data-testid="settle-cobalt-nickel-btn"]');
    await expect(settleCobaltNickelBtn).toBeVisible({ timeout: 10000 });
    await settleCobaltNickelBtn.click();
    await expect(page.locator('[data-testid="cobalt-nickel-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Polymetallic Nodule Hedging Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const settleNeodymiumBtn = page.locator('[data-testid="settle-neodymium-btn"]');
    await expect(settleNeodymiumBtn).toBeVisible({ timeout: 10000 });
    await settleNeodymiumBtn.click();
    await expect(page.locator('[data-testid="neodymium-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Permanent Magnet Offtake Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXVI interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXVI successfully!")
