import re

spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, 'r', encoding='utf-8') as f:
    content = f.read()

contract_block = """  test('GET /api/infrastructure/quantum-hall-skyrmion and POST /pump-precession verifies Quantum Hall Skyrmion Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/quantum-hall-skyrmion/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('QHSB-TOPOLOGICAL-SKYRMION-01');
    expect(telemetry.landau_filling_factor_nu).toBe(1.0);
    expect(telemetry.network_throughput_petabits_per_sec).toBeGreaterThanOrEqual(1500.0);
    expect(telemetry.active_spin_textures).toBeGreaterThanOrEqual(4);

    const texRes = await request.get('/api/infrastructure/quantum-hall-skyrmion/textures');
    expect(texRes.status()).toBe(200);
    const textures = await texRes.json();
    expect(textures.length).toBeGreaterThanOrEqual(4);

    const pumpRes = await request.post('/api/infrastructure/quantum-hall-skyrmion/pump-precession', {
      data: { texture_id: 'QHSB-TEXTURE-LATTICE-TRIANGULAR', pump_frequency_ghz: 14.5 },
    });
    expect(pumpRes.status()).toBe(200);
    const pumpData = await pumpRes.json();
    expect(pumpData.pumping_id).toContain('QHSB-PUMP-');
    expect(pumpData.status).toContain('SPIN_PRECESSION');
  });

  test('GET /api/security/chiral-anomaly-wzw and POST /evaluate-cocycle verifies Chiral Anomaly WZW Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/chiral-anomaly-wzw/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('CAWS-WESS-ZUMINO-WITTEN-01');
    expect(posture.five_form_differential_degree).toBe(5);
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-100.0);
    expect(posture.active_anomaly_manifolds).toBeGreaterThanOrEqual(4);

    const mnRes = await request.get('/api/security/chiral-anomaly-wzw/manifolds');
    expect(mnRes.status()).toBe(200);
    const manifolds = await mnRes.json();
    expect(manifolds.length).toBeGreaterThanOrEqual(4);

    const evRes = await request.post('/api/security/chiral-anomaly-wzw/evaluate-cocycle', {
      data: { manifold_id: 'CAWS-MANIFOLD-SU3-CHIRAL', differential_order: 5 },
    });
    expect(evRes.status()).toBe(200);
    const evData = await evRes.json();
    expect(evData.evaluation_id).toContain('CAWS-EVAL-');
    expect(evData.status).toContain('WZW_COCYCLE');
  });

  test('GET /api/finance/cosmic-reionization-21cm and POST /stake verifies Cosmic Reionization 21cm DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/cosmic-reionization-21cm/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('CR21-EPOCH-REIONIZATION-01');
    expect(summary.total_staked_cosmic_dawn_capital_quadrillion_usd).toBeGreaterThanOrEqual(500.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(20.0);
    expect(summary.active_reionization_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/cosmic-reionization-21cm/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/cosmic-reionization-21cm/stake', {
      data: { vault_id: 'CR21-VAULT-WOUTHUYSEN-FIELD', stake_volume_quadrillion_usd: 30.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('CR21-STAKE-');
    expect(stkData.status).toContain('COSMIC_DAWN');
  });
"""

ui_block = """    // Switch to Tab 131: Quantum Hall Ferromagnet Skyrmion Spin-Texture Resonant Microwave Ingress Backbone
    const skyrmionTab = page.locator('[data-testid="quantum-hall-skyrmion-tab"]');
    await expect(skyrmionTab).toBeVisible();
    await skyrmionTab.click();

    await expect(page.locator('text=Quantum Hall Ferromagnet Skyrmion Spin-Texture Resonant Microwave Ingress Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Quantum Hall Ferromagnet Spin Textures & Resonators')).toBeVisible({ timeout: 10000 });

    const pumpPrecessionBtn = page.locator('[data-testid="pump-skyrmion-precession-btn"]');
    await expect(pumpPrecessionBtn).toBeVisible({ timeout: 10000 });
    await pumpPrecessionBtn.click();
    await expect(page.locator('[data-testid="quantum-hall-skyrmion-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Precession Pumped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 132: Chiral Anomaly Wess-Zumino-Witten (WZW) Non-Abelian Differential Form Sentinel
    const wzwTab = page.locator('[data-testid="chiral-anomaly-wzw-tab"]');
    await expect(wzwTab).toBeVisible();
    await wzwTab.click();

    await expect(page.locator('text=Chiral Anomaly Wess-Zumino-Witten (WZW) Non-Abelian Differential Form Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Chiral Anomaly Differential Form Manifolds')).toBeVisible({ timeout: 10000 });

    const evalCocycleBtn = page.locator('[data-testid="evaluate-wzw-cocycle-btn"]');
    await expect(evalCocycleBtn).toBeVisible({ timeout: 10000 });
    await evalCocycleBtn.click();
    await expect(page.locator('[data-testid="chiral-anomaly-wzw-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cocycle Sealed:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 133: Epoch of Reionization 21-cm Neutral Hydrogen Hyperfine Line Global Tomography Yield DAO
    const reionTab = page.locator('[data-testid="cosmic-reionization-tab"]');
    await expect(reionTab).toBeVisible();
    await reionTab.click();

    await expect(page.locator('text=Epoch of Reionization 21-cm Neutral Hydrogen Hyperfine Line Global Tomography Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cosmic Dawn 21-cm Hyperfine Neutral Hydrogen Tomography Vaults')).toBeVisible({ timeout: 10000 });

    const stakeReionBtn = page.locator('[data-testid="stake-cosmic-reionization-btn"]');
    await expect(stakeReionBtn).toBeVisible({ timeout: 10000 });
    await stakeReionBtn.click();
    await expect(page.locator('[data-testid="cosmic-reionization-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Insert contract tests right before the dashboard UI flow test
contract_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"
if contract_marker in content:
    content = content.replace(contract_marker, contract_block + "\n" + contract_marker, 1)
    print("Injected Phase XLV contract tests!")
else:
    print("Contract marker NOT found!")

# Insert UI flow steps right after Tab 130 checks
ui_marker = "await expect(page.locator('[data-testid=\"baryon-asymmetry-receipt\"]')).toBeVisible({ timeout: 10000 });\n    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });"
if ui_marker in content:
    content = content.replace(ui_marker, ui_marker + "\n\n" + ui_block, 1)
    print("Injected Phase XLV UI flow steps!")
else:
    print("UI marker NOT found!")

with open(spec_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated sage-web/tests/global-scale-syndicate.spec.ts for Phase XLV!")
