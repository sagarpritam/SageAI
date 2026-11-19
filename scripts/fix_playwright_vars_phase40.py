from pathlib import Path

def fix(p: Path):
    c = p.read_text(encoding="utf-8")
    c = c.replace(
        """    // Switch to Tab 116: Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric
    const quantumTab = page.locator('[data-testid="quantum-foam-tab"]');
    await expect(quantumTab).toBeVisible();
    await quantumTab.click();""",
        """    // Switch to Tab 116: Sub-Planckian Quantum Foam Spacetime Topological Wormhole Fabric
    const quantumFoamTab = page.locator('[data-testid="quantum-foam-tab"]');
    await expect(quantumFoamTab).toBeVisible();
    await quantumFoamTab.click();"""
    )
    c = c.replace(
        """    // Switch to Tab 117: Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield
    const tachyonTab = page.locator('[data-testid="tachyon-shield-tab"]');
    await expect(tachyonTab).toBeVisible();
    await tachyonTab.click();""",
        """    // Switch to Tab 117: Non-Hermitian Tachyon Condensate Anti-Entropy PT Shield
    const tachyonShieldTab = page.locator('[data-testid="tachyon-shield-tab"]');
    await expect(tachyonShieldTab).toBeVisible();
    await tachyonShieldTab.click();"""
    )
    p.write_text(c, encoding="utf-8")
    print(f"Patched: {p}")

fix(Path("sage-web/tests/global-scale-syndicate.spec.ts"))
fix(Path(r"C:\Users\pc\Downloads\SageAI\sage-web\tests\global-scale-syndicate.spec.ts"))
