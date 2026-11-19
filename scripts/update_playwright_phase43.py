import re

spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, 'r', encoding='utf-8') as f:
    content = f.read()

contract_block = """  test('GET /api/infrastructure/axion-string-backbone and POST /resonate verifies Axion String Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/axion-string-backbone/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('ASNB-TOPOLOGICAL-STRING-01');
    expect(telemetry.domain_wall_number_n_dw).toBe(1);
    expect(telemetry.network_throughput_petabits_per_sec).toBeGreaterThanOrEqual(1000.0);
    expect(telemetry.active_resonators).toBeGreaterThanOrEqual(4);

    const resRes = await request.get('/api/infrastructure/axion-string-backbone/resonators');
    expect(resRes.status()).toBe(200);
    const resonators = await resRes.json();
    expect(resonators.length).toBeGreaterThanOrEqual(4);

    const rsnRes = await request.post('/api/infrastructure/axion-string-backbone/resonate', {
      data: { resonator_id: 'ASNB-RES-KIBBLE-ALPHA', frequency_ghz: 245.0 },
    });
    expect(rsnRes.status()).toBe(200);
    const rsnData = await rsnRes.json();
    expect(rsnData.resonance_id).toContain('ASNB-RES-');
    expect(rsnData.status).toContain('RESONANCE');
  });

  test('GET /api/security/unparticle-sentinel and POST /quench verifies Unparticle Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/unparticle-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('USIS-GEORGI-CONFORMAL-01');
    expect(posture.scaling_dimension_d_u).toBe(1.35);
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-100.0);
    expect(posture.active_detection_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/unparticle-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const qncRes = await request.post('/api/security/unparticle-sentinel/quench', {
      data: { sector_id: 'USIS-SECTOR-BANKS-ZAKS-01', quench_intensity_gev: 0.05 },
    });
    expect(qncRes.status()).toBe(200);
    const qncData = await qncRes.json();
    expect(qncData.quench_id).toContain('USIS-QUENCH-');
    expect(qncData.status).toContain('QUENCHED');
  });

  test('GET /api/finance/nuclear-pasta-dao and POST /stake verifies Nuclear Pasta DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/nuclear-pasta-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('NPYD-PULSAR-CRUST-01');
    expect(summary.crustal_shear_modulus_erg_cm3).toBeGreaterThanOrEqual(1.0e30);
    expect(summary.total_staked_compaction_capital_quadrillion_usd).toBeGreaterThanOrEqual(500.0);
    expect(summary.active_pasta_phases).toBeGreaterThanOrEqual(4);

    const phRes = await request.get('/api/finance/nuclear-pasta-dao/phases');
    expect(phRes.status()).toBe(200);
    const phases = await phRes.json();
    expect(phases.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/nuclear-pasta-dao/stake', {
      data: { phase_id: 'NPYD-PHASE-GNOCCHI-01', stake_volume_quadrillion_usd: 18.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('NPYD-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

ui_block = """    // Switch to Tab 125: Cosmic Axion String-Wall Network Topological Ingress & Domain Wall Resonator
    const axionStringTab = page.locator('[data-testid="axion-string-tab"]');
    await expect(axionStringTab).toBeVisible();
    await axionStringTab.click();

    await expect(page.locator('text=Cosmic Axion String-Wall Network Topological Ingress & Domain Wall Resonator').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cosmic Axion String Loop & Domain Wall Resonators')).toBeVisible({ timeout: 10000 });

    const resonateWallBtn = page.locator('[data-testid="resonate-axion-wall-btn"]');
    await expect(resonateWallBtn).toBeVisible({ timeout: 10000 });
    await resonateWallBtn.click();
    await expect(page.locator('[data-testid="axion-string-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Axion Wall Resonated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 126: Scale-Invariant Georgi Unparticle Missing-Energy Zero-Day Cryptographic Sentinel
    const unparticleTab = page.locator('[data-testid="unparticle-sentinel-tab"]');
    await expect(unparticleTab).toBeVisible();
    await unparticleTab.click();

    await expect(page.locator('text=Scale-Invariant Georgi Unparticle Missing-Energy Zero-Day Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Conformal Scale-Invariant Detection Sectors & Missing-Energy Trackers')).toBeVisible({ timeout: 10000 });

    const quenchUnparticleBtn = page.locator('[data-testid="quench-unparticle-btn"]');
    await expect(quenchUnparticleBtn).toBeVisible({ timeout: 10000 });
    await quenchUnparticleBtn.click();
    await expect(page.locator('[data-testid="unparticle-sentinel-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Unparticle Leakage Quenched:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 127: Neutron Star Crust Nuclear Pasta (Gnocchi/Spaghetti/Lasagna Phase) Ultra-Dense Compaction Yield DAO
    const nuclearPastaTab = page.locator('[data-testid="nuclear-pasta-tab"]');
    await expect(nuclearPastaTab).toBeVisible();
    await nuclearPastaTab.click();

    await expect(page.locator('text=Neutron Star Crust Nuclear Pasta (Gnocchi/Spaghetti/Lasagna Phase) Ultra-Dense Compaction Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Frustrated Coulomb Nuclear Pasta Geometry Staking Vaults')).toBeVisible({ timeout: 10000 });

    const stakePastaBtn = page.locator('[data-testid="stake-nuclear-pasta-btn"]');
    await expect(stakePastaBtn).toBeVisible({ timeout: 10000 });
    await stakePastaBtn.click();
    await expect(page.locator('[data-testid="nuclear-pasta-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nuclear Pasta Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# 1. Insert contract_block before "test('Dashboard loads Global Scale Syndicate tab and verifies all"
marker_contract = "test('Dashboard loads Global Scale Syndicate tab and verifies all"
if marker_contract in content:
    content = content.replace(marker_contract, contract_block + "\n  " + marker_contract)
else:
    print("Could not find contract marker!")

# 2. Insert ui_block before "await context.close();" at the end of the test
marker_ui = "await context.close();"
if marker_ui in content:
    content = content.replace(marker_ui, ui_block + "\n    " + marker_ui)
else:
    print("Could not find UI marker!")

with open(spec_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated sage-web/tests/global-scale-syndicate.spec.ts for Phase XLIII!")
