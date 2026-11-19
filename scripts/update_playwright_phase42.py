import re

spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, 'r', encoding='utf-8') as f:
    content = f.read()

contract_block = """  test('GET /api/infrastructure/holographic-rg-flow and POST /stabilize verifies Holographic RG Flow Boundary Metric Ingress', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/holographic-rg-flow/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.substrate_id).toBe('HRGF-ADS-CFT-RADIAL-01');
    expect(telemetry.c_theorem_central_charge_ratio).toBeGreaterThanOrEqual(1.0);
    expect(telemetry.radial_flow_stability_pct).toBeGreaterThanOrEqual(99.0);
    expect(telemetry.active_radial_slices).toBeGreaterThanOrEqual(4);

    const slRes = await request.get('/api/infrastructure/holographic-rg-flow/slices');
    expect(slRes.status()).toBe(200);
    const slices = await slRes.json();
    expect(slices.length).toBeGreaterThanOrEqual(4);

    const stbRes = await request.post('/api/infrastructure/holographic-rg-flow/stabilize', {
      data: { slice_id: 'HRGF-SLICE-UV-BOUNDARY', target_warp_factor: 1050.0 },
    });
    expect(stbRes.status()).toBe(200);
    const stbData = await stbRes.json();
    expect(stbData.stabilization_id).toContain('HRGF-STAB-');
    expect(stbData.flow_status).toContain('CONFORMAL');
  });

  test('GET /api/security/quantum-anomalous-hall and POST /commutate verifies Quantum Anomalous Hall Switch', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/quantum-anomalous-hall/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.switch_id).toBe('QAHS-CHERN-INSULATOR-01');
    expect(posture.chern_number).toBe(1);
    expect(posture.quantized_hall_conductance_e2_over_h).toBe(1.0);
    expect(posture.longitudinal_resistance_ohms).toBe(0.0);
    expect(posture.active_edge_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/security/quantum-anomalous-hall/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const comRes = await request.post('/api/security/quantum-anomalous-hall/commutate', {
      data: { channel_id: 'QAHS-CHANNEL-CHIRAL-01', throughput_boost_gbps: 300.0 },
    });
    expect(comRes.status()).toBe(200);
    const comData = await comRes.json();
    expect(comData.commutation_id).toContain('QAHS-COMM-');
    expect(comData.status).toContain('COMMUTATED');
  });

  test('GET /api/finance/pbh-evaporation-clearinghouse and POST /hedge verifies PBH Evaporation Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/pbh-evaporation-clearinghouse/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.exchange_id).toBe('PBHE-HAWKING-DECAY-01');
    expect(summary.hawking_temperature_kelvin).toBeGreaterThanOrEqual(1.0e11);
    expect(summary.total_securitized_evaporation_capital_quadrillion_usd).toBeGreaterThanOrEqual(500.0);
    expect(summary.active_evaporation_tranches).toBeGreaterThanOrEqual(4);

    const trRes = await request.get('/api/finance/pbh-evaporation-clearinghouse/tranches');
    expect(trRes.status()).toBe(200);
    const tranches = await trRes.json();
    expect(tranches.length).toBeGreaterThanOrEqual(4);

    const hdgRes = await request.post('/api/finance/pbh-evaporation-clearinghouse/hedge', {
      data: { tranche_id: 'PBHE-TRANCHE-ULTRAFAST-BURST', hedge_amount_quadrillion_usd: 15.0 },
    });
    expect(hdgRes.status()).toBe(200);
    const hdgData = await hdgRes.json();
    expect(hdgData.hedge_id).toContain('PBHE-HEDGE-');
    expect(hdgData.status).toContain('SETTLED');
  });
"""

ui_block = """    // Switch to Tab 122: Holographic Renormalization Group (RG) Flow Boundary Metric Ingress & Bulk Dilaton Stabilizer
    const holographicTab = page.locator('[data-testid="holographic-rg-tab"]');
    await expect(holographicTab).toBeVisible();
    await holographicTab.click();

    await expect(page.locator('text=Holographic Renormalization Group (RG) Flow Boundary Metric Ingress & Bulk Dilaton Stabilizer').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Holographic Bulk Radial Slices & Dilaton Geometry')).toBeVisible({ timeout: 10000 });

    const stabilizeDilatonBtn = page.locator('[data-testid="stabilize-dilaton-btn"]');
    await expect(stabilizeDilatonBtn).toBeVisible({ timeout: 10000 });
    await stabilizeDilatonBtn.click();
    await expect(page.locator('[data-testid="holographic-rg-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Dilaton Flow Stabilized:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 123: Dissipationless Chiral Edge State Topological Anomalous Hall Cyber-Switch
    const quantumHallTab = page.locator('[data-testid="quantum-hall-tab"]');
    await expect(quantumHallTab).toBeVisible();
    await quantumHallTab.click();

    await expect(page.locator('text=Dissipationless Chiral Edge State Topological Anomalous Hall Cyber-Switch').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Topological Chern Insulator Chiral Edge Channels')).toBeVisible({ timeout: 10000 });

    const commutateHallBtn = page.locator('[data-testid="commutate-hall-channel-btn"]');
    await expect(commutateHallBtn).toBeVisible({ timeout: 10000 });
    await commutateHallBtn.click();
    await expect(page.locator('[data-testid="quantum-hall-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Chiral Edge Channel Commutated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 124: Primordial Hawking Evaporation Entropy Decay Rate Futures Exchange
    const pbhEvaporationTab = page.locator('[data-testid="pbh-evaporation-tab"]');
    await expect(pbhEvaporationTab).toBeVisible();
    await pbhEvaporationTab.click();

    await expect(page.locator('text=Primordial Hawking Evaporation Entropy Decay Rate Futures Exchange').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Primordial Micro Black Hole Evaporation Hedges & Tranches')).toBeVisible({ timeout: 10000 });

    const hedgePbhBtn = page.locator('[data-testid="hedge-pbh-evaporation-btn"]');
    await expect(hedgePbhBtn).toBeVisible({ timeout: 10000 });
    await hedgePbhBtn.click();
    await expect(page.locator('[data-testid="pbh-evaporation-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Hawking Evaporation Derivative Settled:').first()).toBeVisible({ timeout: 10000 });
"""

# 1. Insert contract_block before "test('Dashboard loads Global Scale Syndicate tab and verifies all"
marker_contract = "test('Dashboard loads Global Scale Syndicate tab and verifies all"
if marker_contract in content:
    content = content.replace(marker_contract, contract_block + "\n  " + marker_contract)
else:
    print("Could not find contract marker!")

# 2. Insert ui_block before "await context.close();" at the end of the test
marker_ui = "await context.close();"
if marker_ui in content:
    content = content.replace(marker_ui, ui_block + "\n    " + marker_ui)
else:
    print("Could not find UI marker!")

with open(spec_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated sage-web/tests/global-scale-syndicate.spec.ts for Phase XLII!")
