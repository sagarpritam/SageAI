import os

spec_path = r"sage-web\tests\global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests to insert right after the cosmic-inflation-tensor contract test
phase47_contract_tests = """
  test('GET /api/infrastructure/topological-crystalline-insulator and POST /modulate-mirror-symmetry verifies TCI Bus', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/topological-crystalline-insulator/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.bus_id).toBe('TCI-SNTE-MIRROR-BUS-01');
    expect(telemetry.mirror_chern_number_nm).toBe(-2);
    expect(telemetry.bus_throughput_petabits_per_sec).toBeGreaterThanOrEqual(2000.0);
    expect(telemetry.active_crystal_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/topological-crystalline-insulator/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/topological-crystalline-insulator/modulate-mirror-symmetry', {
      data: { channel_id: 'SNTE-SURFACE-001', strain_percent: 0.05 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.modulation_id).toContain('TCIB-MOD-');
    expect(modData.status).toContain('LOCKED');
  });

  test('GET /api/security/supergravity-green-schwarz and POST /cancel-anomaly-polynomial verifies Supergravity Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/supergravity-green-schwarz/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('SGGS-GREEN-SCHWARZ-01');
    expect(posture.supergravity_dimension).toBe(10);
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-110.0);
    expect(posture.active_anomaly_manifolds).toBeGreaterThanOrEqual(4);

    const mnRes = await request.get('/api/security/supergravity-green-schwarz/manifolds');
    expect(mnRes.status()).toBe(200);
    const manifolds = await mnRes.json();
    expect(manifolds.length).toBeGreaterThanOrEqual(4);

    const cancelRes = await request.post('/api/security/supergravity-green-schwarz/cancel-anomaly-polynomial', {
      data: { manifold_id: 'E8-XE8-HETEROTIC-STRING', differential_form_order: 12 },
    });
    expect(cancelRes.status()).toBe(200);
    const cancelData = await cancelRes.json();
    expect(cancelData.cancellation_id).toContain('SGGS-CANCEL-');
    expect(cancelData.status).toContain('CANCELLED');
  });

  test('GET /api/finance/bec-dark-energy and POST /stake verifies BEC Dark Energy DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/bec-dark-energy/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('BECDE-AXION-SUPERFLUID-01');
    expect(summary.total_staked_superfluid_capital_quadrillion_usd).toBeGreaterThanOrEqual(700.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(25.0);
    expect(summary.active_condensate_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/bec-dark-energy/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/bec-dark-energy/stake', {
      data: { vault_id: 'FUZZY-AXION-SOLITON-CORE', stake_volume_quadrillion_usd: 30.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('BECDE-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

# Find anchor for contract tests
anchor_contract = "expect(stkData.status).toContain('POLARIZATION');\n  });"
if anchor_contract not in content:
    raise Exception(f"Could not find anchor_contract in {spec_path}")

content = content.replace(anchor_contract, anchor_contract + phase47_contract_tests, 1)

# 2. Interactive UI tests inside the main dashboard navigation test
phase47_ui_tests = """
    // Switch to Tab 137: Topological Crystalline Insulator (TCI) SnTe Mirror-Symmetry Dirac Surface-State Optical Bus
    const tciTab = page.locator('[data-testid="topological-crystalline-insulator-tab"]');
    await expect(tciTab).toBeVisible();
    await tciTab.click();

    await expect(page.locator('text=Topological Crystalline Insulator (TCI) SnTe Mirror-Symmetry Dirac Surface-State Optical Bus').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Topological Crystalline Insulator Surface Channels & Mirror Planes')).toBeVisible({ timeout: 10000 });

    const modTciBtn = page.locator('[data-testid="modulate-tci-mirror-btn"]');
    await expect(modTciBtn).toBeVisible({ timeout: 10000 });
    await modTciBtn.click();
    await expect(page.locator('[data-testid="topological-crystalline-insulator-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Mirror Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 138: N=1, D=10 Supergravity Green-Schwarz Anomaly Cancellation Hexagonal Cryptographic Sentinel
    const sggsTab = page.locator('[data-testid="supergravity-green-schwarz-tab"]');
    await expect(sggsTab).toBeVisible();
    await sggsTab.click();

    await expect(page.locator('text=N=1, D=10 Supergravity Green-Schwarz Anomaly Cancellation Hexagonal Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Supergravity Hexagonal Anomaly Manifolds & Factorized Forms')).toBeVisible({ timeout: 10000 });

    const cancelSggsBtn = page.locator('[data-testid="cancel-sggs-anomaly-btn"]');
    await expect(cancelSggsBtn).toBeVisible({ timeout: 10000 });
    await cancelSggsBtn.click();
    await expect(page.locator('[data-testid="supergravity-green-schwarz-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Anomaly Polynomial Cancelled:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 139: Cosmic Ultra-Light Axion Bose-Einstein Condensate Dark Energy Superfluid Treasury DAO
    const becTab = page.locator('[data-testid="bec-dark-energy-tab"]');
    await expect(becTab).toBeVisible();
    await becTab.click();

    await expect(page.locator('text=Cosmic Ultra-Light Axion Bose-Einstein Condensate Dark Energy Superfluid Treasury DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Bose-Einstein Condensate Axion Superfluid Vaults')).toBeVisible({ timeout: 10000 });

    const stakeBecBtn = page.locator('[data-testid="stake-bec-superfluid-btn"]');
    await expect(stakeBecBtn).toBeVisible({ timeout: 10000 });
    await stakeBecBtn.click();
    await expect(page.locator('[data-testid="bec-dark-energy-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Find anchor for UI test (before await context.close())
anchor_ui = """    const stakeCitmBtn = page.locator('[data-testid="stake-inflation-tensor-btn"]');
    await expect(stakeCitmBtn).toBeVisible({ timeout: 10000 });
    await stakeCitmBtn.click();
    await expect(page.locator('[data-testid="cosmic-inflation-tensor-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Capital Staked:').first()).toBeVisible({ timeout: 10000 });"""

if anchor_ui not in content:
    raise Exception(f"Could not find anchor_ui in {spec_path}")

content = content.replace(anchor_ui, anchor_ui + "\n" + phase47_ui_tests, 1)

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Successfully injected Phase XLVII tests into {spec_path}!")
