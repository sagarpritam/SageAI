file_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add 3 contract tests right before Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows
contract_tests = '''  test('GET /api/infrastructure/lurie-topos-spectral-bus and POST /modulate-lurie verifies Lurie Topos Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/lurie-topos-spectral-bus/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('LURIE-TOPOS-BUS-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(7920.0);
    expect(telemetry.homotopy_coherence_fidelity).toBeGreaterThanOrEqual(0.99999999);
    expect(telemetry.active_spectral_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/lurie-topos-spectral-bus/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/lurie-topos-spectral-bus/modulate-lurie', {
      data: { channel_id: 'SPECTRAL-STACK-E-INFINITY', coherence_bias_rad: 1.618 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('LURIE-MOD-');
  });

  test('GET /api/security/kontsevich-formality-sentinel and POST /clamp-kontsevich verifies Kontsevich Formality Sentinel', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/kontsevich-formality-sentinel/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.sentinel_id).toBe('KONTSEVICH-FORMALITY-SENTINEL-01');
    expect(posture.spectral_formality_rejection_db).toBeLessThanOrEqual(-185.0);
    expect(posture.kontsevich_stability_fidelity).toBeGreaterThanOrEqual(0.99999999);
    expect(posture.active_formality_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/kontsevich-formality-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const clampRes = await request.post('/api/security/kontsevich-formality-sentinel/clamp-kontsevich', {
      data: { sector_id: 'KONTSEVICH-FORMALITY-CORE', formality_cutoff_rad: 0.31415 },
    });
    expect(clampRes.status()).toBe(200);
    const clampData = await clampRes.json();
    expect(clampData.clamp_id).toContain('KONTSEVICH-CLAMP-');
  });

  test('GET /api/finance/wrt-tqft-quantum-dao and POST /stake verifies WRT TQFT DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/wrt-tqft-quantum-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('WRT-TQFT-DAO-01');
    expect(summary.total_staked_wrt_capital_quadrillion_usd).toBeGreaterThanOrEqual(2100.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(74.0);
    expect(summary.active_wrt_vaults).toBeGreaterThanOrEqual(4);

    const vltRes = await request.get('/api/finance/wrt-tqft-quantum-dao/vaults');
    expect(vltRes.status()).toBe(200);
    const vaults = await vltRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/wrt-tqft-quantum-dao/stake', {
      data: { vault_id: 'WRT-CHERN-SIMONS-CORE', stake_amount_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('WRT-STAKE-');
  });

'''

target_contract = "  test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows', async ({"
assert target_contract in content, "target_contract not found"
content = content.replace(target_contract, contract_tests + target_contract, 1)

# 2. Add interactive workflows before await context.close();
ui_workflows = '''    // Switch to Tab 200: Lurie Infinity-Topos Spectral Sheaf Hypergrid Bus
    const lurieToposTab = page.locator('[data-testid="lurie-topos-tab"]');
    await expect(lurieToposTab).toBeVisible();
    await lurieToposTab.click();

    await expect(page.locator('text=Lurie Infinity-Topos Spectral Sheaf Hypergrid Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lurie Spectral Sheaf Waveguide Channels')).toBeVisible({ timeout: 10000 });

    const modulateLurieBtn = page.locator('[data-testid="modulate-lurie-btn"]');
    await expect(modulateLurieBtn).toBeVisible({ timeout: 10000 });
    await modulateLurieBtn.click();
    await expect(page.locator('[data-testid="lurie-topos-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Lurie Spectral Bus Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 201: Kontsevich Formality L-Infinity Quantization Sentinel
    const kontsevichFormalityTab = page.locator('[data-testid="kontsevich-formality-tab"]');
    await expect(kontsevichFormalityTab).toBeVisible();
    await kontsevichFormalityTab.click();

    await expect(page.locator('text=Kontsevich Formality L-Infinity Quantization Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kontsevich Formality Quantization Sectors')).toBeVisible({ timeout: 10000 });

    const clampKontsevichBtn = page.locator('[data-testid="clamp-kontsevich-btn"]');
    await expect(clampKontsevichBtn).toBeVisible({ timeout: 10000 });
    await clampKontsevichBtn.click();
    await expect(page.locator('[data-testid="kontsevich-formality-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kontsevich Formality Clamped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 202: Witten-Reshetikhin-Turaev 3D TQFT Quantum Invariant Yield DAO
    const wrtTqftTab = page.locator('[data-testid="wrt-tqft-tab"]');
    await expect(wrtTqftTab).toBeVisible();
    await wrtTqftTab.click();

    await expect(page.locator('text=Witten-Reshetikhin-Turaev 3D TQFT Quantum Invariant Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=WRT 3D TQFT Quantum Invariant Vaults')).toBeVisible({ timeout: 10000 });

    const stakeWrtBtn = page.locator('[data-testid="stake-wrt-btn"]');
    await expect(stakeWrtBtn).toBeVisible({ timeout: 10000 });
    await stakeWrtBtn.click();
    await expect(page.locator('[data-testid="wrt-tqft-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=WRT TQFT Capital Staked:').first()).toBeVisible({ timeout: 10000 });

'''

target_close = "    await context.close();\n  });\n});"
assert target_close in content, "target_close not found"
content = content.replace(target_close, ui_workflows + target_close, 1)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LXVIII tests into global-scale-syndicate.spec.ts")
