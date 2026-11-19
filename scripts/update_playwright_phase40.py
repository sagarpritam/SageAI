import sys
from pathlib import Path

spec_path = Path("sage-web/tests/global-scale-syndicate.spec.ts")
content = spec_path.read_text(encoding="utf-8")

# 1. API Contract Tests Anchor
contract_anchor = """    const aucRes = await request.post('/api/finance/dark-matter-halo-dao/auction', {
      data: { tranche_id: 'DMH-CORE-NFW-01', capital_quadrillion_usd: 5.0 },
    });
    expect(aucRes.status()).toBe(200);
    const aucData = await aucRes.json();
    expect(aucData.auction_id).toContain('AUC-DMH-');
    expect(aucData.status).toContain('SETTLED');
  });"""

new_contract_tests = """    const aucRes = await request.post('/api/finance/dark-matter-halo-dao/auction', {
      data: { tranche_id: 'DMH-CORE-NFW-01', capital_quadrillion_usd: 5.0 },
    });
    expect(aucRes.status()).toBe(200);
    const aucData = await aucRes.json();
    expect(aucData.auction_id).toContain('AUC-DMH-');
    expect(aucData.status).toContain('SETTLED');
  });

  test('GET /api/infrastructure/quantum-foam-fabric and POST /stabilize-throat verifies Quantum Foam Fabric', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/quantum-foam-fabric/telemetry');
    expect(telRes.status()).toBe(200);
    const tel = await telRes.json();
    expect(tel.fabric_id).toBe('QFWF-WHEELER-PLNK-01');
    expect(tel.planck_length_meters).toBeGreaterThan(0);
    expect(tel.quantum_foam_density_g_cm3).toBeGreaterThan(0);
    expect(tel.active_micro_wormhole_nodes).toBeGreaterThanOrEqual(4);

    const nodesRes = await request.get('/api/infrastructure/quantum-foam-fabric/nodes');
    expect(nodesRes.status()).toBe(200);
    const nodes = await nodesRes.json();
    expect(nodes.length).toBeGreaterThanOrEqual(4);

    const stabRes = await request.post('/api/infrastructure/quantum-foam-fabric/stabilize-throat', {
      data: {
        node_id: 'QFWF-NODE-ALPHA',
        target_flux_yotta_qbits: 650.0,
        flux_stabilization_planck: 1.45,
      },
    });
    expect(stabRes.status()).toBe(200);
    const stabData = await stabRes.json();
    expect(stabData.event_id).toContain('QFWF-');
    expect(stabData.status).toContain('STABILIZED');
  });

  test('GET /api/security/tachyon-anti-entropy-shield and POST /quench verifies Tachyon Anti-Entropy Shield', async ({
    request,
  }) => {
    const stRes = await request.get('/api/security/tachyon-anti-entropy-shield/status');
    expect(stRes.status()).toBe(200);
    const status = await stRes.json();
    expect(status.shield_id).toBe('TAES-NONHERMITIAN-PT-01');
    expect(status.pt_symmetry_breaking_threshold_gev).toBeGreaterThan(0);
    expect(status.negative_entropy_rate_j_k_sec).toBeLessThan(0);
    expect(status.active_shield_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/tachyon-anti-entropy-shield/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const qncRes = await request.post('/api/security/tachyon-anti-entropy-shield/quench', {
      data: {
        sector_id: 'TAES-SECTOR-PRIME',
        quench_mode: 'NON_HERMITIAN_PT_SYMMETRIC',
        delta_entropy_j_k: -2.5e24,
      },
    });
    expect(qncRes.status()).toBe(200);
    const qncData = await qncRes.json();
    expect(qncData.event_id).toContain('TAES-');
    expect(qncData.status).toContain('QUENCHED');
  });

  test('GET /api/finance/universal-expansion-clearinghouse and POST /auction verifies Universal Expansion Clearinghouse', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/universal-expansion-clearinghouse/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.clearinghouse_id).toBe('UEPC-HUBBLE-DECEL-01');
    expect(summary.hubble_constant_km_s_mpc).toBeGreaterThanOrEqual(60.0);
    expect(summary.total_securitized_expansion_capital_quadrillion_usd).toBeGreaterThanOrEqual(300.0);
    expect(summary.active_derivative_tranches).toBeGreaterThanOrEqual(4);

    const trRes = await request.get('/api/finance/universal-expansion-clearinghouse/tranches');
    expect(trRes.status()).toBe(200);
    const tranches = await trRes.json();
    expect(tranches.length).toBeGreaterThanOrEqual(4);

    const aucRes = await request.post('/api/finance/universal-expansion-clearinghouse/auction', {
      data: { tranche_id: 'UEPC-TRANCHE-HUBBLE-01', capital_quadrillion_usd: 15.0 },
    });
    expect(aucRes.status()).toBe(200);
    const aucData = await aucRes.json();
    expect(aucData.auction_id).toContain('AUC-EXP-');
    expect(aucData.status).toContain('SETTLED');
  });"""

