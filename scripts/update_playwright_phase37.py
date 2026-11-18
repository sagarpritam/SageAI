import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

CONTRACT_TESTS = """  test('GET /api/infrastructure/galactic-hypergrid and POST /modulate-power verifies Galactic Core HyperGrid', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/galactic-hypergrid/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.grid_id).toBe('GCH-SGR-A-01');
    expect(telemetry.total_power_harvested_exawatts).toBeGreaterThanOrEqual(80000.0);
    expect(telemetry.penrose_extraction_efficiency_pct).toBeGreaterThanOrEqual(90.0);

    const nodRes = await request.get('/api/infrastructure/galactic-hypergrid/nodes');
    expect(nodRes.status()).toBe(200);
    const nodes = await nodRes.json();
    expect(nodes.length).toBeGreaterThanOrEqual(4);

    const modRes = await request.post('/api/infrastructure/galactic-hypergrid/modulate-power', {
      data: { node_id: 'SGR-RING-01', target_arm: 'Orion Spur Deep Trunk', modulated_power_exawatts: 5000.0 },
    });
    expect(modRes.status()).toBe(200);
    const modData = await modRes.json();
    expect(modData.dispatch_id).toContain('DSP-SGR-');
    expect(modData.status).toBe('DISPATCHED_INTO_HYPERGRID');
  });

  test('GET /api/security/tachyonic-causal-perimeter and POST /suppress-anomaly verifies Tachyonic Causal Perimeter', async ({
    request,
  }) => {
    const statRes = await request.get('/api/security/tachyonic-causal-perimeter/status');
    expect(statRes.status()).toBe(200);
    const posture = await statRes.json();
    expect(posture.perimeter_id).toBe('TCP-MILKYWAY-CORE-SEC');
    expect(posture.causal_consistency_index_pct).toBeGreaterThanOrEqual(99.99);

    const detRes = await request.get('/api/security/tachyonic-causal-perimeter/detectors');
    expect(detRes.status()).toBe(200);
    const detectors = await detRes.json();
    expect(detectors.length).toBeGreaterThanOrEqual(4);

    const supRes = await request.post('/api/security/tachyonic-causal-perimeter/suppress-anomaly', {
      data: {
        array_id: 'TCP-SGR-01',
        anomaly_type: 'Closed Timelike Curve Metric Perturbation',
        dampening_energy_terajoules: 840.5,
      },
    });
    expect(supRes.status()).toBe(200);
    const supData = await supRes.json();
    expect(supData.event_id).toContain('MIT-CAUSAL-');
    expect(supData.status).toBe('SUPPRESSED_NEUTRALIZED');
  });

  test('GET /api/finance/trans-galactic-wealth-fund and POST /rebalance verifies Trans-Galactic Wealth Fund', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/trans-galactic-wealth-fund/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.fund_id).toBe('TGWF-RESERVE-SOV-01');
    expect(summary.aum_quadrillion_usd).toBeGreaterThanOrEqual(40.0);
    expect(summary.relativistic_arbitrage_yield_apy).toBeGreaterThanOrEqual(10.0);

    const trnRes = await request.get('/api/finance/trans-galactic-wealth-fund/tranches');
    expect(trnRes.status()).toBe(200);
    const tranches = await trnRes.json();
    expect(tranches.length).toBeGreaterThanOrEqual(4);

    const rebRes = await request.post('/api/finance/trans-galactic-wealth-fund/rebalance', {
      data: { target_tranche_id: 'TGWF-CORE-01', rebalance_capital_quadrillion_usd: 1.25 },
    });
    expect(rebRes.status()).toBe(200);
    const rebData = await rebRes.json();
    expect(rebData.rebalance_id).toContain('REB-TGWF-');
    expect(rebData.status).toBe('EXECUTED_CONFIRMED');
  });
"""

