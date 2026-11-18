import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const stlRes = await request.post('/api/finance/sovereign-fusion-fuel/settle-forward', {
      data: { vault_id: 'fusion-vault-cadarache-01', settlement_usd: 125000000.0, deuterium_kg: 250.0, helium3_kg: 95.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('FUSION_FUEL_FORWARD_SETTLED');
  });"""

NEW_API_TESTS = """    const stlRes = await request.post('/api/finance/sovereign-fusion-fuel/settle-forward', {
      data: { vault_id: 'fusion-vault-cadarache-01', settlement_usd: 125000000.0, deuterium_kg: 250.0, helium3_kg: 95.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('FUSION_FUEL_FORWARD_SETTLED');
  });

  test('GET /api/security/muon-tomography and POST /scan-mantle verifies Muon Tomography Network', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/muon-tomography/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.muon_beam_energy_gev).toBeGreaterThanOrEqual(1000.0);
    expect(posture.spatial_resolution_femtometers).toBeLessThanOrEqual(1.0);

    const detRes = await request.get('/api/security/muon-tomography/detectors');
    expect(detRes.status()).toBe(200);
    const detectors = await detRes.json();
    expect(detectors.length).toBeGreaterThanOrEqual(4);

    const scnRes = await request.post('/api/security/muon-tomography/scan-mantle', {
      data: { detector_id: 'detector-cerro-tololo-01', depth_km: 38.5 },
    });
    expect(scnRes.status()).toBe(200);
    const scnData = await scnRes.json();
    expect(scnData.success).toBe(true);
    expect(scnData.status).toBe('MUON_MANTLE_SCANNED');
  });

  test('GET /api/infrastructure/oneill-cylinder and POST /cycle-atmosphere verifies ONeill Cylinder Biome', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/oneill-cylinder/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.centrifugal_gravity_g).toBeGreaterThanOrEqual(0.9);
    expect(telemetry.cylinder_length_km).toBeGreaterThanOrEqual(30.0);

    const habRes = await request.get('/api/infrastructure/oneill-cylinder/habitats');
    expect(habRes.status()).toBe(200);
    const habitats = await habRes.json();
    expect(habitats.length).toBeGreaterThanOrEqual(4);

    const cycRes = await request.post('/api/infrastructure/oneill-cylinder/cycle-atmosphere', {
      data: { habitat_id: 'oneill-habitat-alpha-01', target_humidity_pct: 50.0 },
    });
    expect(cycRes.status()).toBe(200);
    const cycData = await cycRes.json();
    expect(cycData.success).toBe(true);
    expect(cycData.status).toBe('BIOME_ATMOSPHERE_CYCLED');
  });

  test('GET /api/finance/interplanetary-bond and POST /issue-cds verifies Interplanetary Bond Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/interplanetary-bond/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_issued_bonds_usd).toBeGreaterThanOrEqual(20000000000.0);
    expect(summary.lunar_isotope_collateral_ratio_pct).toBeGreaterThanOrEqual(100.0);

    const trnRes = await request.get('/api/finance/interplanetary-bond/tranches');
    expect(trnRes.status()).toBe(200);
    const tranches = await trnRes.json();
    expect(tranches.length).toBeGreaterThanOrEqual(4);

    const cdsRes = await request.post('/api/finance/interplanetary-bond/issue-cds', {
      data: { tranche_id: 'bond-tranche-luna-01', notional_usd: 250000000.0, spread_bps: 18.5 },
    });
    expect(cdsRes.status()).toBe(200);
    const cdsData = await cdsRes.json();
    expect(cdsData.success).toBe(true);
    expect(cdsData.status).toBe('INTERPLANETARY_CDS_SEALED');
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXI API contract tests.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const settleFusionFuelBtn = page.locator('[data-testid="settle-fusion-fuel-btn"]');
    await expect(settleFusionFuelBtn).toBeVisible({ timeout: 10000 });
    await settleFusionFuelBtn.click();
    await expect(page.locator('[data-testid="fusion-fuel-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fusion Fuel Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const settleFusionFuelBtn = page.locator('[data-testid="settle-fusion-fuel-btn"]');
    await expect(settleFusionFuelBtn).toBeVisible({ timeout: 10000 });
    await settleFusionFuelBtn.click();
    await expect(page.locator('[data-testid="fusion-fuel-settle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fusion Fuel Settlement Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 91: Relativistic Muon Collider Cryptographic Tomography Network
    const muonTab = page.locator('[data-testid="muon-tomography-tab"]');
    await expect(muonTab).toBeVisible();
    await muonTab.click();

    await expect(page.locator('text=Relativistic Muon Collider Cryptographic Tomography Network').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Relativistic Muon Deep Cavity Detector Arrays')).toBeVisible({ timeout: 10000 });

    const scanMantleBtn = page.locator('[data-testid="scan-mantle-btn"]');
    await expect(scanMantleBtn).toBeVisible({ timeout: 10000 });
    await scanMantleBtn.click();
    await expect(page.locator('[data-testid="muon-scan-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Muon Tomography Mantle Scan Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 92: Stellar-Orbital O'Neill Cylinder Atmospheric Closed-Cycle Biome
    const oneillTab = page.locator('[data-testid="oneill-cylinder-tab"]');
    await expect(oneillTab).toBeVisible();
    await oneillTab.click();

    await expect(page.locator('text=Stellar-Orbital O\'Neill Cylinder Atmospheric Closed-Cycle Biome').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Centrifugal Closed-Loop Habitat Biome Cylinders')).toBeVisible({ timeout: 10000 });

    const cycleAtmoBtn = page.locator('[data-testid="cycle-atmosphere-btn"]');
    await expect(cycleAtmoBtn).toBeVisible({ timeout: 10000 });
    await cycleAtmoBtn.click();
    await expect(page.locator('[data-testid="oneill-cycle-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=O\'Neill Biome Cycle Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 93: Sovereign Inter-Planetary Bond Issuance & Credit Default Swap Clearinghouse
    const bondTab = page.locator('[data-testid="interplanetary-bond-tab"]');
    await expect(bondTab).toBeVisible();
    await bondTab.click();

    await expect(page.locator('text=Sovereign Inter-Planetary Bond Issuance & Credit Default Swap Clearinghouse').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Basel IV Assayed Sovereign Off-World Debt Tranches')).toBeVisible({ timeout: 10000 });

    const issueBondCDSBtn = page.locator('[data-testid="issue-bond-cds-btn"]');
    await expect(issueBondCDSBtn).toBeVisible({ timeout: 10000 });
    await issueBondCDSBtn.click();
    await expect(page.locator('[data-testid="bond-cds-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Inter-Planetary CDS Issuance Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXI UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXI successfully!")