if contract_anchor not in content:
    print("ERROR: contract_anchor not found")
    sys.exit(1)

content = content.replace(contract_anchor, new_contract_tests, 1)

# 2. UI Test Extension Anchor
ui_anchor = """    const auctionDmhBtn = page.locator('[data-testid="auction-dmh-notes-btn"]');
    await expect(auctionDmhBtn).toBeVisible({ timeout: 10000 });
    await auctionDmhBtn.click();
    await expect(page.locator('[data-testid="dark-matter-halo-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Halo Notes Auctioned:').first()).toBeVisible({ timeout: 10000 });"""

new_ui_tests = """    const auctionDmhBtn = page.locator('[data-testid="auction-dmh-notes-btn"]');
    await expect(auctionDmhBtn).toBeVisible({ timeout: 10000 });
    await auctionDmhBtn.click();
    await expect(page.locator('[data-testid="dark-matter-halo-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Halo Notes Auctioned:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 116: Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric
    const quantumTab = page.locator('[data-testid="quantum-foam-tab"]');
    await expect(quantumTab).toBeVisible();
    await quantumTab.click();

    await expect(page.locator('text=Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sub-Planckian Quantum Foam Micro-Wormhole Nodes')).toBeVisible({ timeout: 10000 });

    const stabilizeThroatBtn = page.locator('[data-testid="stabilize-foam-throat-btn"]');
    await expect(stabilizeThroatBtn).toBeVisible({ timeout: 10000 });
    await stabilizeThroatBtn.click();
    await expect(page.locator('[data-testid="quantum-foam-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Throat Stabilized:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 117: Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield
    const tachyonTab = page.locator('[data-testid="tachyon-shield-tab"]');
    await expect(tachyonTab).toBeVisible();
    await tachyonTab.click();

    await expect(page.locator('text=Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Non-Hermitian PT-Symmetric Anti-Entropy Shield Sectors')).toBeVisible({ timeout: 10000 });

    const quenchBtn = page.locator('[data-testid="quench-anti-entropy-btn"]');
    await expect(quenchBtn).toBeVisible({ timeout: 10000 });
    await quenchBtn.click();
    await expect(page.locator('[data-testid="tachyon-shield-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Decoherence Quenched:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 118: Hubble Expansion Constant Accelerated Metric Clearinghouse & Deceleration DAO
    const expansionTab = page.locator('[data-testid="universal-expansion-tab"]');
    await expect(expansionTab).toBeVisible();
    await expansionTab.click();

    await expect(page.locator('text=Hubble Expansion Constant Accelerated Metric Clearinghouse & Deceleration DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cosmological Constant Expansion Debt Tranches & Facilities')).toBeVisible({ timeout: 10000 });

    const auctionExpansionBtn = page.locator('[data-testid="auction-expansion-derivatives-btn"]');
    await expect(auctionExpansionBtn).toBeVisible({ timeout: 10000 });
    await auctionExpansionBtn.click();
    await expect(page.locator('[data-testid="universal-expansion-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Expansion Derivatives Settled:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor not in content:
    print("ERROR: ui_anchor not found")
    sys.exit(1)

content = content.replace(ui_anchor, new_ui_tests, 1)

spec_path.write_text(content, encoding="utf-8")
print("SUCCESS: Updated global-scale-syndicate.spec.ts for Phase XL!")
