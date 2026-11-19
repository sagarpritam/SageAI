import os

spec_path = r"sage-web\tests\global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests to insert right after the bec-dark-energy contract test
phase48_contract_tests = """
  test('GET /api/infrastructure/hoti-bismuth and POST /tune-corner-mode verifies HOTI Bismuth Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/hoti-bismuth/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('HOTI-BISMUTH-HINGE-01');
    expect(telemetry.fractional_corner_charge_e).toBe(0.5);
    expect(telemetry.network_throughput_petabits_per_sec).toBeGreaterThanOrEqual(2000.0);
    expect(telemetry.active_hoti_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/hoti-bismuth/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const tuneRes = await request.post('/api/infrastructure/hoti-bismuth/tune-corner-mode', {
      data: { channel_id: 'BISMUTH-HINGE-01', bias_potential_mv: 15.0 },
    });
    expect(tuneRes.status()).toBe(200);
    const tuneData = await tuneRes.json();
    expect(tuneData.tuning_id).toContain('HOTI-TUNE-');
    expect(tuneData.status).toContain('LOCKED');
  });

  test('GET /api/security/scft-bootstrap and POST /solve-crossing-bounds verifies SCFT Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/scft-bootstrap/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('SCFT-BOOTSTRAP-01');
    expect(posture.spacetime_dimension).toBe(4);
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-115.0);
    expect(posture.active_bootstrap_sectors).toBeGreaterThanOrEqual(4);

    const scRes = await request.get('/api/security/scft-bootstrap/sectors');
    expect(scRes.status()).toBe(200);
    const sectors = await scRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const solveRes = await request.post('/api/security/scft-bootstrap/solve-crossing-bounds', {
      data: { sector_id: 'MINIMAL-ARGYRES-DOUGLAS', derivative_order: 24 },
    });
    expect(solveRes.status()).toBe(200);
    const solveData = await solveRes.json();
    expect(solveData.solve_id).toContain('SCFT-SOLVE-');
    expect(solveData.status).toContain('VERIFIED');
  });

  test('GET /api/finance/cosmic-neutrino-relic and POST /stake verifies Cosmic Neutrino Relic DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/cosmic-neutrino-relic/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('CNBR-RELIC-NEUTRINO-01');
    expect(summary.total_staked_relic_capital_quadrillion_usd).toBeGreaterThanOrEqual(750.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(25.0);
    expect(summary.active_relic_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/cosmic-neutrino-relic/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/cosmic-neutrino-relic/stake', {
      data: { vault_id: 'PRIMORDIAL-DECOUPLING-1S', stake_volume_quadrillion_usd: 35.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('CNBR-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

# Find anchor for contract tests
anchor_contract = "expect(stkData.status).toContain('STAKED');\n  });"
if anchor_contract not in content:
    raise Exception(f"Could not find anchor_contract in {spec_path}")

# find the last occurrence of anchor_contract (which is bec-dark-energy test)
pos_contract = content.rfind(anchor_contract)
content = content[:pos_contract + len(anchor_contract)] + phase48_contract_tests + content[pos_contract + len(anchor_contract):]

# 2. Interactive UI tests inside the main dashboard navigation test
phase48_ui_tests = """
    // Switch to Tab 140: Higher-Order Topological Insulator (HOTI) Bismuth Corner-State Optical Backbone
    const hotiTab = page.locator('[data-testid="hoti-bismuth-tab"]');
    await expect(hotiTab).toBeVisible();
    await hotiTab.click();

    await expect(page.locator('text=Higher-Order Topological Insulator (HOTI) Bismuth Corner-State Optical Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=HOTI Bismuth Hinge Channels & Fractionalized Corner Modes')).toBeVisible({ timeout: 10000 });

    const tuneHotiBtn = page.locator('[data-testid="tune-hoti-corner-btn"]');
    await expect(tuneHotiBtn).toBeVisible({ timeout: 10000 });
    await tuneHotiBtn.click();
    await expect(page.locator('[data-testid="hoti-bismuth-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Corner Mode Tuned:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 141: 4D N=2 Superconformal Field Theory (SCFT) Conformal Bootstrap Cryptographic Sentinel
    const scftTab = page.locator('[data-testid="scft-bootstrap-tab"]');
    await expect(scftTab).toBeVisible();
    await scftTab.click();

    await expect(page.locator('text=4D N=2 Superconformal Field Theory (SCFT) Conformal Bootstrap Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=SCFT Conformal Bootstrap Sectors & Chiral Vertex Algebras')).toBeVisible({ timeout: 10000 });

    const solveScftBtn = page.locator('[data-testid="solve-scft-bounds-btn"]');
    await expect(solveScftBtn).toBeVisible({ timeout: 10000 });
    await solveScftBtn.click();
    await expect(page.locator('[data-testid="scft-bootstrap-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Crossing Bounds Solved:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 142: Cosmic Neutrino Background (CvB) Relic Decoupling Temperature Asymmetry Yield DAO
    const cnbrTab = page.locator('[data-testid="cosmic-neutrino-relic-tab"]');
    await expect(cnbrTab).toBeVisible();
    await cnbrTab.click();

    await expect(page.locator('text=Cosmic Neutrino Background (CνB) Relic Decoupling Temperature Asymmetry Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cosmic Neutrino Background Relic Decoupling Vaults')).toBeVisible({ timeout: 10000 });

    const stakeCnbrBtn = page.locator('[data-testid="stake-cosmic-neutrino-btn"]');
    await expect(stakeCnbrBtn).toBeVisible({ timeout: 10000 });
    await stakeCnbrBtn.click();
    await expect(page.locator('[data-testid="cosmic-neutrino-relic-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Find anchor for UI test (before await context.close())
anchor_ui = """    const stakeBecBtn = page.locator('[data-testid="stake-bec-superfluid-btn"]');
    await expect(stakeBecBtn).toBeVisible({ timeout: 10000 });
    await stakeBecBtn.click();
    await expect(page.locator('[data-testid="bec-dark-energy-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });"""

if anchor_ui not in content:
    raise Exception(f"Could not find anchor_ui in {spec_path}")

content = content.replace(anchor_ui, anchor_ui + "\n" + phase48_ui_tests, 1)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully injected Phase XLVIII tests into {spec_path}!")
