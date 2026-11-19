spec_path = "sage-web/tests/global-scale-syndicate.spec.ts"

with open(spec_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Contract tests injection
contract_tests_phase51 = """
  test('GET /api/infrastructure/ryu-takayanagi and POST /reconstruct-bulk verifies Ryu-Takayanagi Backbone', async ({
    request,
  }) => {
    const telRes = await request.get('/api/infrastructure/ryu-takayanagi/telemetry');
    expect(telRes.status()).toBe(200);
    const telemetry = await telRes.json();
    expect(telemetry.backbone_id).toBe('RT-ENTANGLEMENT-WEDGE-01');
    expect(telemetry.optical_bus_throughput_pbps).toBeGreaterThanOrEqual(3600.0);
    expect(telemetry.active_holographic_channels).toBeGreaterThanOrEqual(4);

    const chRes = await request.get('/api/infrastructure/ryu-takayanagi/channels');
    expect(chRes.status()).toBe(200);
    const channels = await chRes.json();
    expect(channels.length).toBeGreaterThanOrEqual(4);

    const reconRes = await request.post('/api/infrastructure/ryu-takayanagi/reconstruct-bulk', {
      data: { channel_id: 'RT-MINIMAL-SURFACE-ALPHA', subregion_size_l: 12.5 },
    });
    expect(reconRes.status()).toBe(200);
    const reconData = await reconRes.json();
    expect(reconData.reconstruction_id).toContain('RT-RECON-');
    expect(reconData.status).toContain('VERIFIED');
  });

  test('GET /api/security/wald-entropy-sentinel and POST /audit-noether-charge verifies Wald Entropy Sentinel', async ({
    request,
  }) => {
    const postRes = await request.get('/api/security/wald-entropy-sentinel/posture');
    expect(postRes.status()).toBe(200);
    const posture = await postRes.json();
    expect(posture.sentinel_id).toBe('WALD-NOETHER-SENTINEL-01');
    expect(posture.higher_derivative_gravity).toBe('GAUSS_BONNET_LOVELOCK_EXTENDED');
    expect(posture.sidechannel_leakage_rejection_db).toBeLessThanOrEqual(-134.0);
    expect(posture.active_audit_sectors).toBeGreaterThanOrEqual(4);

    const secRes = await request.get('/api/security/wald-entropy-sentinel/sectors');
    expect(secRes.status()).toBe(200);
    const sectors = await secRes.json();
    expect(sectors.length).toBeGreaterThanOrEqual(4);

    const auditRes = await request.post('/api/security/wald-entropy-sentinel/audit-noether-charge', {
      data: { sector_id: 'WALD-NOETHER-2FORM-CORE', bifurcation_radius_m: 1.0 },
    });
    expect(auditRes.status()).toBe(200);
    const auditData = await auditRes.json();
    expect(auditData.audit_id).toContain('WALD-AUDIT-');
    expect(auditData.status).toContain('SEALED');
  });

  test('GET /api/finance/cosmic-censorship-dao and POST /stake verifies Cosmic Censorship DAO', async ({
    request,
  }) => {
    const sumRes = await request.get('/api/finance/cosmic-censorship-dao/summary');
    expect(sumRes.status()).toBe(200);
    const summary = await sumRes.json();
    expect(summary.dao_id).toBe('COSMIC-CENSORSHIP-DAO-01');
    expect(summary.total_staked_censorship_capital_quadrillion_usd).toBeGreaterThanOrEqual(950.0);
    expect(summary.projected_annualized_yield_percent).toBeGreaterThanOrEqual(35.0);
    expect(summary.active_censorship_vaults).toBeGreaterThanOrEqual(4);

    const vtRes = await request.get('/api/finance/cosmic-censorship-dao/vaults');
    expect(vtRes.status()).toBe(200);
    const vaults = await vtRes.json();
    expect(vaults.length).toBeGreaterThanOrEqual(4);

    const stkRes = await request.post('/api/finance/cosmic-censorship-dao/stake', {
      data: { vault_id: 'KERR-NEWMAN-EXTREMALITY-SHIELD', stake_volume_quadrillion_usd: 50.0 },
    });
    expect(stkRes.status()).toBe(200);
    const stkData = await stkRes.json();
    expect(stkData.stake_id).toContain('CENSOR-STAKE-');
    expect(stkData.status).toContain('STAKED');
  });
"""

# 2. UI Interactive Workflows injection
ui_tests_phase51 = """
    // Switch to Tab 149: Holographic Ryu-Takayanagi Minimal Surface Entanglement Wedge Reconstruction Backbone
    const rtTab = page.locator('[data-testid="ryu-takayanagi-tab"]');
    await expect(rtTab).toBeVisible();
    await rtTab.click();

    await expect(page.locator('text=Holographic Ryu-Takayanagi Minimal Surface Entanglement Wedge Reconstruction Backbone').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Ryu-Takayanagi Minimal Surfaces & Entanglement Wedge Channels')).toBeVisible({ timeout: 10000 });

    const reconBulkBtn = page.locator('[data-testid="reconstruct-bulk-btn"]');
    await expect(reconBulkBtn).toBeVisible({ timeout: 10000 });
    await reconBulkBtn.click();
    await expect(page.locator('[data-testid="ryu-takayanagi-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Bulk Reconstructed:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 150: Wald Noether Charge Black Hole Entropy Differential Form Cryptographic Sentinel
    const waldTab = page.locator('[data-testid="wald-entropy-tab"]');
    await expect(waldTab).toBeVisible();
    await waldTab.click();

    await expect(page.locator('text=Wald Noether Charge Black Hole Entropy Differential Form Cryptographic Sentinel').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Wald Noether Charge Differential Form Sectors & Curvature Audits')).toBeVisible({ timeout: 10000 });

    const auditWaldBtn = page.locator('[data-testid="audit-noether-charge-btn"]');
    await expect(auditWaldBtn).toBeVisible({ timeout: 10000 });
    await auditWaldBtn.click();
    await expect(page.locator('[data-testid="wald-entropy-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Noether Charge Audited:').first()).toBeVisible({ timeout: 10000 });

    // Switch to Tab 151: Weak Cosmic Censorship Naked Singularity Horizon Enclosure Yield DAO
    const censorTab = page.locator('[data-testid="cosmic-censorship-tab"]');
    await expect(censorTab).toBeVisible();
    await censorTab.click();

    await expect(page.locator('text=Weak Cosmic Censorship Naked Singularity Horizon Enclosure Yield DAO').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Weak Cosmic Censorship Horizon Enclosure Vaults & Safety Tranches')).toBeVisible({ timeout: 10000 });

    const stakeCensorBtn = page.locator('[data-testid="stake-cosmic-censorship-btn"]');
    await expect(stakeCensorBtn).toBeVisible({ timeout: 10000 });
    await stakeCensorBtn.click();
    await expect(page.locator('[data-testid="cosmic-censorship-receipt"]')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=Censorship Capital Staked:').first()).toBeVisible({ timeout: 10000 });
"""

# Insert contract tests right before "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
dashboard_needle = "test('Dashboard loads Global Scale Syndicate tab and verifies all 5 interactive workflows'"
if dashboard_needle in content:
    content = content.replace(dashboard_needle, contract_tests_phase51.strip() + "\n\n  " + dashboard_needle)
else:
    raise Exception(f"Could not find needle: {dashboard_needle}")

# Insert UI tests before `await context.close();`
context_close_needle = "await context.close();"
pos = content.rfind(context_close_needle)
if pos != -1:
    content = content[:pos] + ui_tests_phase51 + "\n    " + content[pos:]
else:
    raise Exception(f"Could not find needle: {context_close_needle}")

with open(spec_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully injected Phase LI into global-scale-syndicate.spec.ts!")
