import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const cdsRes = await request.post('/api/finance/interplanetary-bond/issue-cds', {
      data: { tranche_id: 'bond-tranche-luna-01', notional_usd: 250000000.0, spread_bps: 18.5 },
    });
    expect(cdsRes.status()).toBe(200);
    const cdsData = await cdsRes.json();
    expect(cdsData.success).toBe(true);
    expect(cdsData.status).toBe('INTERPLANETARY_CDS_SEALED');
  });"""

NEW_API_TESTS = """    const cdsRes = await request.post('/api/finance/interplanetary-bond/issue-cds', {
      data: { tranche_id: 'bond-tranche-luna-01', notional_usd: 250000000.0, spread_bps: 18.5 },
    });
    expect(cdsRes.status()).toBe(200);
    const cdsData = await cdsRes.json();
    expect(cdsData.success).toBe(true);
    expect(cdsData.status).toBe('INTERPLANETARY_CDS_SEALED');
  });

  test('GET /api/security/tachyon-telemetry and POST /verify-link verifies Tachyon Telemetry Array', async ({
    request,
  }) => {
    const posRes = await request.get('/api/security/tachyon-telemetry/posture');
    expect(posRes.status()).toBe(200);
    const posture = await posRes.json();
    expect(posture.effective_propagation_velocity_c).toBeGreaterThanOrEqual(1000.0);
    expect(posture.entanglement_fidelity_pct).toBeGreaterThanOrEqual(99.9);

    const nodRes = await request.get('/api/security/tachyon-telemetry/nodes');
    expect(nodRes.status()).toBe(200);
    const nodes = await nodRes.json();
    expect(nodes.length).toBeGreaterThanOrEqual(4);

    const vrfRes = await request.post('/api/security/tachyon-telemetry/verify-link', {
      data: { node_id: 'node-voyager-nexus-01', packets: 65536 },
    });
    expect(vrfRes.status()).toBe(200);
    const vrfData = await vrfRes.json();
    expect(vrfData.success).toBe(true);
    expect(vrfData.status).toBe('TACHYON_LINK_VERIFIED');
  });

  test('GET /api/infrastructure/dyson-swarm and POST /beam-energy verifies Dyson Swarm Beaming Mesh', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/dyson-swarm/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.total_harvested_power_petawatts).toBeGreaterThanOrEqual(100.0);
    expect(telemetry.beamed_microwave_frequency_ghz).toBe(140.0);

    const colRes = await request.get('/api/infrastructure/dyson-swarm/collectors');
    expect(colRes.status()).toBe(200);
    const collectors = await colRes.json();
    expect(collectors.length).toBeGreaterThanOrEqual(4);

    const bmRes = await request.post('/api/infrastructure/dyson-swarm/beam-energy', {
      data: { collector_id: 'swarm-ring-inner-01', duration_seconds: 3600.0 },
    });
    expect(bmRes.status()).toBe(200);
    const bmData = await bmRes.json();
    expect(bmData.success).toBe(true);
    expect(bmData.status).toBe('MICROWAVE_ENERGY_BEAMED');
  });

  test('GET /api/finance/interstellar-currency and POST /mint-currency verifies Interstellar Reserve Currency Mint', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/interstellar-currency/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.total_circulating_isrc).toBeGreaterThanOrEqual(500000000.0);
    expect(summary.circulating_valuation_usd).toBeGreaterThanOrEqual(20000000000.0);

    const resRes = await request.get('/api/finance/interstellar-currency/reserves');
    expect(resRes.status()).toBe(200);
    const reserves = await resRes.json();
    expect(reserves.length).toBeGreaterThanOrEqual(4);

    const mntRes = await request.post('/api/finance/interstellar-currency/mint-currency', {
      data: { vault_id: 'isrc-vault-sol-01', amount_isrc: 5000000.0 },
    });
    expect(mntRes.status()).toBe(200);
    const mntData = await mntRes.json();
    expect(mntData.success).toBe(true);
    expect(mntData.status).toBe('ISRC_CURRENCY_MINTED');
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXII API contract tests.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const issueBondCDSBtn = page.locator('[data-testid="issue-bond-cds-btn"]');
    await expect(issueBondCDSBtn).toBeVisible({ timeout: 10000 });
    await issueBondCDSBtn.click();
    await expect(page.locator('[data-testid="bond-cds-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Inter-Planetary CDS Issuance Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const issueBondCDSBtn = page.locator('[data-testid="issue-bond-cds-btn"]');
    await expect(issueBondCDSBtn).toBeVisible({ timeout: 10000 });
    await issueBondCDSBtn.click();
    await expect(page.locator('[data-testid="bond-cds-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Inter-Planetary CDS Issuance Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 94: Tachyon-Horizon Quantum Entangled Interstellar Telemetry Array
    const tachyonTab = page.locator('[data-testid="tachyon-telemetry-tab"]');
    await expect(tachyonTab).toBeVisible();
    await tachyonTab.click();

    await expect(page.locator('text=Tachyon-Horizon Quantum Entangled Interstellar Telemetry Array').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Tachyonic Entanglement Deep Space Probe Relays')).toBeVisible({ timeout: 10000 });

    const verifyTachyonBtn = page.locator('[data-testid="verify-tachyon-link-btn"]');
    await expect(verifyTachyonBtn).toBeVisible({ timeout: 10000 });
    await verifyTachyonBtn.click();
    await expect(page.locator('[data-testid="tachyon-verify-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Tachyon Link Verification Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 95: Dyson Swarm Solar Collector Ring Synchronous Microwave Beaming Mesh
    const dysonTab = page.locator('[data-testid="dyson-swarm-tab"]');
    await expect(dysonTab).toBeVisible();
    await dysonTab.click();

    await expect(page.locator('text=Dyson Swarm Solar Collector Ring Synchronous Microwave Beaming Mesh').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Circumsolar Photovoltaic Concentrator Swarm Arrays')).toBeVisible({ timeout: 10000 });

    const beamDysonBtn = page.locator('[data-testid="beam-dyson-energy-btn"]');
    await expect(beamDysonBtn).toBeVisible({ timeout: 10000 });
    await beamDysonBtn.click();
    await expect(page.locator('[data-testid="dyson-beam-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Dyson Microwave Energy Beaming Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 96: Sovereign Inter-Stellar Reserve Currency (ISRC) & Algorithmic Mint Depository
    const isrcCurrencyTab = page.locator('[data-testid="interstellar-currency-tab"]');
    await expect(isrcCurrencyTab).toBeVisible();
    await isrcCurrencyTab.click();

    await expect(page.locator('text=Sovereign Inter-Stellar Reserve Currency (ISRC) & Algorithmic Mint Depository').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Basel IV Solar Flux Energy Reserve Depository Vaults')).toBeVisible({ timeout: 10000 });

    const mintISRCBtn = page.locator('[data-testid="mint-isrc-currency-btn"]');
    await expect(mintISRCBtn).toBeVisible({ timeout: 10000 });
    await mintISRCBtn.click();
    await expect(page.locator('[data-testid="isrc-mint-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=ISRC Energy Minting Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXII UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXII successfully!")
