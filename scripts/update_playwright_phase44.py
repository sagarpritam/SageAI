import re

spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, 'r', encoding='utf-8') as f:
    content = f.read()

contract_block = """  test('GET /api/infrastructure/gravitational-wave-interferometer and POST /tune-phase verifies Gravitational Wave Interferometer', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/gravitational-wave-interferometer/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.interferometer_id).toBe('GWIS-LISA-DECIGO-DEEPSPACE-01');
    expect(telemetry.arm_length_km).toBeGreaterThanOrEqual(2500000.0);
    expect(telemetry.inter_satellite_optical_throughput_pbps).toBeGreaterThanOrEqual(1000.0);
    expect(telemetry.active_constellation_arms).toBeGreaterThanOrEqual(4);

    const armsRes = await request.get('/api/infrastructure/gravitational-wave-interferometer/arms');
    expect(armsRes.status()).toBe(200);
    const arms = await armsRes.json();
    expect(arms.length).toBeGreaterThanOrEqual(4);

    const tuneRes = await request.post('/api/infrastructure/gravitational-wave-interferometer/tune-phase', {
      data: { arm_id: 'GWIS-ARM-LISA-ALPHA', phase_trim_rad: 0.00002 },
    });
    expect(tuneRes.status()).toBe(200);
    const tuneData = await tuneRes.json();
    expect(tuneData.tuning_id).toContain('GWIS-TUNE-');
    expect(tuneData.status).toContain('PHASE_LOCK');
  });

  test('GET /api/security/non-abelian-braid-sentinel and POST /weave-braid verifies Non-Abelian Braid Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/non-abelian-braid-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('NAAS-TOPOLOGICAL-BRAID-01');
    expect(posture.quantum_hall_filling_factor).toBe('5/2');
    expect(posture.eavesdropping_rejection_db).toBeLessThanOrEqual(-100.0);
    expect(posture.active_majorana_clusters).toBeGreaterThanOrEqual(4);

    const clRes = await request.get('/api/security/non-abelian-braid-sentinel/clusters');
    expect(clRes.status()).toBe(200);
    const clusters = await clRes.json();
    expect(clusters.length).toBeGreaterThanOrEqual(4);

    const wvRes = await request.post('/api/security/non-abelian-braid-sentinel/weave-braid', {
      data: { cluster_id: 'NAAS-CLUSTER-KITAEV-NANOWIRE', braid_cycles: 24 },
    });
    expect(wvRes.status()).toBe(200);
    const wvData = await wvRes.json();
    expect(wvData.weave_id).toContain('NAAS-WEAVE-');
    expect(wvData.status).toContain('BRAID_UNITARY');
  });

  test('GET /api/finance/baryon-asymmetry-dao and POST /stake verifies Baryon Asymmetry Yield DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/baryon-asymmetry-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('BAID-PRIMORDIAL-LEPTOGENESIS-01');
    expect(summary.total_staked_inflationary_capital_quadrillion_usd).toBeGreaterThanOrEqual(500.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(20.0);
    expect(summary.active_baryogenesis_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/baryon-asymmetry-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/baryon-asymmetry-dao/stake', {
      data: { vault_id: 'BAID-VAULT-THERMAL-LEPTOGENESIS', stake_volume_quadrillion_usd: 25.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('BAID-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

ui_block = """    // Switch to Tab 128: Deep-Space Gravitational Wave Strain Interferometer & Laser Heterodyne Backbone
    const gwTab = page.locator('[data-testid="gravitational-wave-tab"]');
    await expect(gwTab).toBeVisible();
    await gwTab.click();

    await expect(page.locator('text=Deep-Space Gravitational Wave Strain Interferometer & Laser Heterodyne Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Spaceborne Laser Interferometer Arms & Gravitational Sensors')).toBeVisible({ timeout: 10000 });

    const tunePhaseBtn = page.locator('[data-testid="tune-interferometer-phase-btn"]');
    await expect(tunePhaseBtn).toBeVisible({ timeout: 10000 });
    await tunePhaseBtn.click();
    await expect(page.locator('[data-testid="gravitational-wave-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Phase Tuned:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 129: Non-Abelian Anyon Topological Braid Zero-Knowledge Sentinel
    const anyonTab = page.locator('[data-testid="non-abelian-braid-tab"]');
    await expect(anyonTab).toBeVisible();
    await anyonTab.click();

    await expect(page.locator('text=Non-Abelian Anyon Topological Braid Zero-Knowledge Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Majorana Zero Mode Nanowire & FQHE Braiding Clusters')).toBeVisible({ timeout: 10000 });

    const weaveBraidBtn = page.locator('[data-testid="weave-majorana-braid-btn"]');
    await expect(weaveBraidBtn).toBeVisible({ timeout: 10000 });
    await weaveBraidBtn.click();
    await expect(page.locator('[data-testid="non-abelian-braid-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Braid Weaved:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 130: Cosmic Baryon Asymmetry Leptogenesis & Primordial Inflationary Yield DAO
    const baryonTab = page.locator('[data-testid="baryon-asymmetry-tab"]');
    await expect(baryonTab).toBeVisible();
    await baryonTab.click();

    await expect(page.locator('text=Cosmic Baryon Asymmetry Leptogenesis & Primordial Inflationary Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cosmic Baryogenesis & Primordial Inflation Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeBaryonBtn = page.locator('[data-testid="stake-baryon-vault-btn"]');
    await expect(stakeBaryonBtn).toBeVisible({ timeout: 10000 });
    await stakeBaryonBtn.click();
    await expect(page.locator('[data-testid="baryon-asymmetry-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Insert contract tests right before the UI flow test
contract_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"
if contract_marker in content:
    content = content.replace(contract_marker, contract_block + "\n" + contract_marker, 1)
    print("Injected contract tests!")
else:
    print("Contract marker NOT found!")

# Insert UI flow steps right after Tab 127 checks
ui_marker = "await expect(page.locator('text=Nuclear Pasta Staked:').first()).toBeVisible({ timeout: 10000 });"
if ui_marker in content:
    content = content.replace(ui_marker, ui_marker + "\n\n" + ui_block, 1)
    print("Injected UI flow steps!")
else:
    print("UI marker NOT found!")

with open(spec_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated sage-web/tests/global-scale-syndicate.spec.ts for Phase XLIV!")
