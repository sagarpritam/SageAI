import sys
from pathlib import Path

spec_path = Path("sage-web/tests/global-scale-syndicate.spec.ts")
content = spec_path.read_text(encoding="utf-8")

# 1. API Contract Tests
contract_anchor = """    expect(issData.issuance_id).toContain('ISS-CSDE-');
    expect(issData.status).toBe('AUCTION_CLEARED_SETTLED');
  });"""

new_contract_tests = """    expect(issData.issuance_id).toContain('ISS-CSDE-');
    expect(issData.status).toBe('AUCTION_CLEARED_SETTLED');
  });

  test('GET /api/infrastructure/cosmic-string-lens and POST /map-shear verifies Cosmic String Sensor Network', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/cosmic-string-lens/telemetry');
    expect(telRes.status()).toBe(200);
    const tel = await telRes.json();
    expect(tel.network_id).toBe('CSLG-LANIKEA-01');
    expect(tel.string_tension_g_mu).toBeGreaterThan(0);
    expect(tel.angular_deficit_arcsec).toBeGreaterThan(0);
    expect(tel.shear_sensor_nodes_active).toBeGreaterThanOrEqual(4);

    const nodesRes = await request.get('/api/infrastructure/cosmic-string-lens/nodes');
    expect(nodesRes.status()).toBe(200);
    const nodes = await nodesRes.json();
    expect(nodes.length).toBeGreaterThanOrEqual(4);

    const mapRes = await request.post('/api/infrastructure/cosmic-string-lens/map-shear', {
      data: {
        node_id: 'CSLG-NODE-ALPHA',
        target_quasar: '3C 273 Relativistic Jet Ingress',
        deflection_arcsec: 2.18,
      },
    });
    expect(mapRes.status()).toBe(200);
    const mapData = await mapRes.json();
    expect(mapData.event_id).toContain('CSLG-EVT-');
    expect(mapData.status).toBe('SPACETIME_SHEAR_MAPPED');
  });

  test('GET /api/security/ctc-firewall and POST /collapse verifies CTC Chrono-Firewall', async ({
    request,
  }) => {
    const stRes = await request.get('/api/security/ctc-firewall/status');
    expect(stRes.status()).toBe(200);
    const status = await stRes.json();
    expect(status.firewall_id).toBe('CTC-FW-CHRONOLOGY-01');
    expect(status.chronology_protection_level).toBe('ABSOLUTE_HAWKING_ENFORCEMENT');
    expect(status.divergent_stress_energy_tensor_gev4).toBeGreaterThan(0);
    expect(status.horizons_monitored).toBeGreaterThanOrEqual(4);

    const hrzRes = await request.get('/api/security/ctc-firewall/horizons');
    expect(hrzRes.status()).toBe(200);
    const horizons = await hrzRes.json();
    expect(horizons.length).toBeGreaterThanOrEqual(4);

    const colRes = await request.post('/api/security/ctc-firewall/collapse', {
      data: {
        horizon_id: 'CTC-HORIZON-TIPLER',
        violation_vector: 'Retrocausal Closed Geodesic Incursion',
        backreaction_joules: 7.4e35,
      },
    });
    expect(colRes.status()).toBe(200);
    const colData = await colRes.json();
    expect(colData.event_id).toContain('EVT-CTC-');
    expect(colData.status).toBe('CAUCHY_HORIZON_COLLAPSED');
  });

  test('GET /api/finance/dark-matter-halo-dao and POST /auction verifies Dark Matter Halo Securitization DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/dark-matter-halo-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('DMH-DAO-VIRIAL-01');
    expect(summary.total_securitized_quadrillion_usd).toBeGreaterThanOrEqual(100.0);
    expect(summary.total_virial_mass_solar).toBeGreaterThan(0);
    expect(summary.overcollateralization_ratio).toBeGreaterThanOrEqual(2.0);

    const trRes = await request.get('/api/finance/dark-matter-halo-dao/tranches');
    expect(trRes.status()).toBe(200);
    const tranches = await trRes.json();
    expect(tranches.length).toBeGreaterThanOrEqual(4);

    const aucRes = await request.post('/api/finance/dark-matter-halo-dao/auction', {
      data: { tranche_id: 'DMH-CORE-NFW-01', capital_quadrillion_usd: 5.0 },
    });
    expect(aucRes.status()).toBe(200);
    const aucData = await aucRes.json();
    expect(aucData.auction_id).toContain('AUC-DMH-');
    expect(aucData.status).toBe('NOTES_AUCTIONED_SETTLED');
  });"""

