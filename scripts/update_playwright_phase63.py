import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/haag-kastler-bus and POST /modulate-haag verifies Haag-Kastler Net Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/haag-kastler-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('HAAG-KASTLER-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(6200.0);
    expect(telemetry.active_haag_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/haag-kastler-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/haag-kastler-bus/modulate-haag', {
      data: { channel_id: 'HAAG-CAUSAL-DIAMOND-ALPHA', diamond_volume_m3: 0.0125 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('HAAG-MOD-');
  });

  test('GET /api/security/seiberg-witten-sentinel and POST /clamp-monopole verifies Seiberg-Witten Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/seiberg-witten-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('SEIBERG-WITTEN-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-164.0);
    expect(posture.active_sw_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/seiberg-witten-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/seiberg-witten-sentinel/clamp-monopole', {
      data: { sector_id: 'SEIBERG-WITTEN-CORE-ALPHA', spinc_flux_rad: 1.5708 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('SW-CLAMP-');
  });

  test('GET /api/finance/nekrasov-instanton-dao and POST /stake verifies Nekrasov Instanton DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/nekrasov-instanton-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('NEKRASOV-INSTANTON-DAO-01');
    expect(summary.total_staked_nekrasov_capital_quadrillion_usd).toBeGreaterThanOrEqual(1550.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(60.0);
    expect(summary.active_nekrasov_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/nekrasov-instanton-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/nekrasov-instanton-dao/stake', {
      data: { vault_id: 'NEKRASOV-OMEGA-CORE-ALPHA', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('NEKRASOV-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="vafa-witten-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vafa-Witten Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="vafa-witten-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vafa-Witten Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 185: Haag-Kastler Axiomatic Algebraic Quantum Field Theory Net Interconnect Bus
    const haagKastlerTab = page.locator('[data-testid="haag-kastler-tab"]');
    await expect(haagKastlerTab).toBeVisible();
    await haagKastlerTab.click();

    await expect(page.locator('text=Haag-Kastler Axiomatic Algebraic Quantum Field Theory Net Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Haag-Kastler Causal Diamond Observable Algebras')).toBeVisible({ timeout: 10000 });

    const modulateHaagBtn = page.locator('[data-testid="modulate-haag-btn"]');
    await expect(modulateHaagBtn).toBeVisible({ timeout: 10000 });
    await modulateHaagBtn.click();
    await expect(page.locator('[data-testid="haag-kastler-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Haag-Kastler Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 186: Seiberg-Witten Monopole Invariant Sentinel
    const seibergWittenTab = page.locator('[data-testid="seiberg-witten-tab"]');
    await expect(seibergWittenTab).toBeVisible();
    await seibergWittenTab.click();

    await expect(page.locator('text=Seiberg-Witten Monopole Invariant Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Seiberg-Witten Spin-c Monopole Sectors')).toBeVisible({ timeout: 10000 });

    const clampMonopoleBtn = page.locator('[data-testid="clamp-monopole-btn"]');
    await expect(clampMonopoleBtn).toBeVisible({ timeout: 10000 });
    await clampMonopoleBtn.click();
    await expect(page.locator('[data-testid="seiberg-witten-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Seiberg-Witten Monopole Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 187: Nekrasov Instanton Partition Function & Ω-Background Arbitrage DAO
    const nekrasovInstantonTab = page.locator('[data-testid="nekrasov-instanton-tab"]');
    await expect(nekrasovInstantonTab).toBeVisible();
    await nekrasovInstantonTab.click();

    await expect(page.locator('text=Nekrasov Instanton Partition Function & Omega-Background Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nekrasov Young Tableaux Sum & Prepotential DEX Vaults')).toBeVisible({ timeout: 10000 });

    const stakeNekrasovBtn = page.locator('[data-testid="stake-nekrasov-btn"]');
    await expect(stakeNekrasovBtn).toBeVisible({ timeout: 10000 });
    await stakeNekrasovBtn.click();
    await expect(page.locator('[data-testid="nekrasov-instanton-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nekrasov Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXIII!")
