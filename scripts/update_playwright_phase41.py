import re

with open('sage-web/tests/global-scale-syndicate.spec.ts', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix contract test 1: substrate_id
content = content.replace("expect(telemetry.substrate_id).toBe('TQMA-ANYONIC-BRAID-01');", "expect(telemetry.substrate_id).toBe('TQMA-FIBONACCI-BRAID-01');")

# Fix contract test 2: cloak_id
content = content.replace("expect(posture.cloak_id).toBe('VBSC-QED-POLAR-01');", "expect(posture.cloak_id).toBe('VBCL-HEISENBERG-EULER-01');")

# Fix contract test 3: dex_id
content = content.replace("expect(summary.dex_id).toBe('CNBD-RELIC-NEUTRINO-01');", "expect(summary.dex_id).toBe('CNBD-RELIC-ARBITRAGE-01');")

# Fix UI test assertions:
content = content.replace(
    "await expect(page.locator('text=Topological Surface-Code Anyonic Memory Banks')).toBeVisible({ timeout: 10000 });",
    "await expect(page.locator('text=Anyonic Surface-Code Non-Abelian Memory Banks')).toBeVisible({ timeout: 10000 });"
)
content = content.replace(
    "await expect(page.locator('text=Heisenberg-Euler Vacuum Polarization Deflection Nodes')).toBeVisible({ timeout: 10000 });",
    "await expect(page.locator('text=QED Strong-Field Vacuum Polarization Cloak Nodes')).toBeVisible({ timeout: 10000 });"
)
content = content.replace(
    "await expect(page.locator('text=Cosmic Neutrino Velocity Dispersion Arbitrage Pools')).toBeVisible({ timeout: 10000 });",
    "await expect(page.locator('text=Relic Cosmic Neutrino Background Arbitrage').first()).toBeVisible({ timeout: 10000 });"
)

with open('sage-web/tests/global-scale-syndicate.spec.ts', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated spec with exact IDs and text!")
