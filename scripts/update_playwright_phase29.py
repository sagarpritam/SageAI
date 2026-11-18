spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests to add
api_tests_to_add = """
  test('GET /api/security/antimatter-graser and POST /fire-pulse verifies Antimatter Graser Defense Mesh', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/antimatter-graser/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.pulse_peak_power_terawatts).toBeGreaterThanOrEqual(100.0);
    expect(posture.photon_energy_kev).toBe(511.0);

    const emtRes = await request.get('/api/security/antimatter-graser/emitters');
    expect(emtRes.status()).toBe(200);
    const emitters = await emtRes.json();
    expect(emitters.length).toBeGreaterThanOrEqual(4);

    const plsRes = await request.post('/api/security/antimatter-graser/fire-pulse', {
      data: { emitter_id: 'graser-emitter-maunakea-01', target_azimuth: 142.5, target_elevation: 68.2 },
    });
    expect(plsRes.status()).toBe(200);
    const plsData = await plsRes.json();
    expect(plsData.success).toBe(true);
    expect(plsData.status).toBe('COHERENT_GRASER_PULSE_FIRED');
  });

  test('GET /api/infrastructure/laser-thermal-propulsion and POST /beam-propulsion verifies Laser Thermal Propulsion Highway', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/laser-thermal-propulsion/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.aggregate_beamed_power_gigawatts).toBeGreaterThanOrEqual(5.0);
    expect(telemetry.launcher_specific_impulse_seconds).toBeGreaterThanOrEqual(1000.0);

    const arrRes = await request.get('/api/infrastructure/laser-thermal-propulsion/arrays');
    expect(arrRes.status()).toBe(200);
    const arrays = await arrRes.json();
    expect(arrays.length).toBeGreaterThanOrEqual(4);

    const bmRes = await request.post('/api/infrastructure/laser-thermal-propulsion/beam-propulsion', {
      data: { array_id: 'laser-array-atacama-01', payload_tons: 22.5 },
    });
    expect(bmRes.status()).toBe(200);
    const bmData = await bmRes.json();
    expect(bmData.success).toBe(true);
    expect(bmData.status).toBe('ORBITAL_INSERTION_SUCCESSFUL');
  });

  test('GET /api/finance/sovereign-asteroid-clearing and POST /settle-voucher verifies Sovereign Asteroid Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-asteroid-clearing/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_custodial_asteroid_mass_million_tons).toBeGreaterThanOrEqual(200.0);
    expect(summary.clearinghouse_valuation_usd).toBeGreaterThanOrEqual(5000000000.0);

    const astRes = await request.get('/api/finance/sovereign-asteroid-clearing/asteroids');
    expect(astRes.status()).toBe(200);
    const asteroids = await astRes.json();
    expect(asteroids.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-asteroid-clearing/settle-voucher', {
      data: { asteroid_id: 'nea-1986-da-01', settlement_usd: 85000000.0, platinum_tons: 35.0, nickel_tons: 42000.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('ASTEROID_OFFTAKE_VOUCHER_SETTLED');
  });
"""

api_anchor = """    const stlRes = await request.post('/api/finance/sovereign-lunar-ice/settle-hydration-forward', {
      data: { reserve_id: 'lunar-ice-res-shackleton-01', settlement_usd: 45000000.0, water_ice_tons: 750.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('LUNAR_HYDRATION_FORWARD_SETTLED');
  });"""

if api_anchor in content:
    content = content.replace(api_anchor, api_anchor + "\n" + api_tests_to_add)
    print("Added Phase XXIX API contract tests.")
else:
    raise Exception("api_anchor not found")

# 2. Interactive UI tests to add
ui_tests_to_add = """
    // Switch to Tab 85: Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh
    const graserTab = page.locator('[data-testid="antimatter-graser-tab"]');
    await expect(graserTab).toBeVisible();
    await graserTab.click();

    await expect(page.locator('text=Anti-Matter Annihilation Gamma-Ray Laser (Graser) Defense Mesh & Relativistic Interceptor')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=High-Altitude Antimatter Annihilation Graser Stations')).toBeVisible({ timeout: 10000 });

    const fireGraserBtn = page.locator('[data-testid="fire-graser-pulse-btn"]');
    await expect(fireGraserBtn).toBeVisible({ timeout: 10000 });
    await fireGraserBtn.click();
    await expect(page.locator('[data-testid="graser-pulse-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Graser Pulse Fire Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 86: Terrestrial-to-Orbital Laser Thermal Propulsion Highway
    const laserPropTab = page.locator('[data-testid="laser-thermal-propulsion-tab"]');
    await expect(laserPropTab).toBeVisible();
    await laserPropTab.click();

    await expect(page.locator('text=Terrestrial-to-Orbital Laser Thermal Propulsion Highway & Beamed Energy Launcher')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Coherent Fiber Phased Laser Ascent Arrays')).toBeVisible({ timeout: 10000 });

    const beamPropulsionBtn = page.locator('[data-testid="beam-laser-propulsion-btn"]');
    await expect(beamPropulsionBtn).toBeVisible({ timeout: 10000 });
    await beamPropulsionBtn.click();
    await expect(page.locator('[data-testid="laser-propulsion-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Laser Propulsion Beaming Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 87: Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse
    const asteroidTab = page.locator('[data-testid="sovereign-asteroid-clearing-tab"]');
    await expect(asteroidTab).toBeVisible();
    await asteroidTab.click();

    await expect(page.locator('text=Sovereign Asteroid Belt Platinum-Nickel Offtake Clearinghouse & Assay Custody')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Custodial Metallic M-Type Near-Earth Asteroid Offtake Concessions')).toBeVisible({ timeout: 10000 });

    const settleAsteroidBtn = page.locator('[data-testid="settle-asteroid-voucher-btn"]');
    await expect(settleAsteroidBtn).toBeVisible({ timeout: 10000 });
    await settleAsteroidBtn.click();
    await expect(page.locator('[data-testid="asteroid-voucher-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Asteroid Offtake Voucher Receipt:').first()).toBeVisible({ timeout: 10000 });
"""

ui_anchor = """    const settleHydrationBtn = page.locator('[data-testid="settle-lunar-hydration-btn"]');
    await expect(settleHydrationBtn).toBeVisible({ timeout: 10000 });
    await settleHydrationBtn.click();
    await expect(page.locator('[data-testid="lunar-ice-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lunar Hydration Forward Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor in content:
    content = content.replace(ui_anchor, ui_anchor + "\n" + ui_tests_to_add)
    print("Added Phase XXIX interactive UI tests.")
else:
    raise Exception("ui_anchor not found")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXIX successfully!")
