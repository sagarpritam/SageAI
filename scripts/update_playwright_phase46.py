import os

spec_path = r"sage-web\tests\global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests to insert right after the cosmic-reionization-21cm contract test
phase46_contract_tests = """
  test('GET /api/infrastructure/quantum-spin-liquid and POST /tune-vortex verifies Quantum Spin Liquid Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/quantum-spin-liquid/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('QSLB-KITAEV-MAJORANA-01');
    expect(telemetry.thermal_hall_conductance_half_integer).toBe(0.5);
    expect(telemetry.network_throughput_petabits_per_sec).toBeGreaterThanOrEqual(1500.0);
    expect(telemetry.active_ribbon_channels).toBeGreaterThanOrEqual(4);

    const ribRes = await request.get('/api/infrastructure/quantum-spin-liquid/ribbons');
    expect(ribRes.status()).toBe(200);
    const ribbons = await ribRes.json();
    expect(ribbons.length).toBeGreaterThanOrEqual(4);

    const tuneRes = await request.post('/api/infrastructure/quantum-spin-liquid/tune-vortex', {
      data: { ribbon_id: 'KITAEV-HONEYCOMB-ALPHA', flux_quantum_bias: 0.5 },
    });
    expect(tuneRes.status()).toBe(200);
    const tuneData = await tuneRes.json();
    expect(tuneData.tuning_id).toContain('QSLB-TUNE-');
    expect(tuneData.status).toContain('LOCKED');
  });

  test('GET /api/security/noncommutative-geometry and POST /evaluate-spectral-action verifies Noncommutative Geometry Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/noncommutative-geometry/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('NCGS-CONNES-SPECTRAL-01');
    expect(posture.ko_dimension).toBe(8);
    expect(posture.dixmier_trace_regularized).toBe(true);
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-100.0);
    expect(posture.active_spectral_manifolds).toBeGreaterThanOrEqual(4);

    const mnRes = await request.get('/api/security/noncommutative-geometry/manifolds');
    expect(mnRes.status()).toBe(200);
    const manifolds = await mnRes.json();
    expect(manifolds.length).toBeGreaterThanOrEqual(4);

    const evRes = await request.post('/api/security/noncommutative-geometry/evaluate-spectral-action', {
      data: { manifold_id: 'CONNES-STANDARD-MODEL', cutoff_scale_gev: 1.0e16 },
    });
    expect(evRes.status()).toBe(200);
    const evData = await evRes.json();
    expect(evData.spectral_eval_id).toContain('NCGS-EVAL-');
    expect(evData.status).toContain('SPECTRAL_ACTION');
  });

  test('GET /api/finance/cosmic-inflation-tensor and POST /stake verifies Cosmic Inflation Tensor Mode DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/cosmic-inflation-tensor/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('CITM-PRIMORDIAL-B-MODE-01');
    expect(summary.total_staked_polarization_capital_quadrillion_usd).toBeGreaterThanOrEqual(500.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(20.0);
    expect(summary.active_polarization_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/cosmic-inflation-tensor/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/cosmic-inflation-tensor/stake', {
      data: { vault_id: 'PRIMORDIAL-B-MODE-INFLATON', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('CITM-STAKE-');
    expect(stkData.status).toContain('POLARIZATION');
  });
"""

# Find anchor for contract tests
anchor_contract = "expect(stkData.status).toContain('COSMIC_DAWN');\n  });"
if anchor_contract not in content:
    raise Exception(f"Could not find anchor_contract in {spec_path}")

content = content.replace(anchor_contract, anchor_contract + phase46_contract_tests, 1)

# 2. Interactive UI tests inside the main dashboard navigation test
phase46_ui_tests = """
    // Switch to Tab 134: Kitaev Quantum Spin Liquid Majorana Fermion Edge-Mode Optical Ribbon Backbone
    const qslTab = page.locator('[data-testid="quantum-spin-liquid-tab"]');
    await expect(qslTab).toBeVisible();
    await qslTab.click();

    await expect(page.locator('text=Kitaev Quantum Spin Liquid Majorana Fermion Edge-Mode Optical Ribbon Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kitaev Honeycomb Lattice Optical Ribbon Channels')).toBeVisible({ timeout: 10000 });

    const tuneQslBtn = page.locator('[data-testid="tune-qsl-vortex-btn"]');
    await expect(tuneQslBtn).toBeVisible({ timeout: 10000 });
    await tuneQslBtn.click();
    await expect(page.locator('[data-testid="quantum-spin-liquid-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vortex Tuned:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 135: Connes Noncommutative Geometry Spectral Triplet Zero-Day Cryptographic Sentinel
    const ncgTab = page.locator('[data-testid="noncommutative-geometry-tab"]');
    await expect(ncgTab).toBeVisible();
    await ncgTab.click();

    await expect(page.locator('text=Connes Noncommutative Geometry Spectral Triplet Zero-Day Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Connes Noncommutative Spectral Triplet Manifolds')).toBeVisible({ timeout: 10000 });

    const evalNcgBtn = page.locator('[data-testid="evaluate-ncg-spectral-btn"]');
    await expect(evalNcgBtn).toBeVisible({ timeout: 10000 });
    await evalNcgBtn.click();
    await expect(page.locator('[data-testid="noncommutative-geometry-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Spectral Action Sealed:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 136: Primordial B-Mode Cosmic Microwave Background Gravitational Wave Polarization Yield DAO
    const citmTab = page.locator('[data-testid="cosmic-inflation-tensor-tab"]');
    await expect(citmTab).toBeVisible();
    await citmTab.click();

    await expect(page.locator('text=Primordial B-Mode Cosmic Microwave Background Gravitational Wave Polarization Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Primordial Inflationary CMB B-Mode Tensor Polarization Vaults')).toBeVisible({ timeout: 10000 });

    const stakeCitmBtn = page.locator('[data-testid="stake-inflation-tensor-btn"]');
    await expect(stakeCitmBtn).toBeVisible({ timeout: 10000 });
    await stakeCitmBtn.click();
    await expect(page.locator('[data-testid="cosmic-inflation-tensor-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Find anchor for UI test (before await context.close())
anchor_ui = """    const stakeReionBtn = page.locator('[data-testid="stake-cosmic-reionization-btn"]');
    await expect(stakeReionBtn).toBeVisible({ timeout: 10000 });
    await stakeReionBtn.click();
    await expect(page.locator('[data-testid="cosmic-reionization-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });"""

if anchor_ui not in content:
    raise Exception(f"Could not find anchor_ui in {spec_path}")

content = content.replace(anchor_ui, anchor_ui + "\n" + phase46_ui_tests, 1)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully injected Phase XLVI tests into {spec_path}!")
