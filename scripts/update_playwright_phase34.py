import os

SPEC_PATH = os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts")

with open(SPEC_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. API Contract Tests
API_ANCHOR = """    const clrRes = await request.post('/api/finance/kardashev-futures-exchange/clear-trade', {
      data: { contract_id: 'kex-contract-dyson-01', contracts_count: 1500 },
    });
    expect(clrRes.status()).toBe(200);
    const clrData = await clrRes.json();
    expect(clrData.success).toBe(true);
    expect(clrData.status).toBe('KARDASHEV_TRADE_CLEARED');
  });"""

NEW_API_TESTS = """    const clrRes = await request.post('/api/finance/kardashev-futures-exchange/clear-trade', {
      data: { contract_id: 'kex-contract-dyson-01', contracts_count: 1500 },
    });
    expect(clrRes.status()).toBe(200);
    const clrData = await clrRes.json();
    expect(clrData.success).toBe(true);
    expect(clrData.status).toBe('KARDASHEV_TRADE_CLEARED');
  });

  test('GET /api/governance/centennial-panopticon and POST /harmonize-singularity verifies Centennial Panopticon Core', async ({
    request,
  }) => {
    const statRes = await request.get('/api/governance/centennial-panopticon/status');
    expect(statRes.status()).toBe(200);
    const status = await statRes.json();
    expect(status.active_subsystems_federated).toBe(100);
    expect(status.cross_pillar_sync_fidelity_pct).toBeGreaterThanOrEqual(99.99);

    const subsRes = await request.get('/api/governance/centennial-panopticon/subsystems');
    expect(subsRes.status()).toBe(200);
    const subsystems = await subsRes.json();
    expect(subsystems.length).toBeGreaterThanOrEqual(4);

    const harmRes = await request.post('/api/governance/centennial-panopticon/harmonize-singularity', {
      data: { cluster_id: 'cluster-ceo-01', entropy_threshold: 0.0001 },
    });
    expect(harmRes.status()).toBe(200);
    const harmData = await harmRes.json();
    expect(harmData.success).toBe(true);
    expect(harmData.status).toBe('CENTENNIAL_SINGULARITY_HARMONIZED');
    expect(harmData.directives_converged).toBe(100);
  });"""

assert API_ANCHOR in content, "API_ANCHOR not found"
content = content.replace(API_ANCHOR, NEW_API_TESTS, 1)
print("Added Phase XXXIV API contract test.")

# 2. UI Interactive Tests
UI_ANCHOR = """    const clearKexTradeBtn = page.locator('[data-testid="clear-kardashev-trade-btn"]');
    await expect(clearKexTradeBtn).toBeVisible({ timeout: 10000 });
    await clearKexTradeBtn.click();
    await expect(page.locator('[data-testid="kardashev-trade-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kardashev Energy Trade Clearing Receipt:').first()).toBeVisible({ timeout: 10000 });"""

NEW_UI_TESTS = """    const clearKexTradeBtn = page.locator('[data-testid="clear-kardashev-trade-btn"]');
    await expect(clearKexTradeBtn).toBeVisible({ timeout: 10000 });
    await clearKexTradeBtn.click();
    await expect(page.locator('[data-testid="kardashev-trade-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Kardashev Energy Trade Clearing Receipt:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 100: Centennial Sovereign Kardashev Planetary Panopticon Core & Unified Singularity Governance Mesh
    const centennialTab = page.locator('[data-testid="centennial-panopticon-tab"]');
    await expect(centennialTab).toBeVisible();
    await centennialTab.click();

    await expect(page.locator('text=Centennial Sovereign Kardashev Planetary Panopticon Core').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Centennial Federated Subsystem Clusters (Directives 01–100)')).toBeVisible({ timeout: 10000 });

    const harmonizeSingularityBtn = page.locator('[data-testid="harmonize-singularity-btn"]');
    await expect(harmonizeSingularityBtn).toBeVisible({ timeout: 10000 });
    await harmonizeSingularityBtn.click();
    await expect(page.locator('[data-testid="centennial-harmonize-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Centennial Singularity Harmonization Receipt:').first()).toBeVisible({ timeout: 10000 });"""

assert UI_ANCHOR in content, "UI_ANCHOR not found"
content = content.replace(UI_ANCHOR, NEW_UI_TESTS, 1)
print("Added Phase XXXIV UI interactive tests.")

with open(SPEC_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated global-scale-syndicate.spec.ts for Phase XXXIV successfully!")