ANCHOR_CONTRACT = """    const retRes = await request.post('/api/finance/interstellar-entropy-dao/retire-offset', {
      data: { vault_id: 'vault-orion-cloud-01', entropy_petajoules: 12000.0 },
    });
    expect(retRes.status()).toBe(200);
    const retData = await retRes.json();
    expect(retData.success).toBe(true);
    expect(retData.status).toBe('ENTROPY_OFFSET_RETIRED_SEALED');
  });"""

if ANCHOR_CONTRACT in content:
    content = content.replace(ANCHOR_CONTRACT, ANCHOR_CONTRACT + "\n\n" + CONTRACT_TESTS)
    print("Added Phase XXXVII API contract tests.")
else:
    raise ValueError("Could not find contract tests anchor")

UI_TESTS = """    // Switch to Tab 107: Galactic Core Supermassive Black Hole Penrose Process HyperGrid
    const hypergridTab = page.locator('[data-testid="galactic-hypergrid-tab"]');
    await expect(hypergridTab).toBeVisible();
    await hypergridTab.click();

    await expect(page.locator('text=Galactic Core Supermassive Black Hole Penrose Process HyperGrid').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Galactic Core Ergosphere Subgrid Nodes & Trunk Waveguides')).toBeVisible({ timeout: 10000 });

    const modulatePowerBtn = page.locator('[data-testid="modulate-hypergrid-power-btn"]');
    await expect(modulatePowerBtn).toBeVisible({ timeout: 10000 });
    await modulatePowerBtn.click();
    await expect(page.locator('[data-testid="galactic-hypergrid-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Power Modulated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 108: Tachyonic Sterile Neutrino Galactic Causal Perimeter
    const tachyonicTab = page.locator('[data-testid="tachyonic-causal-tab"]');
    await expect(tachyonicTab).toBeVisible();
    await tachyonicTab.click();

    await expect(page.locator('text=Tachyonic Sterile Neutrino Galactic Causal Perimeter').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Galactic Causal Perimeter Sterile Neutrino Detector Arrays')).toBeVisible({ timeout: 10000 });

    const suppressAnomalyBtn = page.locator('[data-testid="suppress-causal-anomaly-btn"]');
    await expect(suppressAnomalyBtn).toBeVisible({ timeout: 10000 });
    await suppressAnomalyBtn.click();
    await expect(page.locator('[data-testid="tachyonic-causal-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Chronoclasm Dampened:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 109: Trans-Galactic Sovereign Wealth Fund & Multiverse Hedge Arbitrage
    const wealthTab = page.locator('[data-testid="trans-galactic-wealth-tab"]');
    await expect(wealthTab).toBeVisible();
    await wealthTab.click();

    await expect(page.locator('text=Trans-Galactic Sovereign Wealth Fund & Multiverse Hedge Arbitrage').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Trans-Galactic Sovereign Portfolio Allocation Tranches')).toBeVisible({ timeout: 10000 });

    const rebalanceTrancheBtn = page.locator('[data-testid="rebalance-wealth-tranche-btn"]');
    await expect(rebalanceTrancheBtn).toBeVisible({ timeout: 10000 });
    await rebalanceTrancheBtn.click();
    await expect(page.locator('[data-testid="trans-galactic-wealth-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Tranche Rebalanced:').first()).toBeVisible({ timeout: 10000 });
"""

ANCHOR_UI = """    const retireEntropyBtn = page.locator('[data-testid="retire-entropy-offset-btn"]');
    await expect(retireEntropyBtn).toBeVisible({ timeout: 10000 });
    await retireEntropyBtn.click();
    await expect(page.locator('[data-testid="entropy-retire-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Entropy Offset Retirement Receipt:').first()).toBeVisible({ timeout: 10000 });"""

if ANCHOR_UI in content:
    content = content.replace(ANCHOR_UI, ANCHOR_UI + "\n\n" + UI_TESTS)
    print("Added Phase XXXVII UI interactive tests.")
else:
    raise ValueError("Could not find UI interactive tests anchor")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXVII successfully!")
