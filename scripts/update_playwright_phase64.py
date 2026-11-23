import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/fukaya-category-bus and POST /modulate-fukaya verifies Fukaya Category Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/fukaya-category-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('FUKAYA-CATEGORY-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(6400.0);
    expect(telemetry.active_fukaya_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/fukaya-category-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/fukaya-category-bus/modulate-fukaya', {
      data: { channel_id: 'FUKAYA-LAGRANGIAN-ALPHA', symplectic_flux_rad: 1.6180 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('FUKAYA-MOD-');
  });

  test('GET /api/security/khovanov-homology-sentinel and POST /clamp-khovanov verifies Khovanov Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/khovanov-homology-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('KHOVANOV-HOMOLOGY-SENTINEL-01');
    expect(posture.braid_tampering_rejection_db).toBeLessThanOrEqual(-166.0);
    expect(posture.active_khovanov_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/khovanov-homology-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/khovanov-homology-sentinel/clamp-khovanov', {
      data: { sector_id: 'KHOVANOV-CORE-ALPHA', crossing_mutation_rad: 0.7854 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('KHOVANOV-CLAMP-');
  });

  test('GET /api/finance/donaldson-thomas-dao and POST /stake verifies Donaldson-Thomas DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/donaldson-thomas-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('DONALDSON-THOMAS-DAO-01');
    expect(summary.total_staked_dt_capital_quadrillion_usd).toBeGreaterThanOrEqual(1600.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(62.0);
    expect(summary.active_dt_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/donaldson-thomas-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/donaldson-thomas-dao/stake', {
      data: { vault_id: 'DONALDSON-THOMAS-CORE-ALPHA', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('DT-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="nekrasov-instanton-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nekrasov Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="nekrasov-instanton-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Nekrasov Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 188: Fukaya Category A-Infinity Algebra Lagrangian Interconnect Bus
    const fukayaCategoryTab = page.locator('[data-testid="fukaya-category-tab"]');
    await expect(fukayaCategoryTab).toBeVisible();
    await fukayaCategoryTab.click();

    await expect(page.locator('text=Fukaya Category A-Infinity Algebra Lagrangian Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fukaya Lagrangian Submanifold Intersection Channels')).toBeVisible({ timeout: 10000 });

    const modulateFukayaBtn = page.locator('[data-testid="modulate-fukaya-btn"]');
    await expect(modulateFukayaBtn).toBeVisible({ timeout: 10000 });
    await modulateFukayaBtn.click();
    await expect(page.locator('[data-testid="fukaya-category-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Fukaya Category Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 189: Khovanov Homology Categorified Knot Invariant Sentinel
    const khovanovHomologyTab = page.locator('[data-testid="khovanov-homology-tab"]');
    await expect(khovanovHomologyTab).toBeVisible();
    await khovanovHomologyTab.click();

    await expect(page.locator('text=Khovanov Homology Categorified Knot Invariant Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Khovanov Bigraded Knot Homology Sectors')).toBeVisible({ timeout: 10000 });

    const clampKhovanovBtn = page.locator('[data-testid="clamp-khovanov-btn"]');
    await expect(clampKhovanovBtn).toBeVisible({ timeout: 10000 });
    await clampKhovanovBtn.click();
    await expect(page.locator('[data-testid="khovanov-homology-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Khovanov Knot Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 190: Donaldson-Thomas Invariant & Cohomological Hall Algebra Arbitrage DAO
    const donaldsonThomasTab = page.locator('[data-testid="donaldson-thomas-tab"]');
    await expect(donaldsonThomasTab).toBeVisible();
    await donaldsonThomasTab.click();

    await expect(page.locator('text=Donaldson-Thomas Invariant & Cohomological Hall Algebra Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Donaldson-Thomas CoHA & Bridgeland Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeDtBtn = page.locator('[data-testid="stake-dt-btn"]');
    await expect(stakeDtBtn).toBeVisible({ timeout: 10000 });
    await stakeDtBtn.click();
    await expect(page.locator('[data-testid="donaldson-thomas-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Donaldson-Thomas Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXIV!")
