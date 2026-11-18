import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const harmRes = await request.post('/api/governance/centennial-panopticon/harmonize-singularity', {
      data: { cluster_id: 'cluster-ceo-01', entropy_threshold: 0.0001 },
    });
    expect(harmRes.status()).toBe(200);
    const harmData = await harmRes.json();
    expect(harmData.success).toBe(true);
    expect(harmData.status).toBe('CENTENNIAL_SINGULARITY_HARMONIZED');
    expect(harmData.directives_converged).toBe(100);
  });"""

NEW_API_TESTS = """    const harmRes = await request.post('/api/governance/centennial-panopticon/harmonize-singularity', {
      data: { cluster_id: 'cluster-ceo-01', entropy_threshold: 0.0001 },
    });
    expect(harmRes.status()).toBe(200);
    const harmData = await harmRes.json();
    expect(harmData.success).toBe(true);
    expect(harmData.status).toBe('CENTENNIAL_SINGULARITY_HARMONIZED');
    expect(harmData.directives_converged).toBe(100);
  });

  test('GET /api/infrastructure/shkadov-thruster and POST /modulate-thrust verifies Shkadov Stellar Thruster', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/shkadov-thruster/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.net_directional_thrust_newtons).toBeGreaterThanOrEqual(1.0e9);
    expect(telemetry.heliocentric_orbital_radius_au).toBe(0.45);

    const mirRes = await request.get('/api/infrastructure/shkadov-thruster/mirrors');
    expect(mirRes.status()).toBe(200);
    const mirrors = await mirRes.json();
    expect(mirrors.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/shkadov-thruster/modulate-thrust', {
      data: { mirror_id: 'mirror-helios-north-01', duration_hours: 72.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.success).toBe(true);
    expect(modData.status).toBe('STELLAR_THRUST_VECTOR_MODULATED');
  });

  test('GET /api/finance/intergalactic-reserve and POST /clear-settlement verifies Intergalactic Reserve Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/intergalactic-reserve/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_underwritten_liquidity_usd).toBeGreaterThanOrEqual(200000000000.0);
    expect(summary.multi_stellar_collateral_ratio_pct).toBeGreaterThanOrEqual(150.0);

    const plsRes = await request.get('/api/finance/intergalactic-reserve/pools');
    expect(plsRes.status()).toBe(200);
    const pools = await plsRes.json();
    expect(pools.length).toBeGreaterThanOrEqual(4);

    const clrRes = await request.post('/api/finance/intergalactic-reserve/clear-settlement', {
      data: { pool_id: 'pool-sol-alpha-centauri-01', settlement_usd: 5000000000.0 },
    });
    expect(clrRes.status()).toBe(200);
    const clrData = await clrRes.json();
    expect(clrData.success).toBe(true);
    expect(clrData.status).toBe('INTERGALACTIC_SETTLEMENT_CLEARED');
  });

  test('GET /api/security/wormhole-transit and POST /stabilize-throat verifies Wormhole Transit Perimeter', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/wormhole-transit/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.throat_diameter_meters).toBeGreaterThanOrEqual(400.0);
    expect(posture.cauchy_horizon_stability_pct).toBeGreaterThanOrEqual(99.9);

    const gatRes = await request.get('/api/security/wormhole-transit/gates');
    expect(gatRes.status()).toBe(200);
    const gates = await gatRes.json();
    expect(gates.length).toBeGreaterThanOrEqual(4);

    const stbRes = await request.post('/api/security/wormhole-transit/stabilize-throat', {
      data: { gate_id: 'gate-sol-centauri-nexus-01', exotic_mass_kg: 1.5e15 },
    });
    expect(stbRes.status()).toBe(200);
    const stbData = await stbRes.json();
    expect(stbData.success).toBe(true);
    expect(stbData.status).toBe('WORMHOLE_THROAT_STABILIZED');
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXV API contract tests.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const harmonizeSingularityBtn = page.locator('[data-testid="harmonize-singularity-btn"]');
    await expect(harmonizeSingularityBtn).toBeVisible({ timeout: 10000 });
    await harmonizeSingularityBtn.click();
    await expect(page.locator('[data-testid="centennial-harmonize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Centennial Singularity Harmonization Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const harmonizeSingularityBtn = page.locator('[data-testid="harmonize-singularity-btn"]');
    await expect(harmonizeSingularityBtn).toBeVisible({ timeout: 10000 });
    await harmonizeSingularityBtn.click();
    await expect(page.locator('[data-testid="centennial-harmonize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Centennial Singularity Harmonization Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 101: Stellar Megastructure Shkadov Kinematic Solar Thruster Propulsion Mesh
    const shkadovTab = page.locator('[data-testid="shkadov-thruster-tab"]');
    await expect(shkadovTab).toBeVisible();
    await shkadovTab.click();

    await expect(page.locator('text=Stellar Megastructure Shkadov Kinematic Solar Thruster Propulsion Mesh').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Heliocentric Statite Parabolic Mirror Arrays')).toBeVisible({ timeout: 10000 });

    const modulateShkadovBtn = page.locator('[data-testid="modulate-shkadov-thrust-btn"]');
    await expect(modulateShkadovBtn).toBeVisible({ timeout: 10000 });
    await modulateShkadovBtn.click();
    await expect(page.locator('[data-testid="shkadov-modulation-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Shkadov Thrust Modulation Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 102: Sovereign Intergalactic Reserve Basel VI Multi-Planetary Clearinghouse
    const intergalacticTab = page.locator('[data-testid="intergalactic-reserve-tab"]');
    await expect(intergalacticTab).toBeVisible();
    await intergalacticTab.click();

    await expect(page.locator('text=Sovereign Intergalactic Reserve Basel VI Multi-Planetary Clearinghouse').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Basel VI Relativistic Interstellar Liquidity Pools')).toBeVisible({ timeout: 10000 });

    const clearIntergalacticBtn = page.locator('[data-testid="clear-intergalactic-settlement-btn"]');
    await expect(clearIntergalacticBtn).toBeVisible({ timeout: 10000 });
    await clearIntergalacticBtn.click();
    await expect(page.locator('[data-testid="intergalactic-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Intergalactic Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 103: Traversable Einstein-Rosen Bridge Metric Corridor Gate & Sub-Space Perimeter
    const wormholeTab = page.locator('[data-testid="wormhole-transit-tab"]');
    await expect(wormholeTab).toBeVisible();
    await wormholeTab.click();

    await expect(page.locator('text=Traversable Einstein-Rosen Bridge Metric Corridor Gate & Sub-Space Perimeter').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Stabilized Traversable Einstein-Rosen Gate Array')).toBeVisible({ timeout: 10000 });

    const stabilizeWormholeBtn = page.locator('[data-testid="stabilize-wormhole-throat-btn"]');
    await expect(stabilizeWormholeBtn).toBeVisible({ timeout: 10000 });
    await stabilizeWormholeBtn.click();
    await expect(page.locator('[data-testid="wormhole-stabilize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wormhole Throat Stabilization Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXV UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXV successfully!")
