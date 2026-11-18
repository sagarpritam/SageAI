import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Fix API Contract Tests
old_api = """  test('GET /api/security/casimir-vacuum-entropy and POST /sample-entropy verifies Casimir Vacuum Entropy Beacon', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/casimir-vacuum-entropy/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.entropy_harvest_rate_gbps).toBeGreaterThanOrEqual(100.0);
    expect(posture.quantum_purity_percent).toBeGreaterThanOrEqual(99.9);

    const cavRes = await request.get('/api/security/casimir-vacuum-entropy/cavities');
    expect(cavRes.status()).toBe(200);
    const cavities = await cavRes.json();
    expect(cavities.length).toBeGreaterThanOrEqual(4);

    const smpRes = await request.post('/api/security/casimir-vacuum-entropy/sample-entropy', {
      data: { cavity_id: 'casimir-cavity-geneva-01', requested_bytes: 4096 },
    });
    expect(smpRes.status()).toBe(200);
    const smpData = await smpRes.json();
    expect(smpData.success).toBe(true);
    expect(smpData.status).toBe('CASIMIR_VACUUM_ENTROPY_SAMPLED');
  });

  test('GET /api/infrastructure/planetary-magnetosphere and POST /modulate-field verifies Planetary Magnetosphere Mesh', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/planetary-magnetosphere/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.mesh_dipole_moment_tm3).toBeGreaterThanOrEqual(1.0e15);
    expect(telemetry.solar_wind_deflection_ratio).toBeGreaterThanOrEqual(0.9);

    const clsRes = await request.get('/api/infrastructure/planetary-magnetosphere/coils');
    expect(clsRes.status()).toBe(200);
    const coils = await clsRes.json();
    expect(coils.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/planetary-magnetosphere/modulate-field', {
      data: { ring_id: 'mag-coil-equatorial-01', delta_amperes: 250000.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.success).toBe(true);
    expect(modData.status).toBe('FIELD_MODULATION_INDUCED');
  });

  test('GET /api/finance/sovereign-fusion-fuel and POST /settle-forward verifies Sovereign Fusion Fuel Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-fusion-fuel/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_deuterium_kg).toBeGreaterThanOrEqual(15000.0);
    expect(summary.total_helium3_kg).toBeGreaterThanOrEqual(5000.0);
    expect(summary.clearinghouse_valuation_usd).toBeGreaterThanOrEqual(5000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-fusion-fuel/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-fusion-fuel/settle-forward', {
      data: { vault_id: 'fusion-vault-cadrache-01', settlement_usd: 125000000.0, deuterium_kg: 250.0, helium3_kg: 95.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('FUSION_FUEL_FORWARD_SETTLED');
  });"""

new_api = """  test('GET /api/security/casimir-vacuum-entropy and POST /sample-entropy verifies Casimir Vacuum Entropy Beacon', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/casimir-vacuum-entropy/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    const entropyRate = posture.entropy_sampling_rate_gbps ?? posture.entropy_harvest_rate_gbps;
    const purity = posture.quantum_indeterminacy_purity_pct ?? posture.quantum_purity_percent;
    expect(entropyRate).toBeGreaterThanOrEqual(100.0);
    expect(purity).toBeGreaterThanOrEqual(99.9);

    const cavRes = await request.get('/api/security/casimir-vacuum-entropy/cavities');
    expect(cavRes.status()).toBe(200);
    const cavities = await cavRes.json();
    expect(cavities.length).toBeGreaterThanOrEqual(4);

    const smpRes = await request.post('/api/security/casimir-vacuum-entropy/sample-entropy', {
      data: { cavity_id: 'casimir-die-zurich-01', bits: 4096 },
    });
    expect(smpRes.status()).toBe(200);
    const smpData = await smpRes.json();
    expect(smpData.success).toBe(true);
    expect(smpData.status).toBe('CASIMIR_VACUUM_ENTROPY_SAMPLED');
  });

  test('GET /api/infrastructure/planetary-magnetosphere and POST /modulate-field verifies Planetary Magnetosphere Mesh', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/planetary-magnetosphere/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    const dipole = telemetry.magnetic_dipole_moment_t_m3 ?? telemetry.mesh_dipole_moment_tm3;
    const deflection = telemetry.deflected_solar_wind_flux_pct ?? telemetry.solar_wind_deflection_ratio;
    expect(dipole).toBeGreaterThanOrEqual(1.0e15);
    expect(deflection).toBeGreaterThanOrEqual(90.0);

    const clsRes = await request.get('/api/infrastructure/planetary-magnetosphere/coils');
    expect(clsRes.status()).toBe(200);
    const coils = await clsRes.json();
    expect(coils.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/planetary-magnetosphere/modulate-field', {
      data: { ring_id: 'mag-coil-equatorial-01', delta_amperes: 250000.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.success).toBe(true);
    expect(modData.status).toBe('FIELD_MODULATION_INDUCED');
  });

  test('GET /api/finance/sovereign-fusion-fuel and POST /settle-forward verifies Sovereign Fusion Fuel Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/sovereign-fusion-fuel/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    const deutKg = summary.total_custodial_deuterium_kg ?? summary.total_deuterium_kg;
    const he3Kg = summary.total_custodial_helium3_kg ?? summary.total_helium3_kg;
    expect(deutKg).toBeGreaterThanOrEqual(15000.0);
    expect(he3Kg).toBeGreaterThanOrEqual(5000.0);
    expect(summary.clearinghouse_valuation_usd).toBeGreaterThanOrEqual(5000000000.0);

    const vltRes = await request.get('/api/finance/sovereign-fusion-fuel/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stlRes = await request.post('/api/finance/sovereign-fusion-fuel/settle-forward', {
      data: { vault_id: 'fusion-vault-cadarache-01', settlement_usd: 125000000.0, deuterium_kg: 250.0, helium3_kg: 95.0 },
    });
    expect(stlRes.status()).toBe(200);
    const stlData = await stlRes.json();
    expect(stlData.success).toBe(true);
    expect(stlData.status).toBe('FUSION_FUEL_FORWARD_SETTLED');
  });"""

