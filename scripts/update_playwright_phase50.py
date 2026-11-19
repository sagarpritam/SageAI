spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection
contract_tests_phase50 = """
  test('GET /api/infrastructure/fibonacci-braid and POST /synthesize-gate verifies Fibonacci Braid Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/fibonacci-braid/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('FIBONACCI-BRAID-01');
    expect(telemetry.golden_ratio_quantum_dimension).toBe(1.6180339887);
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(3200.0);
    expect(telemetry.active_braid_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/fibonacci-braid/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const synthRes = await request.post('/api/infrastructure/fibonacci-braid/synthesize-gate', {
      data: { channel_id: 'FIBONACCI-BRAID-ALPHA', target_unitary: 'HADAMARD_TOPOLOGICAL', solovay_kitaev_depth: 32 },
    });
    expect(synthRes.status()).toBe(200);
    const synthData = await synthRes.json();
    expect(synthData.synthesis_id).toContain('FIB-GATE-');
    expect(synthData.status).toContain('SYNTHESIZED');
  });

  test('GET /api/security/kerr-cft-sentinel and POST /verify-dual-stress-tensor verifies Kerr CFT Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/kerr-cft-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('KERR-CFT-SENTINEL-01');
    expect(posture.spacetime_geometry).toBe('NEAR_HORIZON_EXTREMAL_KERR_NHEK');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-130.0);
    expect(posture.active_sentinel_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/kerr-cft-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const verifRes = await request.post('/api/security/kerr-cft-sentinel/verify-dual-stress-tensor', {
      data: { sector_id: 'NHEK-ERGOREGION-STABILIZER', angular_momentum_quantum_m: 2 },
    });
    expect(verifRes.status()).toBe(200);
    const verifData = await verifRes.json();
    expect(verifData.verification_id).toContain('KERR-CFT-VERIF-');
    expect(verifData.status).toContain('SEALED');
  });

  test('GET /api/finance/hawking-area-dao and POST /stake verifies Hawking Area DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/hawking-area-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('HAWKING-AREA-DAO-01');
    expect(summary.total_staked_horizon_capital_quadrillion_usd).toBeGreaterThanOrEqual(900.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(34.0);
    expect(summary.active_horizon_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/hawking-area-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/hawking-area-dao/stake', {
      data: { vault_id: 'IRREVERSIBLE-HORIZON-GROWTH', stake_volume_quadrillion_usd: 45.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('HAWKING-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

# 2. UI Interactive Workflows injection
ui_tests_phase50 = """
    // Switch to Tab 146: Fibonacci Anyon Non-Abelian Quantum Braid Fault-Tolerant Universal Optical Computer
    const fibTab = page.locator('[data-testid="fibonacci-braid-tab"]');
    await expect(fibTab).toBeVisible();
    await fibTab.click();

    await expect(page.locator('text=Fibonacci Anyon Non-Abelian Quantum Braid Fault-Tolerant Universal Optical Computer').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fibonacci Anyon Non-Abelian Braid Channels & Gate Synthesis')).toBeVisible({ timeout: 10000 });

    const synthFibBtn = page.locator('[data-testid="synthesize-fib-gate-btn"]');
    await expect(synthFibBtn).toBeVisible({ timeout: 10000 });
    await synthFibBtn.click();
    await expect(page.locator('[data-testid="fibonacci-braid-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Gate Synthesized:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 147: Extremal Kerr Black Hole / CFT Dual Super-Radiant Cryptographic Sentinel
    const kerrTab = page.locator('[data-testid="kerr-cft-tab"]');
    await expect(kerrTab).toBeVisible();
    await kerrTab.click();

    await expect(page.locator('text=Extremal Kerr Black Hole / CFT Dual Super-Radiant Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kerr/CFT Conformal Sectors & Asymptotic Symmetry Group')).toBeVisible({ timeout: 10000 });

    const verifKerrBtn = page.locator('[data-testid="verify-kerr-cft-btn"]');
    await expect(verifKerrBtn).toBeVisible({ timeout: 10000 });
    await verifKerrBtn.click();
    await expect(page.locator('[data-testid="kerr-cft-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Dual Stress Tensor Verified:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 148: Bekenstein-Hawking Black Hole Area Theorem Irreversible Horizon Entropy Treasury DAO
    const hawkingTab = page.locator('[data-testid="hawking-area-tab"]');
    await expect(hawkingTab).toBeVisible();
    await hawkingTab.click();

    await expect(page.locator('text=Bekenstein-Hawking Black Hole Area Theorem Irreversible Horizon Entropy Treasury DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Irreversible Horizon Expansion Vaults & Entropy Reserves')).toBeVisible({ timeout: 10000 });

    const stakeHawkingBtn = page.locator('[data-testid="stake-hawking-area-btn"]');
    await expect(stakeHawkingBtn).toBeVisible({ timeout: 10000 });
    await stakeHawkingBtn.click();
    await expect(page.locator('[data-testid="hawking-area-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Horizon Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Insert contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
dashboard_needle = "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_needle in content:
    content = content.replace(dashboard_needle, contract_tests_phase50.strip() + "\n\n  " + dashboard_needle)
else:
    raise Exception(f"Could not find needle: {dashboard_needle}")

# Insert UI tests before `await context.close();`
context_close_needle = "await context.close();"
pos = content.rfind(context_close_needle)
if pos != -1:
    content = content[:pos] + ui_tests_phase50 + "\n    " + content[pos:]
else:
    raise Exception(f"Could not find needle: {context_close_needle}")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase L into global-scale-syndicate.spec.ts!")
