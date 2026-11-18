import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const stbRes = await request.post('/api/security/wormhole-transit/stabilize-throat', {
      data: { gate_id: 'gate-sol-centauri-nexus-01', exotic_mass_kg: 1.5e15 },
    });
    expect(stbRes.status()).toBe(200);
    const stbData = await stbRes.json();
    expect(stbData.success).toBe(true);
    expect(stbData.status).toBe('WORMHOLE_THROAT_STABILIZED');
  });"""

NEW_API_TESTS = """    const stbRes = await request.post('/api/security/wormhole-transit/stabilize-throat', {
      data: { gate_id: 'gate-sol-centauri-nexus-01', exotic_mass_kg: 1.5e15 },
    });
    expect(stbRes.status()).toBe(200);
    const stbData = await stbRes.json();
    expect(stbData.success).toBe(true);
    expect(stbData.status).toBe('WORMHOLE_THROAT_STABILIZED');
  });

  test('GET /api/infrastructure/matrioshka-brain and POST /dispatch-compute verifies Matrioshka Brain', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/matrioshka-brain/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.total_computational_capacity_flops).toBeGreaterThanOrEqual(1.0e42);
    expect(telemetry.landauer_energy_efficiency_pct).toBeGreaterThanOrEqual(99.9);

    const shlRes = await request.get('/api/infrastructure/matrioshka-brain/shells');
    expect(shlRes.status()).toBe(200);
    const shells = await shlRes.json();
    expect(shells.length).toBeGreaterThanOrEqual(4);

    const dspRes = await request.post('/api/infrastructure/matrioshka-brain/dispatch-compute', {
      data: { shell_id: 'shell-tier-1-inner', flops_allocated_yotta: 250.0 },
    });
    expect(dspRes.status()).toBe(200);
    const dspData = await dspRes.json();
    expect(dspData.success).toBe(true);
    expect(dspData.status).toBe('MATRIOSHKA_COMPUTATION_DISPATCHED');
  });

  test('GET /api/security/galactic-qkd and POST /distribute-keys verifies Galactic QKD Repeater Network', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/galactic-qkd/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.bell_state_fidelity_pct).toBeGreaterThanOrEqual(99.99);
    expect(posture.arm_coverage_range_lightyears).toBeGreaterThanOrEqual(5000.0);

    const cstRes = await request.get('/api/security/galactic-qkd/constellations');
    expect(cstRes.status()).toBe(200);
    const constellations = await cstRes.json();
    expect(constellations.length).toBeGreaterThanOrEqual(4);

    const dstRes = await request.post('/api/security/galactic-qkd/distribute-keys', {
      data: { constellation_id: 'const-sol-centauri-arc', keys_batch_size: 1000000 },
    });
    expect(dstRes.status()).toBe(200);
    const dstData = await dstRes.json();
    expect(dstData.success).toBe(true);
    expect(dstData.status).toBe('GALACTIC_KEYS_DISTRIBUTED');
  });

  test('GET /api/finance/interstellar-entropy-dao and POST /retire-offset verifies Interstellar Entropy DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/interstellar-entropy-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.underwritten_offset_collateral_usd).toBeGreaterThanOrEqual(300000000000.0);
    expect(summary.neutralized_thermal_waste_petawatts).toBeGreaterThanOrEqual(10000.0);

    const vltRes = await request.get('/api/finance/interstellar-entropy-dao/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const retRes = await request.post('/api/finance/interstellar-entropy-dao/retire-offset', {
      data: { vault_id: 'vault-orion-cloud-01', entropy_petajoules: 12000.0 },
    });
    expect(retRes.status()).toBe(200);
    const retData = await retRes.json();
    expect(retData.success).toBe(true);
    expect(retData.status).toBe('ENTROPY_OFFSET_RETIRED_SEALED');
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXVI API contract tests.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const stabilizeWormholeBtn = page.locator('[data-testid="stabilize-wormhole-throat-btn"]');
    await expect(stabilizeWormholeBtn).toBeVisible({ timeout: 10000 });
    await stabilizeWormholeBtn.click();
    await expect(page.locator('[data-testid="wormhole-stabilize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wormhole Throat Stabilization Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const stabilizeWormholeBtn = page.locator('[data-testid="stabilize-wormhole-throat-btn"]');
    await expect(stabilizeWormholeBtn).toBeVisible({ timeout: 10000 });
    await stabilizeWormholeBtn.click();
    await expect(page.locator('[data-testid="wormhole-stabilize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wormhole Throat Stabilization Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 104: Matrioshka Brain Nested Circumsolar Computational Dyson Swarm
    const matrioshkaTab = page.locator('[data-testid="matrioshka-brain-tab"]');
    await expect(matrioshkaTab).toBeVisible();
    await matrioshkaTab.click();

    await expect(page.locator('text=Matrioshka Brain Nested Circumsolar Computational Dyson Swarm').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nested Thermodynamic Dyson Compute Shells')).toBeVisible({ timeout: 10000 });

    const dispatchMatrioshkaBtn = page.locator('[data-testid="dispatch-matrioshka-compute-btn"]');
    await expect(dispatchMatrioshkaBtn).toBeVisible({ timeout: 10000 });
    await dispatchMatrioshkaBtn.click();
    await expect(page.locator('[data-testid="matrioshka-dispatch-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Matrioshka Compute Dispatch Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 105: Milky Way Galactic Arm Photonic QKD Soliton Repeater Network
    const galacticQKDTab = page.locator('[data-testid="galactic-qkd-tab"]');
    await expect(galacticQKDTab).toBeVisible();
    await galacticQKDTab.click();

    await expect(page.locator('text=Milky Way Galactic Arm Photonic QKD Soliton Repeater Network').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Galactic Arm Entanglement-Swapping Soliton Constellations')).toBeVisible({ timeout: 10000 });

    const distributeKeysBtn = page.locator('[data-testid="distribute-galactic-keys-btn"]');
    await expect(distributeKeysBtn).toBeVisible({ timeout: 10000 });
    await distributeKeysBtn.click();
    await expect(page.locator('[data-testid="galactic-qkd-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Galactic QKD Distribution Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 106: Kardashev Type-II Interstellar Carbon & Entropy Offset DAO
    const entropyDAOTab = page.locator('[data-testid="interstellar-entropy-tab"]');
    await expect(entropyDAOTab).toBeVisible();
    await entropyDAOTab.click();

    await expect(page.locator('text=Kardashev Type-II Interstellar Carbon & Entropy Offset DAO (S-DAO)').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Deep-Space Molecular Cloud Thermodynamic Sink Vaults')).toBeVisible({ timeout: 10000 });

    const retireEntropyBtn = page.locator('[data-testid="retire-entropy-offset-btn"]');
    await expect(retireEntropyBtn).toBeVisible({ timeout: 10000 });
    await retireEntropyBtn.click();
    await expect(page.locator('[data-testid="entropy-retire-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Entropy Offset Retirement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXVI UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXVI successfully!")
