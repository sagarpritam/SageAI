import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/moore-read-pfaffian and POST /modulate-pfaffian verifies Moore-Read Pfaffian Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/moore-read-pfaffian/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('MOORE-READ-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(5800.0);
    expect(telemetry.active_pfaffian_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/moore-read-pfaffian/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/moore-read-pfaffian/modulate-pfaffian', {
      data: { channel_id: 'PFAFFIAN-MAJORANA-ALPHA', majorana_phase_rad: 0.7854 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('MOORE-READ-MOD-');
  });

  test('GET /api/security/tknn-chern-sentinel and POST /clamp-chern verifies TKNN Chern Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/tknn-chern-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('TKNN-CHERN-SENTINEL-01');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-160.0);
    expect(posture.active_chern_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/tknn-chern-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/tknn-chern-sentinel/clamp-chern', {
      data: { sector_id: 'TKNN-FIRST-CHERN-ALPHA', chern_flux_rad: 1.5708 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('TKNN-CLAMP-');
  });

  test('GET /api/finance/osv-topological-dao and POST /stake verifies OSV Topological String DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/osv-topological-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('OSV-TOPOLOGICAL-DAO-01');
    expect(summary.total_staked_osv_capital_quadrillion_usd).toBeGreaterThanOrEqual(1450.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(56.0);
    expect(summary.active_osv_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/osv-topological-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/osv-topological-dao/stake', {
      data: { vault_id: 'OSV-PARTITION-FUNCTION-CORE', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('OSV-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="mock-modular-dao-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mock Modular Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="mock-modular-dao-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mock Modular Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 179: Moore-Read Pfaffian Non-Abelian Interconnect Bus
    const mooreReadTab = page.locator('[data-testid="moore-read-tab"]');
    await expect(mooreReadTab).toBeVisible();
    await mooreReadTab.click();

    await expect(page.locator('text=Moore-Read Pfaffian Non-Abelian Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Moore-Read Pfaffian Non-Abelian Waveguide Channels')).toBeVisible({ timeout: 10000 });

    const modulateMooreReadBtn = page.locator('[data-testid="modulate-moore-read-btn"]');
    await expect(modulateMooreReadBtn).toBeVisible({ timeout: 10000 });
    await modulateMooreReadBtn.click();
    await expect(page.locator('[data-testid="moore-read-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Moore-Read Pfaffian Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 180: Thouless-Kohmoto-Nightingale-den Nijs (TKNN) Chern Sentinel
    const tknnChernTab = page.locator('[data-testid="tknn-chern-tab"]');
    await expect(tknnChernTab).toBeVisible();
    await tknnChernTab.click();

    await expect(page.locator('text=Thouless-Kohmoto-Nightingale-den Nijs (TKNN) Chern Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=TKNN Quantized Conductance Sectors')).toBeVisible({ timeout: 10000 });

    const clampTknnChernBtn = page.locator('[data-testid="clamp-tknn-chern-btn"]');
    await expect(clampTknnChernBtn).toBeVisible({ timeout: 10000 });
    await clampTknnChernBtn.click();
    await expect(page.locator('[data-testid="tknn-chern-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=TKNN Chern Invariant Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 181: Ooguri-Strominger-Vafa (OSV) Topological String Partition Function Arbitrage DAO
    const osvTopologicalTab = page.locator('[data-testid="osv-topological-tab"]');
    await expect(osvTopologicalTab).toBeVisible();
    await osvTopologicalTab.click();

    await expect(page.locator('text=Ooguri-Strominger-Vafa (OSV) Topological String Partition Function Arbitrage DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=OSV Calabi-Yau Free Energy Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeOsvStringBtn = page.locator('[data-testid="stake-osv-string-btn"]');
    await expect(stakeOsvStringBtn).toBeVisible({ timeout: 10000 });
    await stakeOsvStringBtn.click();
    await expect(page.locator('[data-testid="osv-topological-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=OSV Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXI!")
