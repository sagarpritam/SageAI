import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

CONTRACT_TESTS = """  test('GET /api/infrastructure/stellar-crucible and POST /ignite verifies Stellar Nursery Crucible', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/stellar-crucible/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.crucible_id).toBe('CRUCIBLE-ORION-KL-01');
    expect(telemetry.nucleosynthesis_efficiency_pct).toBeGreaterThanOrEqual(99.0);
    expect(telemetry.core_confinement_field_tesla).toBeGreaterThanOrEqual(8000.0);

    const corRes = await request.get('/api/infrastructure/stellar-crucible/cores');
    expect(corRes.status()).toBe(200);
    const cores = await corRes.json();
    expect(cores.length).toBeGreaterThanOrEqual(4);

    const ignRes = await request.post('/api/infrastructure/stellar-crucible/ignite', {
      data: { core_id: 'CORE-OMC1-ALPHA', deuterium_feed_rate_kg_sec: 450.0, confinement_field_tesla: 8500.0 },
    });
    expect(ignRes.status()).toBe(200);
    const ignData = await ignRes.json();
    expect(ignData.ignition_id).toContain('IGN-OMC1-');
    expect(ignData.status).toBe('IGNITION_CONFIRMED');
  });

  test('GET /api/security/vacuum-decay-sentinel and POST /quench verifies Vacuum Decay Sentinel', async ({
    request,
  }) => {
    const statRes = await request.get('/api/security/vacuum-decay-sentinel/status');
    expect(statRes.status()).toBe(200);
    const posture = await statRes.json();
    expect(posture.sentinel_id).toBe('SENTINEL-VACUUM-DECAY-01');
    expect(posture.metastability_confidence_pct).toBeGreaterThanOrEqual(99.99);

    const detRes = await request.get('/api/security/vacuum-decay-sentinel/detectors');
    expect(detRes.status()).toBe(200);
    const detectors = await detRes.json();
    expect(detectors.length).toBeGreaterThanOrEqual(4);

    const qnRes = await request.post('/api/security/vacuum-decay-sentinel/quench', {
      data: { detector_id: 'VDS-CORE-01', quench_field_intensity_gev: 45000.0 },
    });
    expect(qnRes.status()).toBe(200);
    const qnData = await qnRes.json();
    expect(qnData.containment_id).toContain('CNT-VAC-');
    expect(qnData.status).toBe('BUBBLE_NUCLEATION_QUENCHED');
  });

  test('GET /api/finance/syndicated-debt-exchange and POST /issue verifies Syndicated Debt Exchange', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/syndicated-debt-exchange/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.exchange_id).toBe('CSDE-KARDASHEV-MULTI-01');
    expect(summary.total_syndicated_debt_quadrillion_usd).toBeGreaterThanOrEqual(100.0);
    expect(summary.dark_energy_collateral_ratio).toBeGreaterThanOrEqual(2.0);

    const facRes = await request.get('/api/finance/syndicated-debt-exchange/facilities');
    expect(facRes.status()).toBe(200);
    const facilities = await facRes.json();
    expect(facilities.length).toBeGreaterThanOrEqual(4);

    const issRes = await request.post('/api/finance/syndicated-debt-exchange/issue', {
      data: { facility_id: 'CSDE-VIRGO-01', syndicated_capital_quadrillion_usd: 2.5 },
    });
    expect(issRes.status()).toBe(200);
    const issData = await issRes.json();
    expect(issData.issuance_id).toContain('ISS-CSDE-');
    expect(issData.status).toBe('AUCTION_CLEARED_SETTLED');
  });
"""

ANCHOR_CONTRACT = """    const rebRes = await request.post('/api/finance/trans-galactic-wealth-fund/rebalance', {
      data: { target_tranche_id: 'TGWF-CORE-01', rebalance_capital_quadrillion_usd: 1.25 },
    });
    expect(rebRes.status()).toBe(200);
    const rebData = await rebRes.json();
    expect(rebData.rebalance_id).toContain('REB-TGWF-');
    expect(rebData.status).toBe('EXECUTED_CONFIRMED');
  });"""

if ANCHOR_CONTRACT in content:
    content = content.replace(ANCHOR_CONTRACT, ANCHOR_CONTRACT + "\n\n" + CONTRACT_TESTS)
    print("Added Phase XXXVIII API contract tests.")
else:
    raise ValueError("Could not find contract tests anchor")

UI_TESTS = """    // Switch to Tab 110: Orion Nebula Starburst Stellar Nursery Accretion Crucible
    const crucibleTab = page.locator('[data-testid="stellar-crucible-tab"]');
    await expect(crucibleTab).toBeVisible();
    await crucibleTab.click();

    await expect(page.locator('text=Orion Nebula Starburst Stellar Nursery Accretion Crucible').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Orion Molecular Cloud Protostellar Cores & Magnetic Accretion Nodes')).toBeVisible({ timeout: 10000 });

    const igniteCoreBtn = page.locator('[data-testid="ignite-stellar-core-btn"]');
    await expect(igniteCoreBtn).toBeVisible({ timeout: 10000 });
    await igniteCoreBtn.click();
    await expect(page.locator('[data-testid="stellar-crucible-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Stellar Core Ignited:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 111: False Vacuum Phase Transition & Bubble Nucleation Sentinel
    const vacuumTab = page.locator('[data-testid="vacuum-sentinel-tab"]');
    await expect(vacuumTab).toBeVisible();
    await vacuumTab.click();

    await expect(page.locator('text=False Vacuum Phase Transition & Bubble Nucleation Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-Planckian True Vacuum Instanton Detection Probes')).toBeVisible({ timeout: 10000 });

    const quenchBubbleBtn = page.locator('[data-testid="quench-bubble-btn"]');
    await expect(quenchBubbleBtn).toBeVisible({ timeout: 10000 });
    await quenchBubbleBtn.click();
    await expect(page.locator('[data-testid="vacuum-decay-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Vacuum Bubble Quenched:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 112: Kardashev Multi-Cluster Syndicated Debt & Cosmic Bond Clearinghouse
    const debtTab = page.locator('[data-testid="syndicated-debt-tab"]');
    await expect(debtTab).toBeVisible();
    await debtTab.click();

    await expect(page.locator('text=Kardashev Multi-Cluster Syndicated Debt & Cosmic Bond Clearinghouse').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Multi-Cluster Sovereign Syndicated Debt Facilities')).toBeVisible({ timeout: 10000 });

    const issueDebtBtn = page.locator('[data-testid="issue-syndicated-debt-btn"]');
    await expect(issueDebtBtn).toBeVisible({ timeout: 10000 });
    await issueDebtBtn.click();
    await expect(page.locator('[data-testid="syndicated-debt-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Debt Facility Syndicated:').first()).toBeVisible({ timeout: 10000 });
"""

ANCHOR_UI = """    const rebalanceTrancheBtn = page.locator('[data-testid="rebalance-wealth-tranche-btn"]');
    await expect(rebalanceTrancheBtn).toBeVisible({ timeout: 10000 });
    await rebalanceTrancheBtn.click();
    await expect(page.locator('[data-testid="trans-galactic-wealth-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Tranche Rebalanced:').first()).toBeVisible({ timeout: 10000 });"""

if ANCHOR_UI in content:
    content = content.replace(ANCHOR_UI, ANCHOR_UI + "\n\n" + UI_TESTS)
    print("Added Phase XXXVIII UI interactive tests.")
else:
    raise ValueError("Could not find UI interactive tests anchor")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXVIII successfully!")
