import re

spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection
contract_tests_phase49 = """
  test('GET /api/infrastructure/majorana-nanowire and POST /shuttle-braid verifies Majorana Nanowire Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/majorana-nanowire/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('MZM-NANOWIRE-SHUTTLE-01');
    expect(telemetry.rashba_spin_orbit_ev_angstrom).toBe(0.2);
    expect(telemetry.bus_throughput_petabits_per_sec).toBeGreaterThanOrEqual(2800.0);
    expect(telemetry.active_nanowire_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/majorana-nanowire/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const braidRes = await request.post('/api/infrastructure/majorana-nanowire/shuttle-braid', {
      data: { channel_id: 'INAS-AL-NANOWIRE-ALPHA', gate_voltage_bias_mv: 45.0, braiding_angle_rad: 1.5708 },
    });
    expect(braidRes.status()).toBe(200);
    const braidData = await braidRes.json();
    expect(braidData.shuttle_id).toContain('MZM-SHUTTLE-');
    expect(braidData.status).toContain('COMPLETED');
  });

  test('GET /api/security/supersymmetric-localization and POST /evaluate-partition-function verifies SUSY Localization Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/supersymmetric-localization/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('PESTUN-SUSY-LOC-01');
    expect(posture.spacetime_manifold).toBe('ROUND_FOUR_SPHERE_S4');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-120.0);
    expect(posture.active_localization_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/supersymmetric-localization/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const evalRes = await request.post('/api/security/supersymmetric-localization/evaluate-partition-function', {
      data: { sector_id: 'PESTUN-S4-LOCALIZATION', saddle_point_index: 12 },
    });
    expect(evalRes.status()).toBe(200);
    const evalData = await evalRes.json();
    expect(evalData.evaluation_id).toContain('SUSY-LOC-');
    expect(evalData.status).toContain('EVALUATED');
  });

  test('GET /api/finance/pbh-cluster-merger and POST /stake verifies PBH Cluster Merger DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/pbh-cluster-merger/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('PBH-MERGER-DAO-01');
    expect(summary.total_staked_pbh_capital_quadrillion_usd).toBeGreaterThanOrEqual(800.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(30.0);
    expect(summary.active_pbh_merger_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/pbh-cluster-merger/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/pbh-cluster-merger/stake', {
      data: { vault_id: 'QCD-PHASE-SUB-SOLAR', stake_volume_quadrillion_usd: 40.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('PBH-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

# 2. UI Interactive Workflows injection
ui_tests_phase49 = """
    // Switch to Tab 143: Semiconductor-Superconductor Nanowire Majorana Zero Mode (MZM) Topological Shuttle Backbone
    const mzmTab = page.locator('[data-testid="majorana-nanowire-tab"]');
    await expect(mzmTab).toBeVisible();
    await mzmTab.click();

    await expect(page.locator('text=Semiconductor-Superconductor Nanowire Majorana Zero Mode (MZM) Topological Shuttle Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Majorana Nanowire Shuttle Channels & Topological End-Modes')).toBeVisible({ timeout: 10000 });

    const shuttleMzmBtn = page.locator('[data-testid="shuttle-mzm-braid-btn"]');
    await expect(shuttleMzmBtn).toBeVisible({ timeout: 10000 });
    await shuttleMzmBtn.click();
    await expect(page.locator('[data-testid="majorana-nanowire-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Majorana Shuttled:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 144: Pestun Supersymmetric Localization Exact Partition Function Cryptographic Sentinel
    const susyTab = page.locator('[data-testid="supersymmetric-localization-tab"]');
    await expect(susyTab).toBeVisible();
    await susyTab.click();

    await expect(page.locator('text=Pestun Supersymmetric Localization Exact Partition Function Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Supersymmetric Localization Sectors & Matrix Saddle Points')).toBeVisible({ timeout: 10000 });

    const evalSusyBtn = page.locator('[data-testid="evaluate-susy-loc-btn"]');
    await expect(evalSusyBtn).toBeVisible({ timeout: 10000 });
    await evalSusyBtn.click();
    await expect(page.locator('[data-testid="supersymmetric-localization-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Partition Evaluated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 145: Sub-Solar Primordial Black Hole (PBH) Hyper-Dense Cluster Gravitational Merger Yield DAO
    const pbhmTab = page.locator('[data-testid="pbh-cluster-merger-tab"]');
    await expect(pbhmTab).toBeVisible();
    await pbhmTab.click();

    await expect(page.locator('text=Sub-Solar Primordial Black Hole (PBH) Hyper-Dense Cluster Gravitational Merger Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-Solar Primordial Black Hole Merger Vaults & Chirp Channels')).toBeVisible({ timeout: 10000 });

    const stakePbhmBtn = page.locator('[data-testid="stake-pbh-cluster-btn"]');
    await expect(stakePbhmBtn).toBeVisible({ timeout: 10000 });
    await stakePbhmBtn.click();
    await expect(page.locator('[data-testid="pbh-cluster-merger-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=PBH Merger Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Insert contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
dashboard_needle = "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_needle in content:
    content = content.replace(dashboard_needle, contract_tests_phase49.strip() + "\n\n  " + dashboard_needle)
else:
    raise Exception(f"Could not find needle: {dashboard_needle}")

# Insert UI tests before `await context.close();`
context_close_needle = "await context.close();"
# We want the last occurrence of await context.close();
pos = content.rfind(context_close_needle)
if pos != -1:
    content = content[:pos] + ui_tests_phase49 + "\n    " + content[pos:]
else:
    raise Exception(f"Could not find needle: {context_close_needle}")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase XLIX into global-scale-syndicate.spec.ts!")
