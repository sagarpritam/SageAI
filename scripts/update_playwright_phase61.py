file_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add 3 contract tests right before Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows
contract_tests = '''  test('GET /api/infrastructure/derived-morita-bus and POST /modulate-morita verifies Derived Morita Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/derived-morita-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('DERIVED-MORITA-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(7100.0);
    expect(telemetry.shifted_symplectic_degree).toBe(-1);
    expect(telemetry.active_derived_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/derived-morita-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/derived-morita-bus/modulate-morita', {
      data: { channel_id: 'DERIVED-MORITA-ALPHA', morita_bias_rad: 1.618 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('MORITA-MOD-');
  });

  test('GET /api/security/aps-boundary-sentinel and POST /clamp-boundary verifies APS Boundary Sentinel', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/aps-boundary-sentinel/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.sentinel_id).toBe('APS-BOUNDARY-SENTINEL-01');
    expect(posture.eta_invariant_rejection_db).toBeLessThanOrEqual(-175.0);
    expect(posture.spectral_boundary_stability).toBeGreaterThanOrEqual(0.99999999);
    expect(posture.active_boundary_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/aps-boundary-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/aps-boundary-sentinel/clamp-boundary', {
      data: { sector_id: 'APS-BOUNDARY-ALPHA', spectral_cutoff_rad: 0.31415 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('APS-CLAMP-');
  });

  test('GET /api/finance/drinfeld-center-dao and POST /stake verifies Drinfeld Center DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/drinfeld-center-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('DRINFELD-CENTER-DAO-01');
    expect(summary.total_staked_drinfeld_capital_quadrillion_usd).toBeGreaterThanOrEqual(1800.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(67.0);
    expect(summary.active_drinfeld_vaults).toBeGreaterThanOrEqual(4);

    const vltRes = await request.get('/api/finance/drinfeld-center-dao/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/drinfeld-center-dao/stake', {
      data: { vault_id: 'DRINFELD-CENTER-ALPHA', stake_amount_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('DRINFELD-STAKE-');
  });

'''

target_contract = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"
assert target_contract in content, "target_contract not found"
content = content.replace(target_contract, contract_tests + target_contract, 1)

# 2. Add interactive workflows before await context.close();
ui_workflows = '''    // Switch to Tab 179: Derived Morita Symplectic A-Infinity Interconnect Bus
    const derivedMoritaTab = page.locator('[data-testid="derived-morita-tab"]');
    await expect(derivedMoritaTab).toBeVisible();
    await derivedMoritaTab.click();

    await expect(page.locator('text=Derived Morita Symplectic A-Infinity Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Derived Morita Symplectic Waveguide Channels')).toBeVisible({ timeout: 10000 });

    const modulateMoritaBtn = page.locator('[data-testid="modulate-morita-btn"]');
    await expect(modulateMoritaBtn).toBeVisible({ timeout: 10000 });
    await modulateMoritaBtn.click();
    await expect(page.locator('[data-testid="derived-morita-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Derived Morita Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 180: Atiyah-Patodi-Singer Eta-Invariant Boundary Sentinel
    const apsBoundaryTab = page.locator('[data-testid="aps-boundary-tab"]');
    await expect(apsBoundaryTab).toBeVisible();
    await apsBoundaryTab.click();

    await expect(page.locator('text=Atiyah-Patodi-Singer Eta-Invariant Boundary Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=APS Boundary Spectral Projection Sectors')).toBeVisible({ timeout: 10000 });

    const clampBoundaryBtn = page.locator('[data-testid="clamp-boundary-btn"]');
    await expect(clampBoundaryBtn).toBeVisible({ timeout: 10000 });
    await clampBoundaryBtn.click();
    await expect(page.locator('[data-testid="aps-boundary-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=APS Boundary Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 181: Drinfeld Center Modular Tensor Category Arbitrage DAO
    const drinfeldCenterTab = page.locator('[data-testid="drinfeld-center-tab"]');
    await expect(drinfeldCenterTab).toBeVisible();
    await drinfeldCenterTab.click();

    await expect(page.locator('text=Drinfeld Center Modular Tensor Category Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Drinfeld Center Modular Tensor Arbitrage Vaults')).toBeVisible({ timeout: 10000 });

    const stakeDrinfeldBtn = page.locator('[data-testid="stake-drinfeld-btn"]');
    await expect(stakeDrinfeldBtn).toBeVisible({ timeout: 10000 });
    await stakeDrinfeldBtn.click();
    await expect(page.locator('[data-testid="drinfeld-center-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Drinfeld Center Capital Staked:').first()).toBeVisible({ timeout: 10000 });

'''

target_close = "    await context.close();\n  });\n});"
assert target_close in content, "target_close not found"
content = content.replace(target_close, ui_workflows + target_close, 1)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected tests into global-scale-syndicate.spec.ts")