if contract_anchor not in content:
    print("ERROR: contract_anchor not found")
    sys.exit(1)

content = content.replace(contract_anchor, new_contract_tests, 1)

# 2. UI Test Extension
ui_anchor = """    await expect(page.locator('[data-testid="syndicated-debt-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Debt Facility Syndicated:').first()).toBeVisible({ timeout: 10000 });"""

new_ui_tests = """    await expect(page.locator('[data-testid="syndicated-debt-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Debt Facility Syndicated:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 113: Cosmic String Relativistic Gravitational Lensing & Spacetime Shear Sensor Network
    const cosmicTab = page.locator('[data-testid="cosmic-string-tab"]');
    await expect(cosmicTab).toBeVisible();
    await cosmicTab.click();

    await expect(page.locator('text=Cosmic String Relativistic Gravitational Lensing & Spacetime Shear Sensor Network').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Relativistic Deficit Angle Sensor Nodes & Spacetime Defect Baselines')).toBeVisible({ timeout: 10000 });

    const mapShearBtn = page.locator('[data-testid="map-spacetime-shear-btn"]');
    await expect(mapShearBtn).toBeVisible({ timeout: 10000 });
    await mapShearBtn.click();
    await expect(page.locator('[data-testid="cosmic-string-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Shear Mapped:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 114: Chronology Protection Conjecture Relativistic CTC Chrono-Firewall
    const ctcTab = page.locator('[data-testid="ctc-firewall-tab"]');
    await expect(ctcTab).toBeVisible();
    await ctcTab.click();

    await expect(page.locator('text=Chronology Protection Conjecture Relativistic CTC Chrono-Firewall').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Monitored Cauchy Horizons & Closed Timelike Curves')).toBeVisible({ timeout: 10000 });

    const collapseCauchyBtn = page.locator('[data-testid="collapse-cauchy-btn"]');
    await expect(collapseCauchyBtn).toBeVisible({ timeout: 10000 });
    await collapseCauchyBtn.click();
    await expect(page.locator('[data-testid="ctc-firewall-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Cauchy Instability Collapsed:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 115: Galactic Dark Matter Halo Gravitational Potential Securitization DAO
    const dmhTab = page.locator('[data-testid="dark-matter-halo-tab"]');
    await expect(dmhTab).toBeVisible();
    await dmhTab.click();

    await expect(page.locator('text=Galactic Dark Matter Halo Gravitational Potential Securitization DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Sovereign Halo Tranches & Virial Potential Debt Securities')).toBeVisible({ timeout: 10000 });

    const auctionDmhBtn = page.locator('[data-testid="auction-dmh-notes-btn"]');
    await expect(auctionDmhBtn).toBeVisible({ timeout: 10000 });
    await auctionDmhBtn.click();
    await expect(page.locator('[data-testid="dark-matter-halo-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Halo Notes Auctioned:').first()).toBeVisible({ timeout: 10000 });"""

if ui_anchor not in content:
    print("ERROR: ui_anchor not found")
    sys.exit(1)

content = content.replace(ui_anchor, new_ui_tests, 1)

spec_path.write_text(content, encoding="utf-8")
print("SUCCESS: Updated global-scale-syndicate.spec.ts with Phase XXXIX tests!")
