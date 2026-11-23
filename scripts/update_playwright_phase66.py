import os

spec_path = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection target
contract_target = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"

new_contracts = """  test('GET /api/infrastructure/voevodsky-slice-bus and POST /modulate-slice verifies Voevodsky Slice Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/voevodsky-slice-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('VOEVODSKY-SLICE-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(6800.0);
    expect(telemetry.active_slice_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/voevodsky-slice-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/voevodsky-slice-bus/modulate-slice', {
      data: { channel_id: 'VOEVODSKY-SLICE-ALPHA', slice_weight_bias_rad: 1.4142 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('SLICE-MOD-');
  });

  test('GET /api/security/connes-spectral-sentinel and POST /clamp-connes verifies Connes Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/connes-spectral-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('CONNES-SPECTRAL-SENTINEL-01');
    expect(posture.dixmier_trace_rejection_db).toBeLessThanOrEqual(-170.0);
    expect(posture.active_spectral_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/connes-spectral-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/connes-spectral-sentinel/clamp-connes', {
      data: { sector_id: 'CONNES-SPECTRAL-CORE-ALPHA', dirac_cutoff_rad: 0.618 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('CONNES-CLAMP-');
  });

  test('GET /api/finance/geometric-langlands-dao and POST /stake verifies Geometric Langlands DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/geometric-langlands-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('LANGLANDS-AUTOMORPHIC-DAO-01');
    expect(summary.total_staked_langlands_capital_quadrillion_usd).toBeGreaterThanOrEqual(1700.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(66.0);
    expect(summary.active_langlands_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/geometric-langlands-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/geometric-langlands-dao/stake', {
      data: { vault_id: 'LANGLANDS-AUTOMORPHIC-ALPHA', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('LANGLANDS-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });

  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"""

if contract_target not in content:
    print("Error: contract_target not found")
    exit(1)

content = content.replace(contract_target, new_contracts)

# 2. UI interaction steps in dashboard test
ui_target = """    await expect(page.locator('[data-testid="grothendieck-serre-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grothendieck-Serre Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

new_ui = """    await expect(page.locator('[data-testid="grothendieck-serre-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Grothendieck-Serre Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 194: Voevodsky Motivic Homotopy Slice Filtration Interconnect Bus
    const voevodskySliceTab = page.locator('[data-testid="voevodsky-slice-tab"]');
    await expect(voevodskySliceTab).toBeVisible();
    await voevodskySliceTab.click();

    await expect(page.locator('text=Voevodsky Motivic Homotopy Slice Filtration Interconnect Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Voevodsky Motivic Spectra Slice Filtration Channels')).toBeVisible({ timeout: 10000 });

    const modulateSliceBtn = page.locator('[data-testid="modulate-slice-btn"]');
    await expect(modulateSliceBtn).toBeVisible({ timeout: 10000 });
    await modulateSliceBtn.click();
    await expect(page.locator('[data-testid="voevodsky-slice-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Voevodsky Slice Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 195: Connes Noncommutative Geometry Spectral Triple Sentinel
    const connesSpectralTab = page.locator('[data-testid="connes-spectral-tab"]');
    await expect(connesSpectralTab).toBeVisible();
    await connesSpectralTab.click();

    await expect(page.locator('text=Connes Noncommutative Geometry Spectral Triple Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Connes Noncommutative Spectral Triple Sectors')).toBeVisible({ timeout: 10000 });

    const clampConnesBtn = page.locator('[data-testid="clamp-connes-btn"]');
    await expect(clampConnesBtn).toBeVisible({ timeout: 10000 });
    await clampConnesBtn.click();
    await expect(page.locator('[data-testid="connes-spectral-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Connes Spectral Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 196: Geometric Langlands Automorphic Hecke Eigensheaf DAO
    const geometricLanglandsTab = page.locator('[data-testid="geometric-langlands-tab"]');
    await expect(geometricLanglandsTab).toBeVisible();
    await geometricLanglandsTab.click();

    await expect(page.locator('text=Geometric Langlands Automorphic Hecke Eigensheaf DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Geometric Langlands Automorphic Hecke Yield Vaults')).toBeVisible({ timeout: 10000 });

    const stakeLanglandsBtn = page.locator('[data-testid="stake-langlands-btn"]');
    await expect(stakeLanglandsBtn).toBeVisible({ timeout: 10000 });
    await stakeLanglandsBtn.click();
    await expect(page.locator('[data-testid="geometric-langlands-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Geometric Langlands Capital Staked:').first()).toBeVisible({ timeout: 10000 });

    await context.close();"""

if ui_target not in content:
    print("Error: ui_target not found")
    exit(1)

content = content.replace(ui_target, new_ui)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated global-scale-syndicate.spec.ts for Phase LXVI!")
