import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
contract_tests = """  test('GET /api/infrastructure/anyon-topological and POST /braid-fusion verifies Fibonacci Anyon Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/anyon-topological/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('FIBONACCI-ANYON-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(4800.0);
    expect(telemetry.active_fusion_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/anyon-topological/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const braidRes = await request.post('/api/infrastructure/anyon-topological/braid-fusion', {
      data: { channel_id: 'FIBONACCI-FUSION-ALPHA', braid_steps: 12 },
    });
    expect(braidRes.status()).toBe(200);
    const braidData = await braidRes.json();
    expect(braidData.fusion_id).toContain('FIBONACCI-FUSION-');
    expect(braidData.status).toContain('BRAIDED');
  });

  test('GET /api/security/majorana-parity-sentinel and POST /verify-parity verifies Kitaev Parity Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/majorana-parity-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('KITAEV-PARITY-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-150.0);
    expect(posture.active_parity_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/majorana-parity-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const verifRes = await request.post('/api/security/majorana-parity-sentinel/verify-parity', {
      data: { sector_id: 'KITAEV-CHAIN-ZERO-MODE-ALPHA', test_cycles: 1000 },
    });
    expect(verifRes.status()).toBe(200);
    const verifData = await verifRes.json();
    expect(verifData.verification_id).toContain('KITAEV-VERIF-');
    expect(verifData.status).toContain('VERIFIED');
  });

  test('GET /api/finance/ryu-takayanagi-dao and POST /stake verifies Ryu-Takayanagi DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/ryu-takayanagi-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('RYU-TAKAYANAGI-DAO-01');
    expect(summary.total_staked_extremal_capital_quadrillion_usd).toBeGreaterThanOrEqual(1200.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(46.0);
    expect(summary.active_extremal_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/ryu-takayanagi-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/ryu-takayanagi-dao/stake', {
      data: { vault_id: 'RYU-TAKAYANAGI-MINIMAL-SURFACE-CORE', stake_volume_quadrillion_usd: 75.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('RYU-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

"""

dashboard_marker = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_marker not in content:
    raise ValueError(f"Marker '{dashboard_marker}' not found in spec file!")

content = content.replace(dashboard_marker, contract_tests + dashboard_marker)

# 2. Add UI interactions at the end of the dashboard test right before "await context.close();"
ui_interactions = """    // Switch to Tab 164: Non-Abelian Fibonacci Anyon Topological Charge Quantum Bus
    const fibonacciAnyonTab = page.locator('[data-testid="fibonacci-anyon-tab"]');
    await expect(fibonacciAnyonTab).toBeVisible();
    await fibonacciAnyonTab.click();

    await expect(page.locator('text=Non-Abelian Fibonacci Anyon Topological Charge Quantum Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fibonacci Anyon Fusion Channels & Braiding Generators')).toBeVisible({ timeout: 10000 });

    const braidAnyonBtn = page.locator('[data-testid="braid-fibonacci-fusion-btn"]');
    await expect(braidAnyonBtn).toBeVisible({ timeout: 10000 });
    await braidAnyonBtn.click();
    await expect(page.locator('[data-testid="fibonacci-anyon-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Anyon Fusion Braided:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 165: Kitaev Chain Majorana Zero Mode Parity Sentinel
    const kitaevParityTab = page.locator('[data-testid="kitaev-parity-tab"]');
    await expect(kitaevParityTab).toBeVisible();
    await kitaevParityTab.click();

    await expect(page.locator('text=Kitaev Chain Majorana Zero Mode Parity Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kitaev Majorana Parity Sectors & Topological Bounds')).toBeVisible({ timeout: 10000 });

    const verifyParityBtn = page.locator('[data-testid="verify-kitaev-parity-btn"]');
    await expect(verifyParityBtn).toBeVisible({ timeout: 10000 });
    await verifyParityBtn.click();
    await expect(page.locator('[data-testid="kitaev-parity-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fermion Parity Verified:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 166: Ryu-Takayanagi Bulk Extremal Minimal Surface Arbitrage DAO
    const rtExtremalTab = page.locator('[data-testid="rt-extremal-tab"]');
    await expect(rtExtremalTab).toBeVisible();
    await rtExtremalTab.click();

    await expect(page.locator('text=Ryu-Takayanagi Bulk Extremal Minimal Surface Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Ryu-Takayanagi Bulk Minimal Surface Geodesics & Extremal Vaults')).toBeVisible({ timeout: 10000 });

    const stakeRtBtn = page.locator('[data-testid="stake-rt-extremal-btn"]');
    await expect(stakeRtBtn).toBeVisible({ timeout: 10000 });
    await stakeRtBtn.click();
    await expect(page.locator('[data-testid="rt-extremal-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Extremal Capital Staked:').first()).toBeVisible({ timeout: 10000 });

"""

close_marker = "    await context.close();"
last_close_idx = content.rfind(close_marker)
if last_close_idx == -1:
    raise ValueError(f"Marker '{close_marker}' not found in spec file!")

content = content[:last_close_idx] + ui_interactions + content[last_close_idx:]

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LVI into global-scale-syndicate.spec.ts!")