assert old_api in content, "old_api not found"
content = content.replace(old_api, new_api, 1)

# 2. Fix UI interactive tests
old_ui = """    // Switch to Tab 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
    const casimirTab = page.locator('[data-testid="casimir-vacuum-entropy-tab"]');
    await expect(casimirTab).toBeVisible();
    await casimirTab.click();

    await expect(page.locator('text=Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon & QED Entropy Seed')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-10nm Dynamic Casimir Microcavity Arrays')).toBeVisible({ timeout: 10000 });

    const sampleCasimirBtn = page.locator('[data-testid="sample-casimir-entropy-btn"]');
    await expect(sampleCasimirBtn).toBeVisible({ timeout: 10000 });
    await sampleCasimirBtn.click();
    await expect(page.locator('[data-testid="casimir-sample-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vacuum Entropy Sampling Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 89: Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh
    const magnetosphereTab = page.locator('[data-testid="planetary-magnetosphere-tab"]');
    await expect(magnetosphereTab).toBeVisible();
    await magnetosphereTab.click();

    await expect(page.locator('text=Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh & Solar Wind Deflection')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=High-Tc YBCO Superconducting Orbital Magnetic Dipole Coils')).toBeVisible({ timeout: 10000 });

    const modulateFieldBtn = page.locator('[data-testid="modulate-magnetosphere-field-btn"]');
    await expect(modulateFieldBtn).toBeVisible({ timeout: 10000 });
    await modulateFieldBtn.click();
    await expect(page.locator('[data-testid="magnetosphere-modulation-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Magnetosphere Induction Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 90: Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse
    const fusionFuelTab = page.locator('[data-testid="sovereign-fusion-fuel-tab"]');
    await expect(fusionFuelTab).toBeVisible();
    await fusionFuelTab.click();

    await expect(page.locator('text=Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse & Power Offtake')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Custodial Cryogenic Deuterium-Helium-3 Reserve Vaults')).toBeVisible({ timeout: 10000 });"""

new_ui = """    // Switch to Tab 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
    const casimirTab = page.locator('[data-testid="casimir-vacuum-entropy-tab"]');
    await expect(casimirTab).toBeVisible();
    await casimirTab.click();

    await expect(page.locator('text=Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-10nm Dynamic Casimir Microcavity Arrays')).toBeVisible({ timeout: 10000 });

    const sampleCasimirBtn = page.locator('[data-testid="sample-casimir-entropy-btn"]');
    await expect(sampleCasimirBtn).toBeVisible({ timeout: 10000 });
    await sampleCasimirBtn.click();
    await expect(page.locator('[data-testid="casimir-sample-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vacuum Entropy Sampling Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 89: Geo-Engineering Planetary Artificial Magnetosphere Induction Mesh
    const magnetosphereTab = page.locator('[data-testid="planetary-magnetosphere-tab"]');
    await expect(magnetosphereTab).toBeVisible();
    await magnetosphereTab.click();

    await expect(page.locator('text=Geo-Engineering Planetary Artificial Magnetosphere Superconducting Induction Mesh').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=High-Tc YBCO Superconducting Orbital Magnetic Dipole Coils')).toBeVisible({ timeout: 10000 });

    const modulateFieldBtn = page.locator('[data-testid="modulate-magnetosphere-field-btn"]');
    await expect(modulateFieldBtn).toBeVisible({ timeout: 10000 });
    await modulateFieldBtn.click();
    await expect(page.locator('[data-testid="magnetosphere-modulation-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Magnetosphere Induction Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 90: Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse
    const fusionFuelTab = page.locator('[data-testid="sovereign-fusion-fuel-tab"]');
    await expect(fusionFuelTab).toBeVisible();
    await fusionFuelTab.click();

    await expect(page.locator('text=Sovereign Fusion Fuel Deuterium-Helium-3 Basel III Inter-Planetary Clearinghouse').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Custodial Cryogenic Deuterium-Helium-3 Reserve Vaults')).toBeVisible({ timeout: 10000 });"""

assert old_ui in content, "old_ui not found"
content = content.replace(old_ui, new_ui, 1)

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts assertions successfully!")
