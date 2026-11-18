import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Status checks
old_api_target = """    const smpRes = await request.post('/api/security/casimir-vacuum-entropy/sample-entropy', {
      data: { cavity_id: 'casimir-die-zurich-01', bits: 4096 },
    });
    expect(smpRes.status()).toBe(200);
    const smpData = await smpRes.json();
    expect(smpData.success).toBe(true);
    expect(smpData.status).toBe('CASIMIR_VACUUM_ENTROPY_SAMPLED');"""

new_api_target = """    const smpRes = await request.post('/api/security/casimir-vacuum-entropy/sample-entropy', {
      data: { cavity_id: 'casimir-die-zurich-01', bits: 4096 },
    });
    expect(smpRes.status()).toBe(200);
    const smpData = await smpRes.json();
    expect(smpData.success).toBe(true);
    expect(smpData.status).toBe('VACUUM_ENTROPY_HARVESTED');"""

old_mag_target = """    const modRes = await request.post('/api/infrastructure/planetary-magnetosphere/modulate-field', {
      data: { ring_id: 'mag-coil-equatorial-01', delta_amperes: 250000.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.success).toBe(true);
    expect(modData.status).toBe('FIELD_MODULATION_INDUCED');"""

new_mag_target = """    const modRes = await request.post('/api/infrastructure/planetary-magnetosphere/modulate-field', {
      data: { ring_id: 'mag-coil-equatorial-01', delta_amperes: 250000.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.success).toBe(true);
    expect(modData.status).toBe('MAGNETOSPHERE_FIELD_STABILIZED');"""

# 2. UI text assertions
old_ui_target = """    // Switch to Tab 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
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

new_ui_target = """    // Switch to Tab 88: Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon
    const casimirTab = page.locator('[data-testid="casimir-vacuum-entropy-tab"]');
    await expect(casimirTab).toBeVisible();
    await casimirTab.click();

    await expect(page.locator('text=Casimir Cavity Vacuum Energy Cryptographic Randomness Beacon').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cryogenic Casimir Quantum Metrology Micro-Dies')).toBeVisible({ timeout: 10000 });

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
    await expect(page.locator('text=Orbital Superconducting Magnetosphere Coils')).toBeVisible({ timeout: 10000 });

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
    await expect(page.locator('text=Basel III Inspected Supercritical Fusion Fuel Vaults')).toBeVisible({ timeout: 10000 });"""

assert old_api_target in content, "old_api_target not found"
assert old_mag_target in content, "old_mag_target not found"
assert old_ui_target in content, "old_ui_target not found"

content = content.replace(old_api_target, new_api_target, 1)
content = content.replace(old_mag_target, new_mag_target, 1)
content = content.replace(old_ui_target, new_ui_target, 1)

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Aligned spec assertions for Phase XXX successfully!")
